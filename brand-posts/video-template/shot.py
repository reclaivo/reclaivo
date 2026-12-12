import sys, asyncio
from playwright.sync_api import sync_playwright
times=[float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':720})
    pg.on('console',lambda m:print('console',m.text)); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file:///tmp/vid/scene5.html'); pg.wait_for_function('window.READY===true')
    for t in times:
        pg.evaluate(f'render({t})'); pg.screenshot(path=f'/tmp/vid/t_{t:05.2f}.png')
    b.close()
