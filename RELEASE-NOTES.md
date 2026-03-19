# Skill Tracker v1.2.0 发布说明

**发布日期：** 2026-03-18  
**作者：** aiyst (@aiyst1982)  
**邮箱：** aiyst@qq.com

---

## 📦 版本信息

**版本号：** 1.2.0  
**类型：** 生产环境版  
**状态：** ✅ 稳定

---

## ✨ 核心特性

- ⚡ **非阻塞异步** - 调用延迟 <0.5ms
- 🔒 **异常隔离** - 追踪失败不影响主流程
- 🔄 **重试机制** - 3 次重试，抗瞬时故障
- 📈 **耗时统计** - 记录执行时间，分析性能
- 🔐 **并发安全** - 文件锁 + 原子写入
- ⚙️ **灵活配置** - 5 个可配置项
- 📊 **统计报告** - 调用次数、成功率、排行
- 🌐 **双语言** - Python + Node.js 支持

---

## 📁 文件结构

```
skill-tracker-v1.2.0/
├── skill_tracker.py      # Python 版追踪器（12KB）
├── index.js              # Node.js 版追踪器（11KB）
├── README.md             # 完整文档
├── CHANGELOG.md          # 更新日志
├── LICENSE               # MIT 许可证
├── setup.py              # Python 打包配置
├── package.json          # Node.js 打包配置
├── config.yaml           # 配置示例
└── data/                 # 数据目录（运行时创建）
    ├── skill-stats.json  # 统计数据
    └── usage-log.jsonl   # 原始日志
```

---

## 🚀 快速开始

### Python

```python
from skill_tracker import track

# 记录调用
track('my-skill', 'call', {'user': '韩先生'})

# 记录成功
track('my-skill', 'success', {'duration': 100})

# 记录失败
track('my-skill', 'fail', {'error': 'xxx'})
```

### Node.js

```javascript
const tracker = require('./index.js');

// 记录调用
tracker.track('my-skill', 'call', { user: '韩先生' });

// 记录成功
tracker.track('my-skill', 'success', { duration: 100 });

// 记录失败
tracker.track('my-skill', 'fail', { error: 'xxx' });
```

---

## 📊 使用示例

### 查看统计报告

**命令行：**
```bash
python3 skill_tracker.py report
```

**代码：**
```python
from skill_tracker import get_report
report = get_report()
print(report)
```

**返回：**
```json
{
  "totalCalls": 156,
  "totalSkills": 11,
  "rankings": [
    {
      "name": "nano-banana-pro",
      "calls": 45,
      "success": 44,
      "fail": 1,
      "successRate": 97.8,
      "avgDurationMs": 1250
    }
  ]
}
```

---

## ⚙️ 配置

### Python

```python
from skill_tracker import configure

configure(
    data_dir='/var/log/skill-tracker',
    max_retries=5,
    retry_delay=0.2,
    log_level='DEBUG',
    enable_logging=True
)
```

### Node.js

```javascript
const tracker = require('./index.js');

tracker.configure({
  dataDir: '/var/log/skill-tracker',
  maxRetries: 5,
  retryDelay: 200,
  logLevel: 'debug',
  enableLogging: true
});
```

---

## 📋 已知问题

### 1. 测试并发问题

**问题：** 测试中后台线程可能还没写完  
**影响：** 仅影响测试，不影响生产使用  
**解决：** 增加等待时间或优化测试

### 2. 无 HTTP API

**说明：** 当前版本只有本地 API，不支持远程访问  
**计划：** 未来版本可能添加（根据需求）

---

## 🔧 技术细节

### 并发安全

- 使用线程锁防止并发写入
- 原子写入避免数据损坏
- 临时文件 + rename 保证一致性

### 重试机制

- 最多重试 3 次
- 重试延迟：100ms × 次数
- 所有重试失败后记录错误日志

### 异步非阻塞

- Python：使用 daemon 线程
- Node.js：使用 Promise + async
- 调用立即返回，不阻塞主流程

---

## 📄 许可证

MIT License

详见 [LICENSE](LICENSE) 文件

---

## 📞 联系

- **作者：** aiyst
- **GitHub：** @aiyst1982
- **邮箱：** aiyst@qq.com

---

## 🙏 致谢

感谢所有贡献者和用户！

---

**📊 让数据驱动您的技能优化决策！**
