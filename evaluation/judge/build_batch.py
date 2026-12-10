"""Builds one blind judging batch: every system's view of every repository of the sample, shuffled, with the key kept
apart.

Each case folder holds the reference image and one generated image, both re-saved as plain PNG pixels. The judges
read only <OUT>/cases; the key (which system made which case), the missing views and the repeats are written to
<OUT>_key/, outside the batch folder. A view that does not exist, or whose image cannot be read, gets no case and
scores 0 for that system (missing.json, with the reason), the same rule for every system.

Images (the same rule for every case, disclosed in the paper):
  - a baseline image may be .svg, .pdf, .jpg or .gif (archview_step0 keeps the extension): converted to PNG (SVG with
    rsvg-convert, PDF's first page with macOS sips), as ArchView's judge received only PNG;
  - both images are scaled down to at most MAX_SIDE pixels on the longer side (Claude reads at most 8000; ArchView's
    judge, GPT-4o, scaled large images down itself); smaller images are left as they are;
  - re-saving drops text chunks such as PlantUML's embedded diagram source, which would tell a judge with file tools
    which system drew the image.
A share of cases (--repeat) is put in the batch twice under other case names, to measure how consistently the judges
rate the same pair (score.py); only the first copy's judgement is scored. Judges get consecutive slices of cases
(<OUT>/slices.json, --slice-size); a repository appears at most once in a slice, so no judge sees two views drawn
against the same reference, or a repeat beside its first copy.

Usage: python -m evaluation.judge.build_batch OUT --system NAME=PATTERN [--system ...] [--sample dataset/split/sample.json]
           [--refs data/ground_truth/images] [--seed N] [--repeat 0.08] [--max-side 4096]
  PATTERN  a system's image with {k} for the repo key; may end in view.* (the first image found is taken), e.g.
           runs/experiment_20261127/qwen3-5-4b-bf16-nothink/baseline/{k}/view.*
"""
import argparse
import glob
import json
import os
import random
import shutil
import subprocess
import tempfile

from PIL import Image, PngImagePlugin

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE_EXT = ('.png', '.jpg', '.jpeg', '.gif', '.svg', '.pdf')
PngImagePlugin.MAX_TEXT_CHUNK = 64 * 2 ** 20  # draw.io PNGs embed their whole diagram as a compressed text chunk
Image.MAX_IMAGE_PIXELS = None  # large reference images are scaled down below, not refused


def find_image(pattern, k):
    """The system's image for key k: the pattern itself, or the first image file it matches."""
    hits = sorted(p for p in glob.glob(pattern.format(k=glob.escape(k)) if '*' in pattern else pattern.format(k=k))
                  if p.lower().endswith(IMAGE_EXT) and os.path.isfile(p))
    return hits[0] if hits else None


def to_raster(src, tmp):
    """A path PIL can read: SVG and PDF are converted to PNG first."""
    ext = os.path.splitext(src)[1].lower()
    if ext == '.svg':
        dst = os.path.join(tmp, 'svg.png')
        subprocess.run(['rsvg-convert', '-b', 'white', '-o', dst, src], check=True, capture_output=True, timeout=120)
        return dst
    if ext == '.pdf':
        dst = os.path.join(tmp, 'pdf.png')
        subprocess.run(['sips', '-s', 'format', 'png', src, '--out', dst], check=True, capture_output=True, timeout=120)
        return dst
    return src


def picture_chunks_only(src, tmp):
    """A PNG with its optional chunks left out (text, colour profile, ...): three draw.io reference images carry a
    text chunk with a bad checksum, which makes PIL refuse a picture that is itself intact."""
    b = open(src, 'rb').read()
    out, i = [b[:8]], 8
    while i + 8 <= len(b):
        n = int.from_bytes(b[i:i + 4], 'big')
        kind = b[i + 4:i + 8]
        if kind[:1].isupper() or kind == b'tRNS':  # critical chunks (IHDR, PLTE, IDAT, IEND) and transparency
            out.append(b[i:i + 12 + n])
        i += 12 + n
        if kind == b'IEND':
            break
    dst = os.path.join(tmp, 'clean.png')
    open(dst, 'wb').write(b''.join(out))
    return dst


def open_image(path, tmp):
    try:
        return Image.open(path)
    except (OSError, SyntaxError):
        if open(path, 'rb').read(8) != b'\x89PNG\r\n\x1a\n':
            raise
        return Image.open(picture_chunks_only(path, tmp))


def save_pixels(src, dst, max_side):
    """The image's pixels only, as PNG, scaled down to max_side if larger. Raises if the image cannot be read."""
    with tempfile.TemporaryDirectory() as tmp:
        with open_image(to_raster(src, tmp), tmp) as im:
            im.seek(0)  # a GIF's first frame
            im.load()
            if im.mode in ('RGBA', 'LA', 'P'):  # transparent parts on white, as a viewer shows them
                im = im.convert('RGBA')
                bg = Image.new('RGBA', im.size, 'white')
                im = Image.alpha_composite(bg, im)
            im = im.convert('RGB')
            if max(im.size) > max_side:
                f = max_side / max(im.size)
                im = im.resize((max(1, round(im.width * f)), max(1, round(im.height * f))), Image.LANCZOS)
            im.save(dst, format='PNG')  # PIL writes no text chunks unless given pnginfo
            return im.size


def reference_images(folder):
    """{key: path} of the reference images (one per repository, named <key>.<ext>)."""
    out = {}
    for f in sorted(os.listdir(folder)):
        k, ext = os.path.splitext(f)
        if ext.lower() in IMAGE_EXT:
            out.setdefault(k, os.path.join(folder, f))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('out')
    ap.add_argument('--system', action='append', required=True, help='NAME=PATTERN')
    ap.add_argument('--sample', default='dataset/split/sample.json')
    ap.add_argument('--refs', default='data/ground_truth/images')
    ap.add_argument('--seed', type=int, default=20261128)
    ap.add_argument('--repeat', type=float, default=0.08, help='share of cases judged twice (judge consistency)')
    ap.add_argument('--max-side', type=int, default=4096)
    ap.add_argument('--slice-size', type=int, default=15, help='cases per judge (slices.json)')
    a = ap.parse_args()
    keydir = a.out.rstrip('/') + '_key'
    if os.path.exists(a.out) or os.path.exists(keydir):
        raise SystemExit(f'{a.out} or {keydir} exists; use a fresh name')
    keys = sorted(json.load(open(a.sample, encoding='utf-8'))['sample'])
    refs = reference_images(a.refs)
    if [k for k in keys if k not in refs]:
        raise SystemExit(f'no reference image for {[k for k in keys if k not in refs]}')
    systems = dict(s.split('=', 1) for s in a.system)
    os.makedirs(f'{a.out}/cases')
    os.makedirs(keydir)
    ref_png = {}
    for k in keys:  # every reference must be readable before any case is made
        ref_png[k] = os.path.join(keydir, 'refs', k + '.png')
        os.makedirs(os.path.dirname(ref_png[k]), exist_ok=True)
        save_pixels(refs[k], ref_png[k], a.max_side)
    items, missing = [], []
    for s, pat in systems.items():
        for k in keys:
            p = find_image(pat, k)
            if not p:
                missing.append({'system': s, 'repo': k, 'reason': 'no image'})
                continue
            gen = os.path.join(keydir, 'generated', s, k + '.png')
            os.makedirs(os.path.dirname(gen), exist_ok=True)
            try:
                size = save_pixels(p, gen, a.max_side)
            except (OSError, ValueError, subprocess.SubprocessError) as e:
                missing.append({'system': s, 'repo': k, 'reason': f'unreadable image {os.path.basename(p)}: {e}'[:300]})
                continue
            items.append({'system': s, 'repo': k, 'image': p, 'size': list(size), 'png': gen})
    rng = random.Random(a.seed)
    repeats = rng.sample(range(len(items)), round(a.repeat * len(items))) if items else []
    cases = [dict(it) for it in items] + [dict(items[i], repeat_of=i) for i in repeats]
    order = list(range(len(cases)))
    rng.shuffle(order)
    # judge slices are consecutive case names, and a repository appears at most once in a slice: a judge never sees two
    # views drawn against the same reference (ArchView's judge saw each case alone) nor a repeat beside its first copy
    # (it could tell they are identical and copy its rating)
    size = a.slice_size
    repo_at = lambda pos: cases[order[pos]]['repo']
    for _ in range(200):
        clash = [p for p in range(len(order))
                 if any(repo_at(q) == repo_at(p) for q in range(p - p % size, p) )]
        if not clash:
            break
        for p in clash:
            here = {repo_at(q) for q in range(p - p % size, min(p - p % size + size, len(order))) if q != p}
            ok = [q for q in range(len(order)) if q // size != p // size and repo_at(q) not in here and
                  repo_at(p) not in {repo_at(x) for x in range(q - q % size, min(q - q % size + size, len(order)))
                                     if x != q}]
            if ok:
                q = rng.choice(ok)
                order[p], order[q] = order[q], order[p]
    else:
        raise SystemExit('could not give every slice distinct repositories: use a smaller --slice-size')
    shutil.copy(f'{HERE}/RUBRIC.txt', f'{a.out}/cases/RUBRIC.txt')
    key, name_of = {}, {}
    for n, i in enumerate(order, 1):
        name_of[i] = f'case{n:04d}'
    for i in order:
        c, it = name_of[i], cases[i]
        os.makedirs(f'{a.out}/cases/{c}')
        shutil.copy(ref_png[it['repo']], f'{a.out}/cases/{c}/ground_truth.png')
        shutil.copy(it['png'], f'{a.out}/cases/{c}/generated.png')
        key[c] = {'system': it['system'], 'repo': it['repo'], 'image': it['image'], 'size': it['size']}
        if 'repeat_of' in it:
            key[c]['repeat_of'] = name_of[it['repeat_of']]
    key = dict(sorted(key.items()))
    json.dump(key, open(f'{keydir}/key.json', 'w'), indent=1)
    json.dump(missing, open(f'{keydir}/missing.json', 'w'), indent=1)
    names = sorted(key)
    slices = [[names[i], names[min(i + a.slice_size, len(names)) - 1]] for i in range(0, len(names), a.slice_size)]
    json.dump(slices, open(f'{a.out}/slices.json', 'w'), indent=1)  # judges read only their range: no key in it
    json.dump({'sample': a.sample, 'keys': len(keys), 'systems': systems, 'seed': a.seed, 'repeat': a.repeat,
               'slice_size': a.slice_size,
               'max_side': a.max_side, 'cases': len(key), 'repeats': len(repeats), 'missing': len(missing)},
              open(f'{keydir}/batch.json', 'w'), indent=1)
    print(f'{len(key)} cases ({len(repeats)} repeats) for {len(keys)} repositories x {len(systems)} systems; '
          f'{len(missing)} missing (scored 0); key in {keydir}')


if __name__ == '__main__':
    main()
