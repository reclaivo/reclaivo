import sys
from playwright.sync_api import sync_playwright
vid=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); step=int(sys.argv[4]) if len(sys.argv)>4 else 1; FPS=30
import os
os.makedirs(f'/tmp/vid/work/v{vid}/fr',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1280,'height':720})
    pg.on('pageerror',lambda e:print('ERR',e))
    pg.on('console',lambda m:print('C',m.text) if m.type=='error' else None)
    pg.goto(f'file:///tmp/vid/work/v{vid}.html'); pg.wait_for_function('window.READY===true',timeout=30000)
    for i in range(a,b,step):
        pg.evaluate(f'render({i/FPS})')
        pg.screenshot(path=f'/tmp/vid/work/v{vid}/fr/f_{i:05d}.jpg',type='jpeg',quality=90)
    br.close()
