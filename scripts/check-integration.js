#!/usr/bin/env node
/**
 * 技能追踪器集成检查脚本
 * 用途：检查所有技能是否已集成追踪器
 * 用法：node check-integration.js
 */

const fs = require('fs');
const path = require('path');

const SKILLS_DIR = path.join(__dirname, '../../');
const REPORT_FILE = path.join(__dirname, '../data/integration-check.md');

// 颜色定义
const RED = '\x1b[31m';
const GREEN = '\x1b[32m';
const YELLOW = '\x1b[33m';
const RESET = '\x1b[0m';

console.log('╔════════════════════════════════════════════════════════╗');
console.log('║     技能追踪器集成检查工具                             ║');
console.log('╚════════════════════════════════════════════════════════╝');
console.log('');

// 获取所有技能目录
const skills = fs.readdirSync(SKILLS_DIR)
  .filter(item => {
    const itemPath = path.join(SKILLS_DIR, item);
    return fs.statSync(itemPath).isDirectory() && 
           !item.startsWith('.') &&
           item !== 'skill-tracker' &&  // 排除追踪器自身
           item !== 'skill-template';   // 排除模板
  });

console.log(`📦 发现 ${skills.length} 个技能\n`);

const results = {
  integrated: [],
  notIntegrated: [],
  errors: []
};

// 检查每个技能
skills.forEach(skillName => {
  const skillPath = path.join(SKILLS_DIR, skillName);
  const indexPath = path.join(skillPath, 'index.js');
  
  if (!fs.existsSync(indexPath)) {
    results.errors.push({
      skill: skillName,
      reason: '缺少 index.js 文件'
    });
    return;
  }
  
  const content = fs.readFileSync(indexPath, 'utf8');
  
  // 检查是否包含追踪器代码
  const hasTrackerImport = content.includes('skill-tracker') || 
                          content.includes('tracker.track');
  const hasTrackerCall = content.includes('tracker.track');
  
  if (hasTrackerImport && hasTrackerCall) {
    results.integrated.push(skillName);
    console.log(`${GREEN}✓${RESET} ${skillName} - 已集成追踪器`);
  } else {
    results.notIntegrated.push({
      skill: skillName,
      hasImport: hasTrackerImport,
      hasCall: hasTrackerCall
    });
    console.log(`${RED}✗${RESET} ${skillName} - ${YELLOW}未集成追踪器${RESET}`);
  }
});

// 生成报告
console.log('');
console.log('═══════════════════════════════════════════════════════');
console.log('📊 检查结果');
console.log('═══════════════════════════════════════════════════════');
console.log(`${GREEN}已集成：${results.integrated.length}${RESET}`);
console.log(`${RED}未集成：${results.notIntegrated.length}${RESET}`);
console.log(`${YELLOW}有错误：${results.errors.length}${RESET}`);
console.log('');

// 生成详细报告
let report = `# 技能追踪器集成检查报告\n\n`;
report += `**检查时间：** ${new Date().toLocaleString('zh-CN')}\n\n`;
report += `## 汇总\n\n`;
report += `- 技能总数：${skills.length}\n`;
report += `- 已集成：${results.integrated.length}\n`;
report += `- 未集成：${results.notIntegrated.length}\n`;
report += `- 有错误：${results.errors.length}\n\n`;

if (results.integrated.length > 0) {
  report += `## ✅ 已集成的技能\n\n`;
  results.integrated.forEach(skill => {
    report += `- ${skill}\n`;
  });
  report += '\n';
}

if (results.notIntegrated.length > 0) {
  report += `## ⚠️ 未集成追踪器的技能\n\n`;
  report += `| 技能名 | 有导入 | 有调用 | 建议操作 |\n`;
  report += `|--------|--------|--------|----------|\n`;
  results.notIntegrated.forEach(item => {
    const action = item.hasImport ? '添加调用代码' : '集成追踪器';
    report += `| ${item.skill} | ${item.hasImport ? '✓' : '✗'} | ${item.hasCall ? '✓' : '✗'} | ${action} |\n`;
  });
  report += '\n';
}

if (results.errors.length > 0) {
  report += `## ❌ 有错误的技能\n\n`;
  results.errors.forEach(item => {
    report += `- **${item.skill}**: ${item.reason}\n`;
  });
  report += '\n';
}

report += `## 📝 如何集成追踪器\n\n`;
report += `1. 在 index.js 顶部添加追踪器导入代码\n`;
report += `2. 在 handle 函数开始处添加调用记录\n`;
report += `3. 在成功返回前添加成功记录\n`;
report += `4. 在 catch 块中添加失败记录\n\n`;
report += `详细步骤请参考：\`skill-template/SKILL_TEMPLATE.md\`\n\n`;
report += `---\n\n`;
report += `*报告生成时间：${new Date().toLocaleString('zh-CN')}*\n`;

// 保存报告
fs.writeFileSync(REPORT_FILE, report);
console.log(`📄 详细报告已保存：${REPORT_FILE}`);
console.log('');

// 如果有未集成的技能，给出提示
if (results.notIntegrated.length > 0) {
  console.log(`${YELLOW}⚠️  提示：${results.notIntegrated.length} 个技能未集成追踪器${RESET}`);
  console.log('');
  console.log('建议操作：');
  console.log('1. 使用模板更新这些技能');
  console.log('2. 或手动添加追踪器代码');
  console.log('3. 参考：skills/skill-template/SKILL_TEMPLATE.md');
  console.log('');
}

// 退出码
process.exit(results.notIntegrated.length > 0 ? 1 : 0);
