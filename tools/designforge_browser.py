"""用本地 Chromium 离线回归设计系统实验原型，不读写系统剪贴板。"""
import argparse
import os
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / 'docs/prototypes/design-systems-lab.html'


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def check(page, slug, index):
    page.locator('nav button').first.click()
    page.locator('.intro select').select_option(str(index))
    original = (ROOT / 'content/design-systems' / slug / 'specification/DESIGN.md')
    require(page.locator('nav button').all_text_contents() ==
            ['首页', 'HTML 参数化说明', 'HTML 化 MD', '相关实例'], '导航不符')
    if not original.is_file():
        require(page.locator('#copy').is_disabled(), '缺稿时应停用复制')
        print(slug, '缺稿保护通过，跳过正文')
        return
    page.locator('#copy').click()
    copied = page.evaluate('window.testCopy')
    require(copied.replace('\r\n', '\n') == original.read_text('utf-8'), f'{slug} 复制与原文不同')
    for width in (1440, 768, 375):
        page.set_viewport_size({'width': width, 'height': 840})
        for n in range(4):
            page.locator('nav button').nth(n).click()
            require(page.evaluate('document.documentElement.scrollWidth <= innerWidth'),
                    f'{slug} {width}px 第 {n+1} 页横向溢出')
            if n == 1:
                require(page.locator('article section').count() == 10, '参数分类缺失')
                rules = page.locator('[data-rule]').all_text_contents()
                require(len(rules) == 8, '共享说明缺失')
                require(page.locator('.color').first.evaluate(
                    "el => getComputedStyle(el.querySelector('i')).backgroundColor === "
                    "(()=>{let a=document.createElement('div');a.style.color=el.querySelector('small').textContent.split(' ')[0];return a.style.color})()"),
                    '主色色块渲染与标注不一致')
            if n == 2:
                for k, rule in enumerate(rules):
                    require(page.locator(f'[data-rule="{k}"]').text_content() == rule, '共享说明不一致')
                page.locator('.modes button').nth(1).click()
                require(page.locator('.parallel').count() == page.locator('.md h2').count() > 0, '对照缺章')
                require(page.evaluate('document.documentElement.scrollWidth <= innerWidth'), '对照页溢出')
                page.locator('.modes button').first.click()
    page.locator('nav button').nth(1).click()
    page.locator('.jump select').select_option('8')
    page.wait_for_function("() => document.querySelector('#motion').getAnimations()[0]?.playState === 'running'")
    page.locator('#pause').click()
    page.wait_for_function("() => document.querySelector('#motion').getAnimations()[0]?.playState === 'paused'")
    page.locator('#pause').click()
    page.emulate_media(reduced_motion='reduce')
    page.wait_for_function("() => !document.querySelector('#motion').getAnimations().length")
    page.emulate_media(reduced_motion='no-preference')
    page.locator('.jump select').select_option('9')
    page.locator('#rx').focus()
    page.keyboard.press('ArrowRight')
    require(page.locator('#rx').input_value() == '1', '键盘调节失败')
    if slug == 'airbnb':
        page.locator('nav button').nth(3).click()
        page.locator('#summary').click()
        page.select_option('#where', '湖畔')
        page.select_option('#who', '6')
        page.click('.orb')
        require('暂无' in page.inner_text('#status'), '未进入空状态')
        page.click('#result button')
        require('4 人' in page.inner_text('#status'), '未恢复搜索')
    print(slug, '复制、三档视口、参数、双语和动效通过')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chrome', required=True, type=Path)
    chrome = parser.parse_args().chrome.resolve()
    if not chrome.is_file() or chrome.drive.upper() == 'C:':
        parser.error('请指定非 C 盘的 Chromium 可执行文件')
    cache = ROOT / '.runtime'
    cache.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        os.environ.update(TMP=tmp, TEMP=tmp, TMPDIR=tmp)
        with sync_playwright() as engine:
            browser = engine.chromium.launch(executable_path=str(chrome),
                args=['--disable-breakpad', '--disable-crash-reporter', '--disable-background-networking'])
            context = browser.new_context(offline=True, reduced_motion='no-preference')
            context.add_init_script("""Object.defineProperty(navigator,'clipboard',{
                value:{writeText: async text=>{window.testCopy=text}}})""")
            page = context.new_page()
            page.set_default_timeout(4000)
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(LAB.as_uri())
            for index, slug in enumerate(['airbnb', 'linear.app', 'dell-1996', 'discord']):
                check(page, slug, index)
            browser.close()
            require(not errors, str(errors))


if __name__ == '__main__':
    main()
