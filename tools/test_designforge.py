"""对临时样本进行反例测试，不修改正式资源。"""
import tempfile
import unittest
from pathlib import Path



from designforge_check import ROOT, check_asset
from designforge_progress import fingerprint, initialize, resume


class AssetTests(unittest.TestCase):
    def setUp(self):
        (ROOT / '.runtime').mkdir(exist_ok=True)
        temp = tempfile.TemporaryDirectory(dir=ROOT / '.runtime')
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.spec = self.folder / 'specification/DESIGN.md'
        self.preview = self.folder / 'localized/preview.html'
        self.zh = self.preview.with_name('DESIGN.zh.md')
        self.spec.parent.mkdir()
        self.preview.parent.mkdir()
        self.yaml = """colors: {primary: '#ffffff'}
typography: {title: {fontSize: 24px}}
spacing: {md: 12px}
rounded: {md: 14px}
components: {card: {font: '{typography.title}'}}
"""
        self.spec.write_text('---\n' + self.yaml + '---\n## 测试', encoding='utf8')
        self.zh.write_text('```yaml\n---\n' + self.yaml + '---\n```', encoding='utf8')
        (self.folder / 'style.yaml').write_text(
            'styleName: 白底卡片\naliases: [亮色]\ntags: [圆角]\nsummary: 白底搭配圆角', encoding='utf8')
        self.html = """<style>:root{--primary:#fff;--rounded-md:14px;--spacing-md:12px}</style>
        <b data-token="typography.title.fontSize" data-value="24px"></b>
        <b data-token="components.card.font" data-value="{typography.title}"></b>"""
        self.preview.write_text(self.html, encoding='utf8')

    def test_equal(self):
        errors, review, _ = check_asset(self.folder)
        self.assertEqual((errors, review), ([], []))

    def test_wrong_values_and_links(self):
        self.preview.write_text(self.html.replace('14px', '16px').replace('24px', '42px') +
                                '<a href="#lost"></a><i id="a"></i><i id="a"></i>', encoding='utf8')
        errors, _, _ = check_asset(self.folder)
        self.assertEqual(len(errors), 4)
        self.assertTrue(any('16px' in e for e in errors))

    def test_bad_translation(self):
        self.zh.write_text(self.zh.read_text('utf8').replace('12px', '20px'), encoding='utf8')
        self.assertIn('spacing.md', check_asset(self.folder)[0][0])

    def test_no_frontmatter(self):
        self.spec.write_text('# 旧版正文', encoding='utf8')
        self.preview.write_text('<p>旧版</p>', encoding='utf8')
        errors, review, _ = check_asset(self.folder)
        self.assertFalse(errors)
        self.assertTrue(review)

    def test_bad_yaml(self):
        self.spec.write_text('---\na: 1\na: 2\n---\n正文', encoding='utf8')
        self.assertIn('重复键', check_asset(self.folder)[0][0])

    def test_resume_package(self):
        initialize(self.folder, 'compare', [])
        for name in ('index.html', 'DESIGN.md', 'DESIGN.zh.md', 'cover.webp'):
            (self.folder / name).write_bytes(b'v3')
        digest = fingerprint(self.folder / 'index.html')
        record = self.folder / 'metadata.yaml'
        record.write_text(f"""schemaVersion: 3
id: {self.folder.name}
status: review
workflow: {{mode: compare, currentStep: review, completedSteps: [archive], issues: [], nextAction: 复核}}
sync:
  htmlHash: {digest}
  specificationHash: {digest}
  translationHash: {digest}
  coverSourceHash: {digest}
cover: {{hash: {digest}}}
""", encoding='utf8')
        self.assertEqual(resume(self.folder), 0)
        (self.folder / 'index.html').write_bytes(b'changed')
        self.assertEqual(resume(self.folder), 3)
        (self.folder / 'workflow.yaml').unlink()
        with self.assertRaises(FileExistsError):
            initialize(self.folder, 'compare', [])

    def test_resume(self):
        initialize(self.folder, 'html-first', [self.preview])
        with self.assertRaises(FileExistsError):
            initialize(self.folder, 'compare', [])
        record = self.folder / 'workflow.yaml'
        before = record.read_bytes()
        self.assertEqual(resume(self.folder), 0)
        self.preview.write_text('已调整', encoding='utf8')
        self.assertEqual(resume(self.folder), 3)
        check_asset(self.folder)
        self.assertEqual(record.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
