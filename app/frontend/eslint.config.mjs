import parser from "@typescript-eslint/parser";

// 请求集中到服务层，子页面复用共享控件和外壳。存量样张的动态样式按文件计数。
const inlineStyle = {
  selector: 'JSXAttribute[name.name="style"]',
  message: "使用样式类，避免在组件内新增内联样式。",
};
const shared = [
  {
    selector: 'CallExpression[callee.name="fetch"]',
    message: "请经 services 调用资源接口。",
  },
  {
    selector: 'MemberExpression[object.name="navigator"][property.name="clipboard"]',
    message: "请复用共享复制组件。",
  },
  {
    selector: ':matches(FunctionDeclaration, VariableDeclarator)[id.name=/^(CopyText|Save|Cover|Empty|Badge|FilterChip|escapeHtml)$/]',
    message: "请复用 components 中的共享原语。",
  },
];
const panel = {
  selector: 'JSXOpeningElement[name.name=/^(main|header|footer|aside)$/]',
  message: "子面板不能重复应用外壳的全局语义标签。",
};
export default [
  {
    files: ["src/**/*.{ts,tsx}"],
    languageOptions: { parser, parserOptions: { ecmaFeatures: { jsx: true } } },
    rules: { "no-restricted-syntax": ["error", inlineStyle] },
  },
  {
    files: ["src/app/**/*.tsx", "src/main.tsx"],
    rules: { "no-restricted-syntax": ["error", inlineStyle, ...shared] },
  },
  {
    files: ["src/features/**/*.tsx", "src/pages/**/*.tsx"],
    rules: { "no-restricted-syntax": ["error", inlineStyle, ...shared, panel] },
  },
];
