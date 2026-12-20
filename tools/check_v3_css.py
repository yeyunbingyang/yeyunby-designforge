"""在断网 Chromium 中，直接按英文规范核对组件、字样及参数实物。"""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from designforge_check import FRONT, read_yaml
from migrate_v3 import render, check_originals
from v3_descriptions import descriptions
from designforge_verify_browser import compare_cover, compare_languages, check_language

ROOT = Path(__file__).resolve().parents[1]
PROBE = r"""spec => {
 const failures=[], counts={}, probe=document.createElement("div")
 document.body.append(probe)
 const token=s=>String(s).replace(/\{([\w-]+)\.([\w-]+)\}/g,(_,a,b)=>spec[a]?.[b]??'UNRESOLVED')
 function test(node,group,name,props) {
  if(!node){failures.push([group,name,'缺少样张']);return}
  probe.style.cssText='all:initial;position:absolute;display:block;box-sizing:border-box'
  for(const [p,v] of Object.entries(props))if(v!=null)probe.style.setProperty(p,token(v))
  const actual=getComputedStyle(node),expected=getComputedStyle(probe)
  for(const [p,v] of Object.entries(props))if(v!=null){
   counts[group]=(counts[group]||0)+1
   const a=actual.getPropertyValue(p),b=expected.getPropertyValue(p)
   if(!CSS.supports(p,token(v))||a!==b)failures.push([group,name,p,token(v),b,a])
  }
 }
 function type(t){
  if(!t)return {}
  return {'font-size':t.fontSize,'font-weight':t.fontWeight,'font-family':CSS.supports('font-family',t.fontFamily)?t.fontFamily:JSON.stringify(t.fontFamily),
   'line-height':t.lineHeight,'letter-spacing':t.letterSpacing,'text-decoration-line':t.textDecoration,
   'text-transform':t.textTransform,'font-feature-settings':t.fontFeature?.split(',').map(s=>'"'+s.replace(/["'\s]/g,'')+'"').join(', ')}
 }
 for(const el of document.querySelectorAll('main details'))el.open=true
 document.querySelectorAll('main *').forEach(el=>el.style.transition='none')
 const nodes=new Map(Array.from(document.querySelectorAll('main [data-token]'),el=>[el.dataset.token,el]))
 for(const [group,p] of Object.entries({colors:'background-color',rounded:'border-radius',spacing:'width',typography:'font-size'})){
  for(const [key,val] of Object.entries(spec[group]||{})){
   const name=group+'.'+key+(group==='typography'?'.fontSize':'')
   test(nodes.get(name),group,key,group==='typography'?type(val):{[p]:val})
  }
 }
 const details=new Map(Array.from(document.querySelectorAll('main details'),el=>[el.querySelector('summary')?.textContent.trim(),el]))
 for(const [key,v] of Object.entries(spec.components||{})){
  const node=details.get(key)?.querySelector('.stage > :first-child')
  const font=s=>type(spec.typography?.[s?.slice(1,-1).split('.')[1]])
  const edge=v.border?.startsWith('0 0 ')
  test(node,'components',key,{'background-color':v.backgroundColor,color:v.textColor,'border-radius':v.rounded,
    padding:v.padding,width:v.width??v.size,height:typeof v.height==='number'?v.height+'px':v.height??v.size,
    [edge?'border-bottom':v.border==='none'?'border-style':'border']:edge?v.border.substring(4):v.border,'border-color':v.borderColor,
    'box-shadow':v.shadow,'aspect-ratio':v['aspect-ratio'],...font(v.typography),
    'border-left':v.activeIndicator?'1px solid '+v.activeIndicator:null,
    'border-bottom':v['item-divider']?'1px solid '+v['item-divider']:edge?v.border.substring(4):null})
  if(v.headerTypography){
   test(node?.querySelector('th'),'header',key,{'background-color':v.headerBackground,padding:v.cellPadding,...font(v.headerTypography)})
   test(node?.querySelector('td'),'cell',key,{padding:v.cellPadding,'border-bottom':'1px solid '+v.rowBorder,...font(v.bodyTypography)})
  }
  if(v.captionTypography)test(node?.querySelector('small'),'caption',key,font(v.captionTypography))
 }
 probe.remove()
 return {counts,failures,rules:Array.from(document.querySelectorAll('main [data-rule]'),n=>n.textContent)}
}"""


def run(folder, page):
    en = (folder / "DESIGN.md").read_text("utf8")
    zh = (folder / "DESIGN.zh.md").read_text("utf8").split("## 设计词元原值")[0]
    front = FRONT.match(en)
    spec = read_yaml(front[1])
    page.goto((folder / "index.html").resolve().as_uri())
    data = page.evaluate("JSON.parse(document.querySelector('#df-source').textContent)")
    assert data["text"] == en and data["zh"] == render(zh.strip()), folder.name
    assert data["html"] == render(en[front.end():]), folder.name
    assert all(data.get(k) == v for k, v in spec.items()), folder.name
    indices = page.evaluate("Array.isArray(links[0]) ? links[brand] : links")
    original = descriptions(en, zh, indices)
    page.evaluate("document.fonts.ready.then(()=>true)")
    delta = compare_cover(folder / "cover.webp", page.screenshot(animations="disabled"))
    page.locator("nav button").nth(1).click()
    row = page.evaluate(PROBE, spec)
    row["coverDelta"] = delta
    row["review"] = []
    if delta is None or delta > 3:
        row["review"].append("复核首页与封面差异")
    notes = page.locator("main [data-rule] + .note").all_text_contents()
    page.locator("nav button").nth(2).click()
    pairs = page.locator("main [data-rule]").evaluate_all("els=>els.map(e=>[+e.dataset.rule,e.textContent])")
    rules = row.pop("rules")
    both = page.locator("main [data-rule]").evaluate_all("els=>els.map(e=>[+e.dataset.rule,e.nextElementSibling.textContent])")
    if (data.get("rules") != original or rules != [pair[0] for pair in original]
            or notes != [pair[1] for pair in original] or sorted(both) != list(map(list, enumerate(notes)))
            or sorted(pairs) != list(map(list, enumerate(rules)))):
        row["failures"].append(["描述", len(rules), len(pairs)])
    controls, source, translation = compare_languages(page, en[front.end():], zh, row)
    for mode, button in controls.items():
        button.click()
        check_language(page, mode, source, translation, row)
    row["chapters"] = len(source)
    return row


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--root", type=Path, default=ROOT / "content/design-systems")
    parser.add_argument("--chrome", type=Path, required=True)
    args = parser.parse_args()
    check_originals()
    results = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=str(args.chrome))
        page = browser.new_page(offline=True, viewport={"width":1440,"height":900})
        page.set_default_timeout(5000)
        for file in sorted(args.root.glob("*/DESIGN.md")):
            results[file.parent.name] = run(file.parent, page)
        browser.close()
    assert results
    args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2), "utf8")
    failures = sum(len(row["failures"]) for row in results.values())
    print(len(results), "套，差异", failures)
    raise SystemExit(int(bool(failures)))
