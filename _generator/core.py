import json, html, re, shutil, sys
from pathlib import Path
from PIL import Image
from data import *
from icons import I
e=html.escape
GEN=Path(__file__).parent; OUT=Path('/workspace/site14/site'); LOGO=Path('/workspace/site14/logo')
if len(sys.argv)>1: BASE=sys.argv[1]
REPO='/'+BASE.rstrip('/').split('/')[-1]+'/'
PAGES={}
def dims(n,w=1600): return Image.open(GEN/'assets/img'/f'{n}-{w}.webp').size
ALT={'trailer':'Simple Man Lawn Care trailer loaded with a Toro mower and Stihl string trimmers, with the sign reading Veteran Owned And Operated, 904-477-5562',
'trailer-wide':'Simple Man Lawn Care trailer and equipment parked on a residential street',
'shirt':'Back of an olive Simple Man Lawn Care work shirt with the logo and 904-477-5562',
'card':'Doug Delegal\u2019s Simple Man Lawn Care business card: 904-477-5562, simplemanlawncarellc@gmail.com, Veteran Owned and Operated'}
def pic(n,cls='',sizes='(max-width:900px) 100vw, 50vw',eager=False,alt=None):
    w,h=dims(n); w8,_=dims(n,800)
    return (f'<img src="assets/img/{n}-1600.webp" srcset="assets/img/{n}-800.webp {w8}w, assets/img/{n}-1600.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(ALT[n] if alt is None else alt)}" '
            +('fetchpriority="high"' if eager else 'loading="lazy"')+' decoding="async"'+(f' class="{cls}"' if cls else '')+'>')
def btn(href,label,cls='',icon=None):
    return f'<a class="btn mag {cls}" href="{href}">{I[icon] if icon else ""}{label}</a>'
def btn_call(cls=''): return btn(f'tel:{TEL}',f'Call {PHONE}',cls,'phone')
def btn_quote(cls='sun'): return btn('contact.html#quote','Get a yard quote',cls,'arrow')
MOWER='''<svg viewBox="0 0 220 130" aria-hidden="true" class="mwsvg"><g><path d="M30 18 L78 70" stroke="#1d1f18" stroke-width="7" stroke-linecap="round"/><path d="M20 12 L40 24" stroke="#1d1f18" stroke-width="9" stroke-linecap="round"/><path d="M40 20 L86 70" stroke="#2a2d24" stroke-width="4" stroke-linecap="round" opacity=".6"/>
<rect x="104" y="40" width="54" height="34" rx="7" fill="#24261f"/><rect x="112" y="32" width="30" height="12" rx="4" fill="#3a3d33"/><rect x="146" y="46" width="8" height="18" rx="2" fill="#555a48"/>
<path d="M62 74 Q70 62 98 62 L186 62 Q206 64 208 84 L208 92 L60 92 Z" fill="#D94A22"/><path d="M70 70 L196 70" stroke="#F08A5F" stroke-width="4" stroke-linecap="round" opacity=".8"/><path d="M60 92 L208 92 L204 98 L64 98Z" fill="#8f2d12"/>
<g class="wh"><circle cx="82" cy="104" r="17" fill="#1d1f18"/><circle cx="82" cy="104" r="7" fill="#C9CCBF"/><path d="M82 90v28M68 104h28" stroke="#3a3d33" stroke-width="3"/></g>
<g class="wh"><circle cx="186" cy="106" r="15" fill="#1d1f18"/><circle cx="186" cy="106" r="6" fill="#C9CCBF"/><path d="M186 94v24M174 106h24" stroke="#3a3d33" stroke-width="3"/></g></g></svg>'''
def scene():
    rays=''.join(f'<polygon points="{800-14},{640-195} {800+14},{640-195} {800},{640-300}" transform="rotate({i*18} 800 640)"/>' for i in range(20))
    pines=''.join(f'<path d="M{x} {y} l{-s*.5} {s*1.1} h{s} z M{x} {y+s*.5} l{-s*.62} {s*1.2} h{s*1.24} z" fill="#0f2009"/>' for x,y,s in [(110,560,46),(160,540,58),(215,570,42),(1460,560,50),(1515,545,60),(1565,575,40),(300,590,34)])
    blades=''.join(f'<path d="M{x} 900 q{(i%3-1)*6} -{18+(i*37)%30} {(i%5-2)*7} -{34+(i*53)%40} q4 18 {8+(i%3)*2} {34+(i*53)%40}z" fill="{"#1e4214" if i%2 else "#2a5a1b"}"/>' for i,x in enumerate(range(-10,1620,22)))
    T=5.2; dl=1.2
    return f'''<svg class="scene" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><radialGradient id="sg"><stop offset="0" stop-color="#FFF1B8"/><stop offset=".45" stop-color="#F6C35B"/><stop offset="1" stop-color="#F39A2B"/></radialGradient><radialGradient id="glow"><stop offset="0" stop-color="#F6C35B" stop-opacity=".55"/><stop offset="1" stop-color="#F39A2B" stop-opacity="0"/></radialGradient>
<pattern id="shag" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#2b5a1c"/><path d="M3 14 l1-6 M10 14 l-1-8" stroke="#346b23" stroke-width="1.6"/></pattern></defs>
<g class="sunpos"><g class="sunup"><circle cx="800" cy="640" r="430" fill="url(#glow)"/><g class="rays" fill="#F6C35B" opacity=".55">{rays}</g><circle cx="800" cy="640" r="175" fill="url(#sg)"/></g></g>
<path d="M0 640 C200 590 380 600 560 632 S900 590 1100 622 1400 588 1600 632 V900 H0Z" fill="#1b3812"/>{pines}
<path d="M0 700 C300 655 600 690 900 676 S1400 652 1600 686 V900H0Z" fill="#245019"/>
<rect x="0" y="716" width="1600" height="184" fill="url(#shag)"/>
<rect y="716" width="1600" height="34" fill="#5E9A2E"/><rect y="750" width="1600" height="42" fill="#7DBA3A"/>
<rect class="cutband" style="--d:{T*1600/2120:.2f}s;--dl:{dl+T*260/2120:.2f}s" y="792" width="1600" height="52" fill="#5E9A2E"/>
<g class="mower" style="--d:{T}s;--dl:{dl}s"><g transform="translate(0 744) scale(.9)">{MOWER.replace('class="mwsvg"','width="220" height="130"')}</g><g fill="#9BD45A"><circle class="chaff" cx="40" cy="840" r="3"/><circle class="chaff" style="animation-delay:-.2s" cx="30" cy="832" r="2.5"/><circle class="chaff" style="animation-delay:-.35s" cx="48" cy="828" r="2"/></g></g>
<g class="blades">{blades}</g></svg>'''
EDGE_TOP=lambda fill: f'<svg class="edge" viewBox="0 0 1600 46" preserveAspectRatio="none" aria-hidden="true"><path fill="{fill}" d="M0 46 V30 '+' '.join(f'L{x} {8+((x*7)%26)} L{x+10} {28+((x*3)%14)}' for x in range(10,1600,20))+' L1600 30 V46Z"/></svg>'
def header(cur):
    def a(fn,l):
        c=' aria-current="page"' if fn==cur or (fn=='services.html' and cur.startswith('services/')) else ''
        return f'<a href="{fn}"{c}>{l}</a>'
    items=[]
    for fn,l in NAV[1:]:
        if fn=='services.html':
            sub=''.join(f'<a href="services/{s["slug"]}.html">{s["name"]}</a>' for s in SERVICES)
            items.append(f'<div class="has">{a(fn,l)}<div class="menu">{a("services.html","All services")}{sub}</div></div>')
        else: items.append(a(fn,l))
    mob=''.join(f'<a href="{fn}">{l}</a>'+(''.join(f'<a class="sub" href="services/{s["slug"]}.html">{s["name"]}</a>' for s in SERVICES) if fn=='services.html' else '') for fn,l in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="meter" aria-hidden="true"><i></i><b></b></div>
<header class="hdr"><div class="wrap"><a class="brand" href="index.html" aria-label="{SHORT} home"><img src="assets/img/logo-240.webp" width="240" height="188" alt="{SHORT} logo"></a>
<nav class="nav" aria-label="Main">{''.join(items)}</nav>{btn_call('call')}<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile"><button class="x" aria-label="Close menu">\u00d7</button>{mob}<div class="ctas">{btn_call()}{btn_quote()}</div></nav>'''
def footer():
    hills='<svg class="hills" viewBox="0 0 1600 80" preserveAspectRatio="none" aria-hidden="true"><path d="M140 8 l-9 20.7 h18 z M140 16.1 l-11.25 21.599999999999998 h22.5 z" fill="#0B0C08"/><path d="M168 2 l-11 25.299999999999997 h22 z M168 11.9 l-13.75 26.4 h27.5 z" fill="#0B0C08"/><path d="M196 12 l-8 18.4 h16 z M196 19.2 l-10.0 19.2 h20.0 z" fill="#0B0C08"/><path d="M1380 6 l-10 23.0 h20 z M1380 15.0 l-12.5 24.0 h25.0 z" fill="#0B0C08"/><path d="M1410 0 l-12 27.599999999999998 h24 z M1410 10.8 l-15.0 28.799999999999997 h30.0 z" fill="#0B0C08"/><path d="M1440 10 l-8 18.4 h16 z M1440 17.2 l-10.0 19.2 h20.0 z" fill="#0B0C08"/><path d="M0 80 V46 C200 18 380 34 560 44 S900 20 1100 38 1400 14 1600 40 V80Z" fill="#0B0C08"/></svg>'
    return f'''<footer class="foot">{hills}<div class="wrap"><div class="grid">
<div><img class="logo" src="assets/img/logo-480.webp" width="480" height="376" alt="{SHORT} logo" loading="lazy"><p>Veteran owned and operated lawn care in {CITY}, Florida. Making \u201c32259\u201d beautiful.</p></div>
<div><h3>Pages</h3><ul>{''.join(f'<li><a href="{fn}">{l}</a></li>' for fn,l in NAV)}</ul></div>
<div><h3>Services</h3><ul>{''.join(f'<li><a href="services/{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)}<li><a href="contact.html#quote">Yard quote</a></li></ul></div>
<div><h3>Reach Doug</h3><ul><li><b>{NAME}</b></li><li>{CITY}, {REGION} {ZIP} \u00b7 {COUNTY}</li><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Call or email to set up a visit</li><li><a href="{FB}" rel="noopener" target="_blank">Facebook</a></li></ul></div></div>
<div class="fine"><span>\u00a9 2026 {NAME}. Veteran owned and operated.</span><span>Type \u201cmow\u201d anywhere for a fresh stripe.</span></div></div></footer>
<div class="mbar">{btn_call()}{btn_quote()}</div><div class="pill">Design preview by RGWebD<button aria-label="Dismiss preview note">\u00d7</button></div><template id="mowersvg">{MOWER}</template>'''
def org(extra=None):
    d={"@context":"https://schema.org","@type":["LocalBusiness","HomeAndConstructionBusiness"],"@id":BASE+"#business","name":NAME,"alternateName":SHORT,
       "description":"Veteran owned and operated lawn care in Fruit Cove, Florida (ZIP 32259): lawn mowing, edging and string trimming.",
       "url":BASE,"telephone":"+1-904-477-5562","email":EMAIL,"logo":BASE+"assets/logo-512.png","image":[BASE+"assets/img/trailer-1600.webp",BASE+"assets/og-image.jpg"],
       "address":{"@type":"PostalAddress","addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
       "areaServed":[{"@type":"Place","name":"Fruit Cove, FL"},{"@type":"Place","name":"ZIP code 32259, Florida"},{"@type":"AdministrativeArea","name":"St. Johns County, Florida"}],
       "founder":{"@type":"Person","name":OWNER},"sameAs":[FB,"https://simplemanlawncare.com"],
       "knowsAbout":["Lawn mowing","Lawn edging","String trimming"],
       "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s['name'],"url":BASE+f"services/{s['slug']}.html"}} for s in SERVICES],
       "review":[{"@type":"Review","author":{"@type":"Person","name":REVIEW['n']},"reviewBody":REVIEW['t'],"publisher":{"@type":"Organization","name":"Facebook"}}]}
    return d
def crumbs(trail):
    items=''.join((f'<li><a href="{h}">{e(l)}</a></li>' if h else f'<li aria-current="page">{e(l)}</li>') for h,l in trail)
    ld={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":l,"item":BASE+(h or '').replace('index.html','')} for i,(h,l) in enumerate(trail) if h is not None or True]}
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{items}</ol></nav>',ld
def ihero(trail,kick,h1,lead,fn,script=None):
    c,ld=crumbs(trail)
    sc=f' <span class="script">{script}</span>' if script else ''
    return f'''<section class="ihero"><div class="sunsm" aria-hidden="true"></div><div class="wrap">{c}<p class="kick">{kick}</p><h1 class="split-h">{h1}{sc}</h1><p class="lead" data-r>{lead}</p><div class="ctas" data-r>{btn_call()}{btn_quote('ghost')}</div></div></section>''',ld
def cta_band(title='Let\u2019s get your yard cut.',sub=f'Call Doug at {PHONE} or send a yard quote request. Tell him where the yard is and what it needs.',big='FRESH CUT'):
    return f'''<section class="cta" aria-labelledby="cta-h"><div class="big" aria-hidden="true">{big}</div><div class="wrap" data-r><p class="kick" style="justify-content:center">Sunup \u00b7 Next stop, your yard</p><h2 id="cta-h">{title}</h2><p class="lead">{sub}</p><div class="ctas">{btn_call('xl')}{btn_quote('sun xl')}</div><p class="note">Keep it simple.</p></div></section>'''
def page(fn,title,desc,body,lds=(),intro=False,cur=None):
    can=BASE+('' if fn=='index.html' else fn)
    ldj=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    it=f'<div class="intro" role="presentation"><div class="isun"></div><div class="igrass"></div><div class="istripe"></div><img src="assets/img/logo-480.webp" width="480" height="376" alt=""><button class="iskip" type="button">Skip intro</button></div>' if intro else ''
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{can}">
<meta name="theme-color" content="#0B0C08"><meta property="og:type" content="website"><meta property="og:site_name" content="{SHORT}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{can}"><meta property="og:image" content="{BASE}assets/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Simple Man Lawn Care logo over a sunrise lawn"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}assets/og-image.jpg">
<link rel="icon" href="favicon.ico" sizes="48x48"><link rel="icon" href="assets/favicon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="manifest" href="assets/site.webmanifest">
<link rel="preload" href="assets/fonts/ultra.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="assets/styles.css">{ldj}</head>
<body>{it}{header(cur or fn)}<main id="main">{body}</main>{footer()}<script src="assets/script.js" defer></script></body></html>'''
    depth=fn.count('/')
    if depth:
        pre='../'*depth
        h=re.sub(r'(href|src|srcset)="(?!https?:|#|mailto:|tel:|sms:|data:|\.\./|/)([^"]*)"',lambda m:f'{m.group(1)}="'+(', '.join(pre+p.strip() for p in m.group(2).split(',')) if m.group(1)=='srcset' else pre+m.group(2))+'"',h)
    if fn=='404.html':
        h=re.sub(r'(href|src|srcset)="(?!https?:|#|mailto:|tel:|sms:|data:|/)([^"]*)"',lambda m:f'{m.group(1)}="'+(', '.join(REPO+p.strip() for p in m.group(2).split(',')) if m.group(1)=='srcset' else REPO+m.group(2))+'"',h)
    PAGES[fn]=(title,desc)
    p=OUT/fn; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(h)
