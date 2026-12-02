from PIL import Image, ImageFilter
import numpy as np
SRC='/home/user/Social-Down/stories-silverrain/'
pick={'b1':'peel3','b2':'asian3','b3':'couple','b4':'couple3','b5':'smoke'}
W,H=1080,1350
def tone(im):
    a=np.asarray(im).astype(np.float32)/255
    L=(a[...,0]*.3+a[...,1]*.59+a[...,2]*.11)
    L=np.clip((L-0.05)/0.9,0,1)
    stops=np.array([[0,46,34,24],[.45,138,108,80],[.8,210,184,152],[1,240,226,204]])
    out=np.zeros_like(a)
    for c in range(3): out[...,c]=np.interp(L,stops[:,0],stops[:,c+1])/255
    m=.68*out+.32*a
    m=m*.88+0.03
    return Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8))
for k,f in pick.items():
    im=Image.open(SRC+f+'-blur.jpg').convert('RGB')
    r=max(W/im.width,H/im.height);im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-W)//2;y=(im.height-H)//2;im=im.crop((x,y,x+W,y+H))
    im=im.filter(ImageFilter.GaussianBlur(5))
    tone(im).save(k+'.jpg',quality=94)
