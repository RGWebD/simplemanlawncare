from PIL import Image, ImageFilter
import numpy as np, vtracer, cairosvg, re
im=Image.open('logo2x.png').convert('RGB')
small=im.resize((im.width*3//4,im.height*3//4),Image.LANCZOS).filter(ImageFilter.MedianFilter(3))
A=np.asarray(small).astype(float); a=A.reshape(-1,3)
C=np.array([[4,4,4],[251,250,244],[84,90,93],[198,129,72],[248,159,46],[159,178,104],[238,236,215],[240,182,94],[209,74,34],[67,30,16],[169,169,156],[47,63,37],[128,126,120],[73,107,39],[245,210,135],[201,203,188],[124,161,55],[117,69,43],[70,94,118],[40,40,40]],float)
lab=np.empty(len(a),int)
for i in range(0,len(a),200000):
    lab[i:i+200000]=((a[i:i+200000,None,:]-C[None])**2).sum(2).argmin(1)
q=C[lab].reshape(A.shape).astype('uint8')
Image.fromarray(q).filter(ImageFilter.ModeFilter(5)).save('q4.png')
vtracer.convert_image_to_svg_py('q4.png','t5.svg',colormode='color',hierarchical='stacked',mode='spline',filter_speckle=10,color_precision=8,layer_difference=4,corner_threshold=60,length_threshold=4,splice_threshold=45,path_precision=1)
s=open('t5.svg').read()
W,H=small.size
# sticker silhouette: non-black mask dilated
m=(A.max(2)>40).astype('uint8')*255
M=Image.fromarray(m).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(6)).point(lambda v:255 if v>110 else 0)
# fill holes
from PIL import ImageDraw
M2=M.copy(); ImageDraw.floodfill(M2,(0,0),128); Mf=np.asarray(M2); full=np.where(Mf==128,255,0).astype('uint8')
Image.fromarray(full).convert('RGB').save('sil.png')
vtracer.convert_image_to_svg_py('sil.png','sil.svg',colormode='binary',mode='spline',filter_speckle=40,corner_threshold=90,path_precision=1)
sil=open('sil.svg').read()
silpaths=re.findall(r'<path[^>]*/>',sil)
paths=re.findall(r'<path[^>]*/>',s)
# drop the full-bleed background path(s) (first path(s) that are near black)
keep=[]
for i,p in enumerate(paths):
    f=re.search(r'fill="#([0-9A-Fa-f]{6})"',p).group(1)
    if i==0 and int(f[:2],16)<20: continue
    keep.append(p)
body=''.join(keep)
def rnd(t): return re.sub(r'-?\d+\.\d+',lambda m:str(round(float(m.group()))),t)
body=rnd(body)
silp=rnd(''.join(silpaths)); silp=re.sub(r'fill="#[0-9A-Fa-f]+"','',silp).replace('<path','<path fill="#0B0C08"')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Simple Man Lawn Care logo">{silp}{body}</svg>'
open('../svg/simpleman-logo.svg','w').write(svg)
print(W,H,len(svg),len(paths))
cairosvg.svg2png(bytestring=svg.encode(),write_to='final-prev-a.png',output_width=900,background_color='#e9e4d4')
