"""在离线浏览器中核对首页交互与动画时间。"""
from pathlib import Path
from playwright.sync_api import sync_playwright

out=Path(__file__).resolve().parents[1]/'content/design-systems'
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=str(next(Path('X:/ToolOrbit/.runtime/cft/chrome').glob('*/chrome-win64/chrome.exe'))))
 pg=browser.new_page(offline=True)
 pg.set_default_timeout(3500)
 errors=[]
 pg.on('pageerror',lambda e:errors.append(str(e)[:140]))
 for s in ['miro','ibm','spotify']:
  for w,h in [(1440,900),(960,780)]:
   pg.set_viewport_size({'width':w,'height':h})
   pg.goto((out/s/'index.html').resolve().as_uri())
   pg.locator('.hero h1').wait_for()
   pg.wait_for_timeout(980)
   assert pg.locator('nav button').count()==4 and not pg.locator('input[type=range]:visible').count()
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   if s=='miro':
    pg.locator('.btask button').first.press('Enter');assert '8' in pg.locator('#bsum').inner_text()
    pg.locator('.btask button').last.click();assert '8' in pg.locator('#bsum').inner_text()
    pg.locator('#breset').click();assert '7' in pg.locator('#bsum').inner_text()
   if s=='ibm':
    pg.locator('.cFilm button').nth(1).press('Enter');assert '81%' in pg.locator('.hfStats').inner_text()
    pg.locator('.cFoot button').click();assert '63%' in pg.locator('.hfStats').inner_text()
   if s=='spotify':
    pg.locator('.playHF').press('Enter');pg.locator('.hfPlayer button').nth(2).click()
    assert 'Dawn Signals' in pg.locator('.canvas').text_content()
    pg.locator('.hfPlayer button').last.click()
    assert pg.locator('.hfPlayer button').last.get_attribute('aria-pressed')=='true'
   for i in (1,2,3,0):
    pg.locator('nav button').nth(i).click()
    assert pg.locator('nav button').nth(i).get_attribute('aria-current')=='page'
   pg.locator('.hero h1').wait_for()
   print(s,w,errors,flush=True)
  assert not errors
 p=pg
 p.set_viewport_size({"width":1440,"height":900})
 count=0
 for f in out.glob('*/index.html'):
  if f.parent.name in ['airbnb','linear.app','dell-1996','spotify','miro','ibm']:continue
  p.goto(f.resolve().as_uri())
  try:
   p.wait_for_timeout(100)
   p.locator('#sceneSwitch').click()
   def times():
    p.wait_for_timeout(70)
    return p.evaluate("Array.from(document.querySelectorAll('.exhibit [data-pose]'),n=>n.getAnimations()[0].currentTime)")
   t=times()
   assert t==times() and t
   p.locator('#sceneSwitch').click()
   assert times()[0]>t[0]
   count+=1
  except Exception as e:print(f.parent.name,str(e)[:65],flush=True)
 print('OK',count)
 assert count==79 and not errors
 browser.close()
