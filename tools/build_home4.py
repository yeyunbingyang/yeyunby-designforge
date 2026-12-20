"""在隔离副本生成品牌首页和同版封面。"""
import json, re, shutil, sys
from pathlib import Path
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright
from PIL import Image
from io import BytesIO
from migrate_v3 import check_originals, sha, LIB, ROOT, FILES, TEMPLATES

CONFIG = TEMPLATES / 'home4'
WORK = ROOT / '.runtime/home4'
BATCHES = json.loads((CONFIG / 'batches.json').read_text('utf8'))
SOURCE,OUT = WORK/'source', WORK/'stage'


def design(slug, html, batch):
    if any(marker in html for marker in ('hero dfhero', 'data-home4', 'dataset.hf')):
        raise ValueError('请使用第四阶段前的源稿')
    if batch == 1:
        code = (CONFIG / (slug+'.html')).read_text('utf8')
        return html.replace('<html ','<html data-home4 ').replace('if(n===0)startHero();', '').replace('</html>',code+'</html>')
    if batch == 10:
        return html
    recipes = {}
    for f in TEMPLATES.glob('home-*.txt'):
        for line in f.read_text('utf-8-sig').splitlines():
            if '|' in line and not line.lstrip().startswith('//'):
                name, _, expression = line.partition('|')
                if name.strip() in recipes: raise ValueError(name)
                recipes[name.strip()] = expression.strip().rstrip(';')
    first = html.index('function home(){')
    last = html.index('<div class="introLine">',first)
    prefix = html[first:last]
    art = prefix[prefix.index('<div class="exhibit"'):prefix.index('<button type="button" id="sceneSwitch"')]
    body = """function home(){
 const title=esc(profile().styleName),brand=esc(d.label),photo=L.photo||''
 const art=ARC
 const pause='<button type="button" id="sceneSwitch">暂停 · '+sceneName+'</button>'
 const links='<div class="dfactions"><button class="cta" onclick="go(3)">体验实例 ↗</button><button class="plain" onclick="go(1)">设计参数</button><button class="plain" onclick="go(2)">阅读规范</button></div>'
 const composition=(COMPOSE)
 return OPENING""".replace('ARC',chr(96)+art+chr(96)).replace('COMPOSE',recipes[slug]).replace('OPENING',chr(96)+'<div class="hero dfhero">$'+'{composition}</div>\n ')
    html = html[:first]+body+html[last:]
    return html.replace('</style>',(CONFIG/'base.css').read_text('utf8')+'\n</style>',1)


def capture(browser, slug, batch):
    origin = SOURCE / slug
    if origin.exists() and any(sha(origin/n) != sha(LIB/slug/n) for n in FILES):
        raise ValueError('源稿与在用文件不一致，停止生成以保护后续修改')
    if not origin.exists():
        origin.mkdir(parents=True)
        for n in FILES: shutil.copyfile(LIB/slug/n,origin/n)
    html = design(slug,(origin/'index.html').read_text('utf8'),batch)
    dest = OUT/slug
    dest.mkdir(parents=True,exist_ok=True)
    for n in FILES: shutil.copyfile(origin/n,dest/n)
    (dest/'index.html').write_bytes(html.encode())
    errors=[]
    pg=browser.new_page(offline=True)
    pg.on('pageerror',lambda e:errors.append(str(e)[:140]))
    pg.set_default_timeout(3000)
    try:
        for width,height in [(1440,900),(960,780)]:
            pg.set_viewport_size({'width':width,'height':height})
            pg.goto((dest/'index.html').as_uri())
            pg.evaluate('document.fonts.ready.then(()=>true)')
            pg.wait_for_timeout(120)
            assert not errors,errors
            assert pg.locator('.hero h1:visible').count()==1,'标题'
            assert pg.locator('nav button').count()==4
            assert not pg.locator('main input[type=range]:visible').count()
            overflow=pg.evaluate("document.documentElement.scrollWidth-innerWidth")
            assert overflow<=1,('溢出',width,overflow)
            if batch not in [1,10]:
                assert pg.locator('.dfhero .exhibit:visible').count()==1,'主视觉'
                assert pg.locator('#sceneSwitch:visible').count()==1,'暂停'
            im=Image.open(BytesIO(pg.screenshot(animations='disabled'))).convert('RGB')
            if width==1440:im.save(dest/'cover.webp',lossless=True,method=2)
            im.resize((432,round(height*432/width))).save(WORK/f'{slug}-{width}.jpg',quality=90)
        if batch not in [1,10]:
            pg.locator('#sceneSwitch').click()
            assert '继续' in pg.locator('#sceneSwitch').inner_text()
            pg.locator('#sceneSwitch').click()
        for i in [1,2,3,0]:
            pg.locator('nav button').nth(i).click()
            assert pg.locator('nav button').nth(i).get_attribute('aria-current')=='page'
        assert not errors,errors
    finally:
        pg.close()
    if batch == 10:
        for n in FILES: shutil.copyfile(origin/n,dest/n)
        return
    meta=(origin/'metadata.yaml').read_text('utf8')
    for name in ('index.html','cover.webp'):
        assert sha(origin/name) in meta
        meta=meta.replace(sha(origin/name),sha(dest/name))
    meta=re.sub('(?m)^  generatedAt: .+$',"  generatedAt: '"+datetime.now(timezone.utc).isoformat(timespec='seconds')+"'",meta)
    meta=re.sub('(?m)^  browser: .+$','  browser: '+browser.version,meta)
    (dest/'metadata.yaml').write_bytes(meta.encode())


if __name__=='__main__':
    check_originals()
    selected=set(sys.argv[1:])
    failed=[]
    with sync_playwright() as pw:
        chrome=next(Path('X:/ToolOrbit/.runtime/cft/chrome').glob('*/chrome-win64/chrome.exe'))
        browser=pw.chromium.launch(executable_path=str(chrome))
        for i,(_,slugs,_) in enumerate(BATCHES,1):
            for s in slugs.split():
                if selected and str(i) not in selected and s not in selected:continue
                try:
                    capture(browser,s,i)
                    print(i,s,'OK',flush=True)
                except Exception as e:
                    print(i,s,'FAIL',str(e)[:180],flush=True)
                    failed.append(s)
        browser.close()
    sys.exit(int(bool(failed)))
