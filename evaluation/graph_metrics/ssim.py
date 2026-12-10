"""SSIM as ArchView's image-similarity script computes it, without OpenCV or scikit-image.

ArchView (evaluation/Image_Similarity_Metrics/check_image_similarity.py) reads both images in colour, resizes the generated
image to the reference's size (OpenCV, bilinear) and calls skimage.metrics.structural_similarity(channel_axis=-1,
data_range=255). That is: per channel, a 7x7 uniform window, sample covariance, K1 = 0.01, K2 = 0.03, mean over the
interior (a 3-pixel border is cropped), averaged over channels. This file does the same with numpy, scipy and PIL; the
resize differs very slightly from OpenCV's, so values can differ in the third decimal.
"""
import numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter


def _rgb(path):
    return Image.open(path).convert('RGB')


def ssim(reference_path, generated_path, win=7, k1=0.01, k2=0.03, data_range=255.0):
    a = _rgb(reference_path)
    b = _rgb(generated_path).resize(a.size, Image.BILINEAR)
    x = np.asarray(a, dtype=np.float64)
    y = np.asarray(b, dtype=np.float64)
    np_ = win * win
    cov_norm = np_ / (np_ - 1)
    c1, c2 = (k1 * data_range) ** 2, (k2 * data_range) ** 2
    pad = (win - 1) // 2
    out = []
    for ch in range(x.shape[2]):
        xc, yc = x[:, :, ch], y[:, :, ch]
        if min(xc.shape) < win:
            return None
        ux, uy = uniform_filter(xc, win), uniform_filter(yc, win)
        uxx, uyy, uxy = uniform_filter(xc * xc, win), uniform_filter(yc * yc, win), uniform_filter(xc * yc, win)
        vx, vy, vxy = cov_norm * (uxx - ux * ux), cov_norm * (uyy - uy * uy), cov_norm * (uxy - ux * uy)
        s = ((2 * ux * uy + c1) * (2 * vxy + c2)) / ((ux ** 2 + uy ** 2 + c1) * (vx + vy + c2))
        out.append(s[pad:-pad, pad:-pad].mean())
    return float(np.mean(out))
