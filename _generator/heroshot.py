import sys, asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(1440,900),(390,844)]:
            ctx=await b.new_context(viewport={'width':w,'height':h})
            await ctx.add_init_script("try{sessionStorage.setItem('sm-intro','1')}catch(e){}")
            pg=await ctx.new_page(); await pg.goto(sys.argv[1],wait_until='load'); await pg.wait_for_timeout(float(sys.argv[3]))
            await pg.screenshot(path=f'/workspace/site14/screenshots/{sys.argv[2]}-{w}.png'); await ctx.close()
        await b.close()
asyncio.run(main())
