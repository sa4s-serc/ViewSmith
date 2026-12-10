"""A judging batch's generated images carry pixels only: no text chunk (PlantUML writes its source into one)."""
import json
import os
import subprocess
import sys

from PIL import Image, PngImagePlugin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_generated_image_has_no_text_chunks(tmp_path):
    info = PngImagePlugin.PngInfo()
    info.add_itxt('plantuml', '@startuml\nparticipant SecretSystem\n@enduml')
    (tmp_path / 'r1').mkdir()
    Image.new('RGB', (4, 4), 'white').save(tmp_path / 'r1' / 'view.png', pnginfo=info)
    (tmp_path / 'refs').mkdir()
    Image.new('RGB', (4, 4), 'black').save(tmp_path / 'refs' / 'r1.png')
    (tmp_path / 'sample.json').write_text(json.dumps({'sample': ['r1']}))
    out = tmp_path / 'batch'
    r = subprocess.run([sys.executable, '-m', 'evaluation.judge.build_batch', str(out), '--sample',
                        str(tmp_path / 'sample.json'), '--refs', str(tmp_path / 'refs'), '--repeat', '0',
                        '--system', f'ours={tmp_path}/{{k}}/view.png'], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stderr
    gen = out / 'cases' / 'case0001' / 'generated.png'
    assert b'SecretSystem' not in gen.read_bytes() and b'plantuml' not in gen.read_bytes()
    with Image.open(gen) as im:
        assert im.size == (4, 4) and not im.info.get('plantuml')
