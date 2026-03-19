# 技能追踪器集成检查报告

**检查时间：** 2026/3/18 09:06:06

## 汇总

- 技能总数：24
- 已集成：0
- 未集成：2
- 有错误：22

## ⚠️ 未集成追踪器的技能

| 技能名 | 有导入 | 有调用 | 建议操作 |
|--------|--------|--------|----------|
| evernote-skill | ✗ | ✗ | 集成追踪器 |
| fact-checker | ✗ | ✗ | 集成追踪器 |

## ❌ 有错误的技能

- **apify-agent-skills**: 缺少 index.js 文件
- **baidu-search**: 缺少 index.js 文件
- **baidu-web-search**: 缺少 index.js 文件
- **brave-search**: 缺少 index.js 文件
- **cn-ecommerce-search**: 缺少 index.js 文件
- **cooking**: 缺少 index.js 文件
- **editor**: 缺少 index.js 文件
- **feast**: 缺少 index.js 文件
- **humanizer**: 缺少 index.js 文件
- **humanizer-zh**: 缺少 index.js 文件
- **libtv-skill**: 缺少 index.js 文件
- **mckinsey-consultant-11**: 缺少 index.js 文件
- **nano-banana-pro**: 缺少 index.js 文件
- **notes**: 缺少 index.js 文件
- **recipe**: 缺少 index.js 文件
- **self-improving-agent**: 缺少 index.js 文件
- **skill-vetter**: 缺少 index.js 文件
- **taobao**: 缺少 index.js 文件
- **tavily-search**: 缺少 index.js 文件
- **writing**: 缺少 index.js 文件
- **writing-style-iterator**: 缺少 index.js 文件
- **youtube-full**: 缺少 index.js 文件

## 📝 如何集成追踪器

1. 在 index.js 顶部添加追踪器导入代码
2. 在 handle 函数开始处添加调用记录
3. 在成功返回前添加成功记录
4. 在 catch 块中添加失败记录

详细步骤请参考：`skill-template/SKILL_TEMPLATE.md`

---

*报告生成时间：2026/3/18 09:06:06*
