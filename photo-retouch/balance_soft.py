# Gentle version: keep original colours, only lift light slightly. python3 balance_soft.py in out [preview_w]
import sys, numpy as np
from PIL import Image, ImageOps, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
pw = int(sys.argv[3]) if len(sys.argv) > 3 else 0
im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
icc = Image.open(src).info.get('icc_profile')
if pw: im.thumbnail((pw, pw*2))
a = np.asarray(im).astype(np.float32)/255.0
L = (0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]).clip(1e-4, 1)
y = L + 0.22*L*(1-L)**3          # small shadow/mid lift
y = y*1.04
y = np.where(y > 0.88, 0.88+(y-0.88)/(1+(y-0.88)*5), y)
a = a*(y/L)[..., None]
a *= np.array([0.99, 1.0, 1.02], np.float32)   # barely tame orange
out = Image.fromarray((a.clip(0,1)*255+0.5).astype(np.uint8))
out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=30, threshold=3))
out.save(dst, quality=95, subsampling=0, icc_profile=icc)
