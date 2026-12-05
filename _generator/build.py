#!/usr/bin/env python3
"""Simple Man Lawn Care demo generator (RGWebD). python3 build.py [BASE_URL]"""
import io, cairosvg
from PIL import ImageDraw, ImageFont, ImageFilter
from pages2 import *
OUT.mkdir(exist_ok=True)
for p in OUT.iterdir():
    if p.name=='.git': continue
    shutil.rmtree(p) if p.is_dir() else p.unlink()
A=OUT/'assets'; shutil.copytree(GEN/'assets/img',A/'img'); shutil.copytree(GEN/'assets/fonts',A/'fonts')
shutil.copy(GEN/'src/styles.css',A/'styles.css'); shutil.copy(GEN/'src/script.js',A/'script.js')
shutil.copy(LOGO/'png/favicon.ico',OUT/'favicon.ico'); shutil.copy(LOGO/'png/favicon-180.png',OUT/'apple-touch-icon.png')
shutil.copy(LOGO/'svg/simpleman-logo.svg',A/'simpleman-logo.svg')
for s in (192,512): shutil.copy(LOGO/f'png/favicon-{s}.png',A/f'favicon-{s}.png')
Image.open(LOGO/'png/simpleman-logo-800.png').resize((512,402)).save(A/'logo-512.png')
open(A/'site.webmanifest','w').write(json.dumps({"name":SHORT,"short_name":"Simple Man","icons":[{"src":"favicon-192.png","sizes":"192x192","type":"image/png"},{"src":"favicon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#0B0C08","background_color":"#0B0C08","display":"standalone","start_url":"../"}))
# OG image: sunrise lawn + logo
og=Image.new('RGB',(1200,630)); d=ImageDraw.Draw(og)
for y in range(630):
    t=y/630; c=[(7,8,10),(20,26,26),(59,43,22),(180,98,42),(243,154,43)]; k=min(3,int(t*4)); f=t*4-k
    d.line([(0,y),(1200,y)],fill=tuple(int(c[k][i]+(c[k+1][i]-c[k][i])*f) for i in range(3)))
d.ellipse((760,330,1100,670),fill=(246,195,91))
for i,y in enumerate(range(500,630,26)): d.rectangle((0,y,1200,y+26),fill=(125,186,58) if i%2 else (94,154,46))
og=og.convert('RGBA'); lg=Image.open(LOGO/'png/simpleman-logo-800.png').convert('RGBA'); lg=lg.resize((520,int(520*lg.height/lg.width)))
og.alpha_composite(lg,(620,40))
FF='/usr/share/fonts/truetype/sand-box/google/'; d=ImageDraw.Draw(og)
d.text((60,150),'Keep it simple.',font=ImageFont.truetype(FF+'Ultra/Ultra-Regular.ttf',54),fill=(244,241,230))
d.text((60,220),'Keep it cut.',font=ImageFont.truetype(FF+'Yellowtail/Yellowtail-Regular.ttf',78),fill=(200,220,154))
d.text((62,330),'Veteran owned & operated lawn care',font=ImageFont.truetype(FF+'Barlow Condensed/BarlowCondensed-Bold.ttf',36),fill=(246,195,91))
d.text((62,376),'Fruit Cove, FL 32259  ·  (904) 477-5562',font=ImageFont.truetype(FF+'Barlow Condensed/BarlowCondensed-Bold.ttf',36),fill=(244,241,230))
og.convert('RGB').save(A/'og-image.jpg',quality=86)
home(); services(); [svc_page(s) for s in SERVICES]; about(); area(); reviews(); faq(); contact(); notfound()
# sitemap, robots, llms
urls=[k for k in PAGES if k!='404.html']
open(OUT/'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc><lastmod>2026-12-05</lastmod></url>' for u in urls)+'</urlset>\n')
bots=['GPTBot','ChatGPT-User','OAI-SearchBot','ClaudeBot','Claude-Web','anthropic-ai','PerplexityBot','Google-Extended','Applebot-Extended','CCBot','Bytespider','Amazonbot','meta-externalagent','cohere-ai','DuckAssistBot']
open(OUT/'robots.txt','w').write('User-agent: *\nAllow: /\n\n'+''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots)+f'Sitemap: {BASE}sitemap.xml\n')
L=[f'# {NAME}','',f'> Veteran owned and operated lawn care company in {CITY}, Florida ({ZIP}, {COUNTY}). Owner: {OWNER}. Services: lawn mowing, edging and string trimming.','',
'## Business facts',f'- Name: {NAME}',f'- Owner: {OWNER}','- Veteran owned and operated',f'- Based in: {CITY}, {REGION} {ZIP} ({COUNTY})',f'- Phone: {PHONE}',f'- Email: {EMAIL}',f'- Facebook: {FB}','- Hours: not published; call or email to schedule','- Prices: not published; quotes by phone or email','- Equipment: Toro mowing equipment, Stihl string trimmers, Big Tex trailer','',
'## Services']+[f'- [{s["name"]}]({BASE}services/{s["slug"]}.html): {s["short"]}' for s in SERVICES]+['','## Customer review',f'- {REVIEW["n"]} ({REVIEW["src"]}): "{REVIEW["t"]}"','','## Pages']+[f'- [{PAGES[u][0]}]({BASE}{"" if u=="index.html" else u}): {PAGES[u][1]}' for u in urls]+['','## FAQ']+[f'- Q: {q}\n  A: {a}' for q,a in FAQ]
open(OUT/'llms.txt','w').write('\n'.join(L)+'\n')
open(OUT/'.nojekyll','w').write('')
print('built',len(PAGES),'pages ->',OUT)
