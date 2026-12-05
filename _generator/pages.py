from core import *
def passes():
    out=''
    for s in SERVICES:
        ill='<div class="ill ill-mow"><div class="tool" style="width:190px">'+MOWER+'</div></div>' if s['k']=='mowing' else '<div class="ill ill-edge"><span class="line"></span></div>'
        out+=f'''<a class="pass" href="services/{s['slug']}.html">{ill}<div class="body"><span class="no">{s['no']}</span><h3>{s['name']}</h3><p>{s['short']}</p><span class="go">See {s['name'].lower()} {I['arrow']}</span></div></a>'''
    return out
def review_sign():
    r=REVIEW
    return f'''<figure class="ysign" data-r><div class="board"><span class="q" aria-hidden="true">\u201c</span><blockquote><p>{e(r['t'])}</p></blockquote><figcaption>{e(r['n'])}<small>{r['src']} review</small></figcaption></div><span class="stake l" aria-hidden="true"></span><span class="stake r" aria-hidden="true"></span></figure>'''
RIG=[('62%','30%','Stihl string trimmers','Racked on the side rail, ready for the trim work along fences, beds and anywhere a mower can\u2019t reach.'),
     ('41%','50%','Toro mowing equipment','The red Toro rides inside the gate. It does the main job: an even cut across the lawn.'),
     ('21%','58%','The sign on the gate','\u201cSimple Man Lawn Care \u2013 Veteran Owned And Operated\u201d, with Doug\u2019s number, 904-477-5562.'),
     ('31%','87%','Big Tex trailer','A tandem-axle Big Tex trailer hauls the whole setup from yard to yard around 32259.')]
def rig():
    pins=''.join(f'<button class="pin" style="left:{x};top:{y}" aria-label="{e(t)}" aria-pressed="false">{i+1}</button>' for i,(x,y,t,_) in enumerate(RIG))
    lis=''.join(f'<li><button aria-pressed="false"><span class="n">{i+1}</span><span><b>{e(t)}</b><small>{e(d)}</small></span></button></li>' for i,(_,_,t,d) in enumerate(RIG))
    return f'''<section class="sec paper stripes-bg" aria-labelledby="rig-h"><div class="wrap"><div class="rig" data-rig><div data-r><div class="rigphoto">{pic('trailer',sizes='(max-width:900px) 100vw, 60vw')}{pins}</div><p class="sr" aria-live="polite"><span class="rigcap"></span></p></div>
<div data-r><p class="kick">Loaded at sunup</p><h2 id="rig-h">The rig that rolls up to your yard.</h2><p class="lead">This is the real trailer, the real gear and the real sign. Tap a number to look around.</p><ul class="riglist">{lis}</ul></div></div></div></section>'''
def lawn_game():
    return f'''<section class="sec soil stripes-bg" aria-labelledby="lawn-h"><div class="ghost-type" aria-hidden="true">STRIPES</div><div class="wrap"><div class="lawn">
<div data-r><p class="kick">Try the mower</p><h2 id="lawn-h">Go ahead. <span class="script">Mow a stripe.</span></h2><p class="lead">Drag across the yard. Push one way for a light stripe, come back the other way for a dark one. That\u2019s where the bands on a fresh-cut lawn come from: the grass leans the way the mower went and catches the light differently.</p>
<div class="gauge"><span class="odo-cap">Yard mowed</span><div class="bar"><i></i></div><b>0%</b></div><p class="lawn-done" aria-live="polite"></p>
<div class="ctas"><button class="btn mag" id="automow" type="button">{I['mower']}Mow it for me</button><button class="btn ghost" id="resetmow" type="button">Let it grow back</button></div></div>
<div class="lawnbox" data-r><canvas aria-label="Interactive lawn: drag to mow stripes, or use the Mow it for me button" role="img"></canvas><span class="hint">Drag to mow</span><div class="mw" aria-hidden="true">{MOWER}</div></div></div></div></section>'''
def steps():
    S=[('Call or email Doug',f'Call {PHONE} or email {EMAIL}. You\u2019ll be talking to the owner.'),
       ('Tell him about the yard','Where it is, front or back or both, and what it needs: mowing, edging, trimming.'),
       ('Get your price','Every yard is different, so Doug quotes your yard, not a generic list.'),
       ('Fresh cut','The trailer pulls up, and the yard gets mowed, edged and trimmed.')]
    return '<div class="tl"><div class="rail" aria-hidden="true"><i></i></div>'+''.join(f'<div class="step" data-n="{i+1:02d}" data-r><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(S))+'</div>'
def home():
    teas=[('about.html','user','About Doug','Veteran owned and operated. Meet the simple man behind the mower.'),
          ('service-area.html','map','Service area','Fruit Cove, St. Johns County and the 32259 ZIP.'),
          ('faq.html','help','Questions','Pricing, equipment, where he works and how to book.')]
    body=f'''<section class="hero" aria-labelledby="h1">{scene()}<div class="wrap"><div><span class="tag">Veteran owned &amp; operated<small>Owner {OWNER} \u00b7 {CITY}, FL {ZIP}</small></span>
<h1 id="h1" class="split-h">Keep it simple. <span class="script">Keep it cut.</span></h1><p class="lead" data-r>Lawn mowing, clean edges and trimming for yards in {CITY} and the 32259 ZIP, from a veteran who shows up with the trailer loaded.</p>
<div class="ctas" data-r>{btn_call('xl')}{btn_quote('sun xl')}</div></div><div class="sticker"><img src="assets/img/logo-900.webp" width="900" height="706" alt="{SHORT} logo: a man in a cowboy hat pushing a red mower at sunrise" fetchpriority="high"></div></div><a class="scroll-cue" href="#work">Scroll<span></span></a></section>
<div class="marq" aria-label="Services"><div class="track">{''.join('<span>Lawn mowing</span><span>Crisp edging</span><span>String trimming</span><span>Veteran owned &amp; operated</span><span>Making \u201c32259\u201d beautiful</span>' for _ in range(2))}</div></div>
<section class="sec" id="work" aria-labelledby="work-h"><div class="ghost-type" aria-hidden="true">FRESH CUT</div><div class="wrap"><div class="head" data-r><p class="kick">The work</p><h2 id="work-h" class="split-h">Two passes. One clean yard.</h2><p class="lead">Mow it even, then finish it right. That\u2019s the whole idea, and it\u2019s what customers notice.</p></div><div class="passes">{passes()}</div></div></section>
{lawn_game()}
{rig()}
<section class="sec vet" aria-labelledby="vet-h"><div class="wrap" data-r><div class="stars" aria-hidden="true">{I['star']*5}</div><h2 id="vet-h">Veteran owned. <em>And operated.</em></h2><p class="lead">Simple Man Lawn Care LLC belongs to {OWNER}, a veteran. His name and his number are on the card, and he\u2019s the one running the business.</p>
<div class="odo" data-odo role="img" aria-label="ZIP code 32259">{''.join(f'<div class="d"><div class="col" data-v="{c}"></div></div>' for c in '32259')}</div><p class="odo-cap">Making \u201c32259\u201d beautiful</p></div></section>
<section class="sec" aria-labelledby="rev-h" style="padding-bottom:40px"><div class="wrap"><div class="head" data-r style="text-align:center;margin-inline:auto"><p class="kick" style="justify-content:center">Word from the yard</p><h2 id="rev-h">\u201cGrass was cut perfect.\u201d</h2></div><div class="signs">{review_sign()}</div></div></section>
<section class="sec" aria-labelledby="how-h"><div class="wrap"><div class="head" data-r><p class="kick">How it starts</p><h2 id="how-h" class="split-h">From phone call to fresh cut.</h2></div>{steps()}</div></section>
<section class="sec paper" aria-labelledby="more-h"><div class="wrap"><div class="head" data-r><p class="kick">Walk the property</p><h2 id="more-h">Get to know Simple Man.</h2></div><div class="teasers">{''.join(f'<a class="teaser" href="{h}" data-r><span class="ic">{I[ic]}</span><h3>{t}</h3><p>{d}</p><span class="go">Open \u2192</span></a>' for h,ic,t,d in teas)}</div></div></section>
{cta_band()}'''
    faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ[:4]]}
    page('index.html',f'{SHORT} | Veteran-Owned Lawn Mowing in Fruit Cove, FL 32259','Veteran owned and operated lawn care in Fruit Cove, FL 32259: lawn mowing, edging and string trimming from owner Doug Delegal. Call (904) 477-5562 for a quote.',body,[org(),{"@context":"https://schema.org","@type":"WebSite","name":SHORT,"url":BASE}],intro=True)
