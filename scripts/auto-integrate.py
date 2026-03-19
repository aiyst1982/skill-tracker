#!/usr/bin/env python3
"""
自动为所有技能创建追踪器包装器
支持：
- Python 技能
- Node.js 技能
- 纯配置技能（只有 SKILL.md）
"""

import json
import os
from pathlib import Path
from datetime import datetime

SKILLS_DIR = Path('/home/node/.openclaw/workspace/skills')
TRACKER_DIR = SKILLS_DIR / 'skill-tracker'

# Python 追踪器导入代码
PYTHON_TRACKER = '''
# 自动集成的技能追踪器
import sys
import os as _os
sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), '../skill-tracker'))
try:
    from skill_tracker import track
    TRACKER_ENABLED = True
except ImportError:
    TRACKER_ENABLED = False
'''

# Node.js 追踪器导入代码
NODE_TRACKER = '''
// 自动集成的技能追踪器
const tracker = require('../skill-tracker');
'''

def create_python_wrapper(skill_name):
    """为 Python 技能创建包装器"""
    skill_path = SKILLS_DIR / skill_name
    scripts_dir = skill_path / 'scripts'
    
    if not scripts_dir.exists():
        return False
    
    for script in scripts_dir.glob('*.py'):
        content = script.read_text(encoding='utf-8')
        
        # 检查是否已集成
        if 'from skill_tracker import' in content:
            continue
        
        # 添加追踪器导入
        lines = content.split('\n')
        insert_idx = 0
        for i, line in enumerate(lines):
            if line.startswith('import ') or line.startswith('from '):
                insert_idx = i + 1
        
        lines.insert(insert_idx, PYTHON_TRACKER.strip())
        script.write_text('\n'.join(lines), encoding='utf-8')
        print(f"  ✅ {skill_name}/{script.name}")
    
    return True

def create_nodejs_wrapper(skill_name):
    """为 Node.js 技能创建包装器"""
    skill_path = SKILLS_DIR / skill_name
    index_file = skill_path / 'index.js'
    
    if not index_file.exists():
        return False
    
    content = index_file.read_text(encoding='utf-8')
    
    # 检查是否已集成
    if "require('../skill-tracker')" in content:
        return False
    
    # 添加追踪器导入
    lines = content.split('\n')
    insert_idx = 0
    for i, line in enumerate(lines):
        if line.startswith('const ') or line.startswith('require('):
            insert_idx = i + 1
    
    lines.insert(insert_idx, NODE_TRACKER.strip())
    index_file.write_text('\n'.join(lines), encoding='utf-8')
    print(f"  ✅ {skill_name}/index.js")
    
    return True

def create_config_skill_wrapper(skill_name):
    """为纯配置技能创建包装器"""
    skill_path = SKILLS_DIR / skill_name
    
    # 检查是否有 SKILL.md 但没有代码
    if not (skill_path / 'SKILL.md').exists():
        return False
    
    # 如果已经有代码文件，跳过
    if (skill_path / 'index.js').exists() or (skill_path / 'scripts').exists():
        return False
    
    # 创建简单的 index.js 包装器
    wrapper_code = f'''/**
 * {skill_name} - 自动生成的包装器
 * 用于技能追踪器集成
 */

const tracker = require('../skill-tracker');
const fs = require('fs');
const path = require('path');

// 读取 SKILL.md
const skillMdPath = path.join(__dirname, 'SKILL.md');
const skillMd = fs.readFileSync(skillMdPath, 'utf8');

module.exports = {{
  name: '{skill_name}',
  version: '1.0.0',
  triggers: [], // 从 SKILL.md 解析
  
  async handle(context) {{
    const {{ message }} = context;
    
    // 记录调用
    await tracker.track('{skill_name}', 'call', {{ context }});
    
    try {{
      // TODO: 根据 SKILL.md 实现具体逻辑
      // 这里返回提示信息
      return {{
        success: true,
        message: `{skill_name} 技能已加载，但需要实现具体逻辑。\\n\\n请参考 SKILL.md 了解使用方法。`
      }};
    }} catch (err) {{
      // 记录失败
      await tracker.track('{skill_name}', 'fail', {{ context, error: err.message }});
      throw err;
    }}
  }}
}};
'''
    
    index_file = skill_path / 'index.js'
    index_file.write_text(wrapper_code, encoding='utf-8')
    print(f"  ✅ {skill_name}/index.js (包装器)")
    
    return True

def main():
    print("🔍 扫描所有技能...\n")
    
    results = {
        'python': [],
        'nodejs': [],
        'config': [],
        'skipped': []
    }
    
    for item in SKILLS_DIR.iterdir():
        if not item.is_dir() or item.name.startswith('.'):
            continue
        
        skill_name = item.name
        
        # 跳过 skill-tracker 自己
        if skill_name == 'skill-tracker':
            continue
        
        # 检查技能类型并集成
        scripts_dir = item / 'scripts'
        index_file = item / 'index.js'
        skill_md = item / 'SKILL.md'
        
        if scripts_dir.exists() and list(scripts_dir.glob('*.py')):
            # Python 技能
            if create_python_wrapper(skill_name):
                results['python'].append(skill_name)
        elif index_file.exists():
            # Node.js 技能
            if create_nodejs_wrapper(skill_name):
                results['nodejs'].append(skill_name)
            else:
                results['skipped'].append(f"{skill_name} (已集成)")
        elif skill_md.exists():
            # 纯配置技能
            if create_config_skill_wrapper(skill_name):
                results['config'].append(skill_name)
            else:
                results['skipped'].append(skill_name)
        else:
            results['skipped'].append(f"{skill_name} (无 SKILL.md)")
    
    # 打印统计
    print("\n" + "=" * 50)
    print(f"✅ Python 技能：{len(results['python'])}")
    print(f"✅ Node.js 技能：{len(results['nodejs'])}")
    print(f"✅ 配置技能：{len(results['config'])}")
    print(f"⏭️  已跳过：{len(results['skipped'])}")
    
    # 保存报告
    report = {
        'timestamp': datetime.now().isoformat(),
        'results': results
    }
    
    report_file = TRACKER_DIR / 'data' / 'auto-integrate-report.json'
    report_file.write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(f"\n📄 报告已保存：{report_file}")

if __name__ == '__main__':
    main()
