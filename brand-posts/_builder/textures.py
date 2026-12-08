"""Noise helpers used by cardlib.topo (contour line background)."""
import numpy as np
from PIL import Image

W, H = 1080, 1350
rng = np.random.default_rng(0)


def field(scales, weights):
    out = np.zeros((H, W), np.float32)
    for s, w in zip(scales, weights):
        gh, gw = H // s + 3, W // s + 3
        g = rng.random((gh, gw)).astype(np.float32)
        big = Image.fromarray(g, mode="F").resize((gw * s, gh * s), Image.BICUBIC)
        out += w * np.asarray(big, np.float32)[s:s + H, s:s + W]
    return out


def grain(img, amount):
    a = np.asarray(img, np.float32)
    a = a + rng.normal(0, amount, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
