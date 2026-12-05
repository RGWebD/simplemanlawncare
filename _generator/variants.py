import re, cairosvg, io
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=open('svg/simpleman-logo.svg').read()
inner=re.search(r'<svg[^>]*>(.*)</svg>',S,re.S).group(1)
paths=re.findall(r'<path[^>]*/>',inner)
sil=paths[0] if '#0B0C08' in paths[0] else None
def lum(h): r,g,b=int(h[0:2],16),int(h[2:4],16),int(h[4:6],16); return .2126*r+.7152*g+.0722*b
def mono(col,thr=78):
    out=[]
    for p in paths:
        m=re.search(r'fill="#([0-9A-Fa-f]{6})"',p)
        if not m or m.group(1).upper()=='0B0C08': continue
        if lum(m.group(1))>thr: out.append(re.sub(r'fill="#[0-9A-Fa-f]{6}"',f'fill="{col}"',p))
    return ''.join(out)
def svg(vb,body,label='Simple Man Lawn Care logo'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">{body}</svg>'
W,H=1345,1056
V={}
V['simpleman-logo.svg']=S
V['simpleman-logo-white.svg']=svg(f'0 0 {W} {H}',mono('#FFFFFF'),)
V['simpleman-logo-black.svg']=svg(f'0 0 {W} {H}',f'<g fill="#0B0C08">{sil}</g>'.replace('fill="#0B0C08"','',1) if False else re.sub(r'fill="#[0-9A-Fa-f]{6}"','fill="#0B0C08"',sil)+mono('#F4F1E6'))
V['simpleman-logo-green.svg']=svg(f'0 0 {W} {H}',mono('#2F6B22'))
# emblem only (above the wordmark), clip to y<=700
V['simpleman-emblem.svg']=svg('0 0 1345 712',f'<defs><clipPath id="c"><rect width="1345" height="700"/></clipPath></defs><g clip-path="url(#c)">{inner}</g>','Simple Man Lawn Care emblem')
V['simpleman-wordmark.svg']=svg('20 690 1305 366',inner,'Simple Man Lawn Care')
# favicon: figure crop  x 280..1180, y 0..740 -> square 900
V['simpleman-favicon.svg']=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="104" fill="#0B0C08"/><svg x="18" y="22" width="476" height="476" viewBox="270 10 860 860"><defs><clipPath id="f"><rect x="0" y="0" width="1345" height="700"/></clipPath></defs><g clip-path="url(#f)">{inner}</g></svg></svg>'
for k,v in V.items(): open('svg/'+k,'w').write(v)
def png(name,w,bg=None):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=V[name].encode(),output_width=w,background_color=bg))).convert('RGBA')
for s in (16,32,48,180,192,512):
    png('simpleman-favicon.svg',s).save(f'png/favicon-{s}.png')
png('simpleman-favicon.svg',256).save('png/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
for w in (400,800,1600): png('simpleman-logo.svg',w).save(f'png/simpleman-logo-{w}.png')
png('simpleman-emblem.svg',800).save('png/simpleman-emblem-800.png')
png('simpleman-logo-white.svg',800).save('png/simpleman-logo-white-800.png')
png('simpleman-logo-black.svg',800).save('png/simpleman-logo-black-800.png')
# presentation sheet
FF='/usr/share/fonts/truetype/sand-box/google/'
sh=Image.new('RGB',(2400,1700),'#F2EEE2'); d=ImageDraw.Draw(sh)
ft=lambda f,s: ImageFont.truetype(FF+f,s)
d.rectangle((0,0,2400,170),fill='#0B0C08')
d.text((70,42),'Simple Man Lawn Care',font=ft('Ultra/Ultra-Regular.ttf',64),fill='#F4F1E6')
d.text((1240,62),'Logo · vector redraw of his own mark · for Reese\'s approval',font=ft('Barlow Condensed/BarlowCondensed-SemiBold.ttf',40),fill='#9CCB5B')
# panel 1 dark full
d.rectangle((60,220,1180,1060),fill='#0B0C08'); sh.paste(im:=png('simpleman-logo.svg',980),(130,260),im)
d.rectangle((1220,220,2340,1060),fill='#E7E1CF'); sh.paste(im:=png('simpleman-logo.svg',980),(1290,260),im)
lab=ft('Barlow Condensed/BarlowCondensed-SemiBold.ttf',32)
d.text((70,1070),'Primary (die-cut sticker) on dark',font=lab,fill='#333'); d.text((1230,1070),'Primary on light',font=lab,fill='#333')
# row 2
y=1130
d.rectangle((60,y,560,y+440),fill='#2F6B22'); sh.paste(im:=png('simpleman-logo-white.svg',440),(90,y+45),im)
d.rectangle((600,y,1100,y+440),fill='#F4F1E6'); sh.paste(im:=png('simpleman-logo-green.svg',440),(630,y+45),im)
d.rectangle((1140,y,1640,y+440),fill='#0B0C08'); sh.paste(im:=png('simpleman-emblem.svg',440),(1170,y+70),im)
# favicons
x=1700
for s in (180,64,32,16):
    im=png('simpleman-favicon.svg',s); sh.paste(im,(x,y+40),im); x+=s+30
d.text((1700,y+240),'Favicon / app icon 180 · 64 · 32 · 16',font=lab,fill='#333')
d.text((70,y+450),'One-color white',font=lab,fill='#333'); d.text((610,y+450),'One-color green',font=lab,fill='#333'); d.text((1150,y+450),'Emblem only',font=lab,fill='#333')
sw=[('#0B0C08','Night'),('#2F6B22','Turf'),('#7DBA3A','Fresh cut'),('#C8DC9A','Clippings'),('#F39A2B','Sunup'),('#F6C35B','Sun'),('#D94A22','Mower red'),('#E9C38A','Hat tan')]
x=1700; yy=y+300
for c,n in sw:
    d.rounded_rectangle((x,yy,x+70,yy+70),12,fill=c,outline='#999'); x+=80
d.text((1700,yy+80),'  '.join(c for c,_ in sw[:4]),font=ft('Barlow Condensed/BarlowCondensed-Regular.ttf',26),fill='#333')
d.text((1700,yy+110),'  '.join(c for c,_ in sw[4:]),font=ft('Barlow Condensed/BarlowCondensed-Regular.ttf',26),fill='#333')
sh.save('simpleman-logo-presentation.png')
