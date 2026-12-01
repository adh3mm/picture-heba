import sys
PHOTO=sys.argv[1]  # path to your own photo
from PIL import Image, ImageDraw, ImageFont, ImageOps
import numpy as np, glob
im=Image.open(PHOTO).convert('RGB').rotate(-90,expand=True) 
W,H=720,1280
cw,ch=6,8
cols=W//cw; 
im=im.crop((500,0,1080,660)); from PIL import ImageFilter
import numpy as np
gg=np.array(im.split()[1]).astype(float)
bl=np.array(Image.fromarray(gg.astype('uint8')).filter(ImageFilter.GaussianBlur(40))).astype(float)
loc=(gg-bl)*1.6+1.0*bl
g=Image.fromarray(np.clip(loc,0,255).astype('uint8')); g=ImageOps.autocontrast(g,cutoff=1)

rows_av=105
sc=min(cols/g.width, rows_av*ch/ (g.height) )
tw=cols; th=int(g.height*tw/g.width*cw/ch*ch/cw)  # cells
th=int(g.height/g.width*cols*cw/ch)
g=g.resize((cols,th))
a=(np.array(g)/255.0)**1.1
ramp=" .:-=+*#%@"
idx=(a*(len(ramp)-1)).astype(int)
rng=np.random.default_rng(1)
rv=rng.random(a.shape)
# reveal order: top-down sweep blended with noise
yy=np.linspace(0,1,th)[:,None]*np.ones((1,cols))
order=0.6*rv+0.4*yy
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',10)
tf=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',64)
sf=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34)
F=int(__import__("sys").argv[1]) if len(__import__("sys").argv)>1 else 24*7
y0=(H-th*ch)//2
for f in range(F):
    t=min(1,f/(24*5.0))
    img=Image.new('RGB',(W,H),(4,4,8)); d=ImageDraw.Draw(img)
    thr=t*1.15
    lines=[]
    for r in range(th):
        s=''
        for c in range(cols):
            o=order[r,c]
            if o<thr-0.15: s+=ramp[idx[r,c]]
            elif o<thr: s+=rng.choice(list("01{}<>/;"))
            else: s+=' '
        lines.append(s)
    for r,l in enumerate(lines): d.text((0,y0+r*ch),l,font=font,fill=(240,240,240))
    img.save(f'/tmp/fr/{f:04d}.png')
print(th,rows_av)
