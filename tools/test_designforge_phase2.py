"""第二阶段的检索、模板、打包和交互回归。"""
import argparse
import os
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

from designforge_check import META, ROOT, read_yaml
from designforge_demo import ENGINE, EXAMPLE, bundle
from designforge_style import issues, matches

sys.path.insert(0, str(ENGINE.parent.parent / 'scripts'))
from sanitize_audit import audit_file


def verify(condition, label):
    if not condition:
        raise AssertionError(label)


def static_checks(folder):
    profiles = read_yaml(META.read_text('utf-8-sig'))
    for slug, query in [('airbnb', '留白 卡片'), ('linear.app', '暗色 saas'), ('dell-1996', '复古 90s')]:
        verify(not issues(slug, profiles[slug]), slug)
        verify(matches(slug, profiles[slug], query), query)
        verify(not matches(slug, profiles[slug], '无匹配测试词'), slug)
    verify(issues('airbnb', dict(profiles['airbnb'], styleName='Airbnb')), '品牌名误用')
    demo = folder / 'workshop.html'
    bundle(EXAMPLE, demo)
    verify(demo.read_text('utf8') == (ROOT / 'docs/prototypes/interaction-workshop.html').read_text('utf8'),
           '已交付示例与当前引擎不一致')
    try:
        bundle(EXAMPLE, demo)
    except FileExistsError:
        pass
    else:
        raise AssertionError('不得覆盖原有文件')
    verify(audit_file(demo, [], False)['passed'], '教学页资源')
    test = folder / 'invalid.html'
    test.write_text('<img src="//example.com/a"><style>@import "a.css";</style>测试隐私词', encoding='utf8')
    result = audit_file(test, ['测试隐私词'], True)
    verify(not result['passed'] and result['findings']['external_resources']
           and result['findings']['missing_hooks'] and result['findings']['blocklist_hits']
           and '测试隐私词' not in str(result), '脱敏与断网反例')
    archive = ROOT / 'content/page-patterns/real-projects'
    files = [p for p in archive.glob('*.html') if p.name != 'index.html']
    verify(files and all(audit_file(p, [], True)['passed'] for p in files), '存档模板静态审计')
    # 只替换临时副本内的老引擎，保留原始挂载配置和源文件。
    source = (archive / 'folio-download-console.html').read_text('utf8')
    start = source.index('/**\n * DesignForge Real-Project Template')
    end = source.index('})();', source.index('window.DesignForgeCourseware =', start)) + 5
    legacy = folder / 'legacy.html'
    legacy.write_text(source[:start] + ENGINE.read_text('utf8') + source[end:], encoding='utf8')
    verify(audit_file(legacy, [], True)['passed'], '旧模板新引擎静态审计')
    print(f'检索、打包、审计反例与 {len(files)} 个已归档模板通过')
    return demo, legacy


def browser_checks(chrome, demo, legacy):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=str(chrome),
            args=['--disable-breakpad', '--disable-crash-reporter', '--disable-background-networking'])
        page = browser.new_page(offline=True, viewport={'width': 1440, 'height': 900})
        page.set_default_timeout(4500)
        errors = []
        page.on('pageerror', lambda err: errors.append(str(err)))
        page.on('request', lambda req: errors.append('网络访问') if req.url.startswith(('http:', 'https:')) else None)
        page.goto(demo.as_uri())
        page.wait_for_function("() => document.querySelector('#radius').value==='0'")
        page.click('#dfDemoCycleToggle')
        page.click('#dfDemoStep')
        page.wait_for_function("() => document.querySelector('#radius').value==='34'")
        page.click('#dfDemoScenTrigger')
        page.click('#dfDemoReset')
        verify(page.input_value('#radius') == '14', '重置')
        page.click('#dfDemoNextScen')
        page.wait_for_function("() => document.querySelector('#space').value==='6'")
        page.click('#tabSearch')
        page.click('#six')
        page.click('#find')
        verify('没有' in page.inner_text('#result'), '空状态')
        page.click('#recover')
        verify('找到' in page.inner_text('#result'), '恢复')
        verify('手动操作' in page.inner_text('#dfDemoScenTrigger'), '接管')
        for width in (375, 768):
            page.set_viewport_size({'width': width, 'height': 820})
            page.click('#dfDemoScenTrigger')
            verify(page.evaluate("document.documentElement.scrollWidth<=innerWidth"), '窄屏溢出')
            page.keyboard.press('Escape')
        page.emulate_media(reduced_motion='reduce')
        page.reload()
        page.wait_for_selector('#dfDemoCycleToggle')
        verify(page.inner_text('#dfDemoCycleToggle') == '继续', '减少动态效果')
        page.evaluate("""() => {window.testDemo=DesignForgeDemo.mount({
            defaultMode:'tour',stepIntervalMs:120,idleResumeMs:300,
            pageNavOrder:[{key:'shape',sel:'#tabShape'},{key:'search',sel:'#tabSearch'}],
            scenarios:{shape:[{name:'甲',steps:[{sel:'#radius',value:15}]}],
                       search:[{name:'乙',steps:[{sel:'#six'}]}]}});testDemo.resume()}""")
        page.wait_for_function("() => document.body.dataset.page==='search'")
        page.evaluate('testDemo.pause()')
        page.evaluate("""() => {window.testDemo=DesignForgeDemo.mount({waitMs:100,
            scenarios:{search:[{name:'缺项',steps:[{sel:'#absent'}]}]}});testDemo.resume()}""")
        page.wait_for_function("() => document.querySelector('#dfDemoFeedback').textContent.includes('找不到')")
        page.evaluate("""() => {window.testDemo=DesignForgeDemo.mount({autoPlay:false,
            defaultMode:'single',stepIntervalMs:180,idleResumeMs:300,
            scenarios:{search:[{name:'计数',steps:[{sel:'#four',act:()=>window.countSteps++}]}]}});
            window.countSteps=0;}""")
        page.wait_for_timeout(120)
        page.click('#dfDemoStep')
        page.wait_for_function("() => window.countSteps===1")
        page.wait_for_timeout(400)
        verify(page.evaluate('window.countSteps') == 1, '单步不能触发连续播放')
        page.click('#dfDemoCycleToggle')
        page.wait_for_function("() => window.countSteps>=3")
        page.click('#four')
        held = page.evaluate('window.countSteps')
        page.wait_for_timeout(120)
        verify(page.evaluate('window.countSteps') == held, '接管中不能自动执行')
        page.wait_for_function(f"() => window.countSteps > {held}")
        page.evaluate('testDemo.destroy()')
        verify(not page.locator('#dfDemoDock').count(), '卸载')
        page.emulate_media(reduced_motion='no-preference')
        page.set_viewport_size({'width': 1440, 'height': 900})
        page.add_init_script("""window.observedScan=false;
        document.addEventListener('click',e=>{if(e.target.id==='batch-scan')window.observedScan=true}, true)""")
        page.goto(legacy.as_uri())
        page.wait_for_selector('#dfDemoDock')
        page.wait_for_function("() => window.observedScan")
        page.wait_for_selector('#batch-tasks tr[data-index]')
        page.click('#dfDemoCycleToggle')
        verify(page.locator('#batch-tasks tr[data-index]').count() > 0, '旧版扫描演示')
        browser.close()
        verify(not errors, str(errors))
        print('离线交互、旧挂载接口、扫描数据、窄屏、跨页、接管和失败恢复提示通过')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chrome', type=Path, required=True)
    chrome = parser.parse_args().chrome.resolve()
    if chrome.drive.upper() == 'C:' or not chrome.is_file():
        parser.error('请选择非 C 盘的 Chromium')
    (ROOT / '.runtime').mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ROOT / '.runtime') as tmp:
        os.environ.update(TEMP=tmp, TMP=tmp, TMPDIR=tmp)
        browser_checks(chrome, *static_checks(Path(tmp)))
