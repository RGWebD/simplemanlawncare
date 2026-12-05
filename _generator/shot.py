import sys, asyncio
from playwright.async_api import async_playwright
base=sys.argv[1]; tag=sys.argv[2]; pages=sys.argv[3].split(',')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(1440,900),(390,844)]:
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
            await ctx.add_init_script("try{sessionStorage.setItem('sm-intro','1')}catch(e){}")
            pg=await ctx.new_page(); errs=[]
            pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
            for pa in pages:
                await pg.goto(base+pa,wait_until='load'); await pg.wait_for_timeout(600)
                hh=await pg.evaluate('document.documentElement.scrollHeight')
                for y in range(0,hh,500):
                    await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60)
                await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(5500 if pa=='' else 800)
                await pg.screenshot(path=f'/workspace/site14/screenshots/{tag}-{(pa or "index").replace("/","_").replace(".html","")}-{w}.png',full_page=True)
            print(w,'errors',errs)
            await ctx.close()
        await b.close()
asyncio.run(main())
