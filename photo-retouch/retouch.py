import sys
import numpy as np
from PIL import Image, ImageFilter

im = np.asarray(Image.open(sys.argv[1] if len(sys.argv)>1 else 'original.jpg').convert('RGB')).astype(np.float32) / 255
H, W, _ = im.shape
lum = lambda a: a[..., 0] * .2126 + a[..., 1] * .7152 + a[..., 2] * .0722

# --- local: lift the shadow under the cap (eyes / upper face) ---
yy, xx = np.mgrid[0:H, 0:W]
def ell(cx, cy, rx, ry):
    return np.clip(1 - ((xx - cx) / rx) ** 2 - ((yy - cy) / ry) ** 2, 0, 1)
V = sys.argv[3] if len(sys.argv) > 3 else '1'
if V == '2':
    m = np.maximum.reduce([ell(864, 948, 80, 58), ell(840, 995, 46, 46) * .9, ell(866, 915, 66, 26) * .8])
    EXP = 1.13
else:
    m = np.maximum(ell(528, 1016, 84, 44), ell(528, 995, 70, 30) * .8)
    EXP = 1.07
m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32) / 255
L = lum(im)
dark = np.clip((0.42 - L) / 0.30, 0, 1)          # only the darker (shadowed) pixels
k = (m * (0.45 + 0.55 * dark))[..., None]
lifted = 1 - (1 - im) ** 2.4                      # strong shadow lift curve
lifted = lifted * np.array([1.0, 0.985, 0.96])    # keep it skin-warm, not grey
im = im * (1 - k) + lifted * k

# --- global colour / light ---
im = im * EXP                                    # exposure
L = lum(im)[..., None]
sh = np.clip((0.35 - L) / 0.35, 0, 1)
im = im + sh * 0.045                              # gentle shadow lift
im = im * np.array([0.985, 1.0, 1.03])            # neutralise yellow street-light cast
im = 0.5 + (im - 0.5) * 1.05                      # a touch of contrast
L = lum(im)[..., None]
im = L + (im - L) * 1.06                          # slight saturation
im = np.clip(im, 0, 1)

out = Image.fromarray((im * 255 + .5).astype(np.uint8))
out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=2))
out.save(sys.argv[2] if len(sys.argv)>2 else 'retouched.jpg', quality=96, subsampling=0)
