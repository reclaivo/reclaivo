from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1280,'height':720})
    pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file:///tmp/vid/scene5.html'); pg.wait_for_function('window.READY===true')
    bad={}
    for i in range(0,1278,3):
        t=i/30
        r=pg.evaluate('''(t)=>{render(t);const out=[];document.querySelectorAll('.scene').forEach(sc=>{if(getComputedStyle(sc).visibility=='hidden'||+sc.style.opacity<.5)return;[...sc.children].forEach(e=>{if(+e.style.opacity<.5)return;const r=e.getBoundingClientRect();if(r.width<5||r.width>1250)return;if(r.left<64||r.top<64||r.right>1216||r.bottom>656)out.push([sc.id,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom),e.textContent.slice(0,22)])})});return out}''',t)
        for x in r: bad.setdefault(tuple(x[:1]+x[5:]),[]).append((round(t,1),x[1:5]))
    for k,v in bad.items(): print(k,v[0],v[-1],len(v))
    b.close()
