import sys
from playwright.sync_api import sync_playwright
a,b=int(sys.argv[1]),int(sys.argv[2]); FPS=30
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1280,'height':720})
    pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file:///tmp/vid/scene5.html'); pg.wait_for_function('window.READY===true')
    for i in range(a,b):
        pg.evaluate(f'render({i/FPS})')
        pg.screenshot(path=f'/tmp/vid/fr6/f_{i:05d}.jpg',type='jpeg',quality=92)
        if i%100==0: print(i,flush=True)
    br.close()
