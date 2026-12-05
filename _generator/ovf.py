import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in (1440,390):
            pg=await b.new_page(viewport={'width':w,'height':900})
            await pg.goto(sys.argv[1],wait_until='load'); await pg.wait_for_timeout(800)
            r=await pg.evaluate('''()=>{const W=document.documentElement.clientWidth;const out=[];document.querySelectorAll('body *').forEach(el=>{const r=el.getBoundingClientRect();if(r.right>W+1&&r.width>0){let p=el.parentElement,clip=false;while(p&&p!==document.body){const s=getComputedStyle(p);if(s.overflowX!=='visible'||s.overflow!=='visible'){clip=true;break}p=p.parentElement}if(!clip)out.push(el.tagName+'.'+el.className+' '+Math.round(r.right))}});return [document.documentElement.scrollWidth,W,out.slice(0,15)]}''')
            print(w,r)
        await b.close()
asyncio.run(main())
