# Night portrait colour & light balance: python3 balance.py in.jpg out.jpg [preview_width]
import sys, numpy as np
from PIL import Image, ImageOps, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
pw = int(sys.argv[3]) if len(sys.argv) > 3 else 0
im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
exif = Image.open(src).info.get('icc_profile')
if pw: im.thumbnail((pw, pw * 2))
a = np.asarray(im).astype(np.float32) / 255.0

# 1) white balance: tame the orange street-light cast but keep warmth
a *= np.array([0.94, 1.0, 1.16], np.float32)

# 2) luminance-driven tone curve (lift shadows/mids, protect highlights)
L = (0.2126*a[...,0] + 0.7152*a[...,1] + 0.0722*a[...,2]).clip(1e-4, 1)
x = L
y = x + 0.48*x*(1-x)**2.4          # shadow/mid lift
y = y*1.10                          # exposure
y = 1 - (1-y.clip(0, None))**1.0
y = np.where(y > 0.85, 0.85 + (y-0.85)/(1+(y-0.85)*4), y)   # soft highlight roll-off
gain = (y / x)[..., None]
a = a * gain

# 3) gentle S contrast on luminance + black point
L2 = (0.2126*a[...,0] + 0.7152*a[...,1] + 0.0722*a[...,2]).clip(1e-4, None)
s = L2.clip(0, 1)
s2 = s + 0.10*np.sin(np.pi*(s-0.5)) * s*(1-s)*2.0
s2 = ((s2 - 0.018) / 0.982).clip(0, None)
a = a * (s2/L2)[..., None]

# 4) saturation: slightly reduce overall (cast), keep skin natural
Lc = (0.2126*a[...,0] + 0.7152*a[...,1] + 0.0722*a[...,2])[..., None]
a = Lc + (a - Lc)*0.90

a = a.clip(0, 1)
out = Image.fromarray((a*255+0.5).astype(np.uint8))
# 5) clarity + light sharpen
out = out.filter(ImageFilter.UnsharpMask(radius=max(2, out.width//180), percent=18, threshold=2))
out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=3))
out.save(dst, quality=95, subsampling=0, icc_profile=exif)
