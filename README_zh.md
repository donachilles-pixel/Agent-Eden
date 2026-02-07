# 🤖 Agent Eden - 生成式智能体模拟平台

基于斯坦福小镇（Generative Agents）的交互式人类行为模拟系统。

> 原项目论文：[Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442)  
> 原项目作者：Joon Sung Park, Joseph C. O'Brien, Carrie J. Cai, et al.  
> 原项目仓库：https://github.com/joonspk-research/generative_agents

---

## 📖 项目简介

Agent Eden 是一个计算智能体模拟平台，能够模拟可信的人类行为。智能体具有以下能力：

- 🌅 **日常生活**：起床、做早餐、上班
- 🎨 **职业活动**：艺术家绘画、作家写作
- 💭 **社交互动**：形成观点、互相注意、发起对话
- 🧠 **记忆与反思**：记住过去、反思经历、规划未来

---

## 🏗️ 系统架构

### 核心组件

```
┌─────────────────────────────────────────────────────────┐
│                    Agent Eden 架构                       │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  记忆流      │  │   反思模块   │  │   规划模块   │  │
│  │ Memory Stream│  │ Reflection   │  │   Planning   │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│         │                 │                 │          │
│         └─────────────────┴─────────────────┘          │
│                           │                            │
│                    ┌──────────────┐                    │
│                    │  大语言模型   │                    │
│                    │   (LLM)      │                    │
│                    └──────────────┘                    │
└─────────────────────────────────────────────────────────┘
```

### 技术栈

- **后端**：Python 3.9 + Django
- **前端**：Phaser 3 游戏引擎
- **AI**：OpenAI GPT-3.5/4
- **数据库**：SQLite

---

## 🚀 快速开始

### 环境要求

- Python 3.9.12
- OpenAI API Key
- 现代浏览器（推荐 Chrome/Safari）

### 安装步骤

1. **克隆仓库**
```bash
git clone https://github.com/donachilles-pixel/Agent-Eden.git
cd Agent-Eden
```

2. **创建虚拟环境**
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 或 .venv\Scripts\activate  # Windows
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **配置 OpenAI API Key**

编辑 `reverie/backend_server/utils.py`：
```python
openai_api_key = "sk-your-openai-api-key"
key_owner = "Your Name"
```

5. **启动环境服务器**
```bash
cd environment/frontend_server
python manage.py runserver
```

6. **启动模拟服务器**（新开终端）
```bash
cd reverie/backend_server
python reverie.py
```

7. **访问应用**

打开浏览器访问：http://localhost:8000/

---

## 🎮 使用指南

### 预置回放（无需 API Key）

直接访问回放页面查看已保存的模拟：
```
http://localhost:8000/replay/July1_the_ville_isabella_maria_klaus-step-3-20/1/
```

### 运行新模拟

1. 在模拟服务器提示符下输入：
```
Enter the name of the forked simulation: base_the_ville_isabella_maria_klaus
Enter the name of the new simulation: my-first-simulation
```

2. 运行模拟：
```
Enter option: run 100
```

3. 保存结果：
```
Enter option: fin
```

---

## 📁 项目结构

```
Agent-Eden/
├── environment/
│   └── frontend_server/     # Django Web 服务器
│       ├── manage.py
│       ├── storage/         # 模拟存档
│       └── static_dirs/     # 静态资源
├── reverie/
│   └── backend_server/      # 模拟逻辑核心
│       ├── reverie.py       # 主程序
│       ├── utils.py         # 配置文件
│       └── persona/         # 智能体实现
├── requirements.txt         # Python 依赖
└── README.md               # 项目说明
```

---

## 💡 核心特性

### 1. 记忆系统 (Memory Stream)
- 全面记录智能体经历
- 基于时效性、重要性、相关性的智能检索
- 支持长期记忆管理

### 2. 反思机制 (Reflection)
- 从观察中生成高层次洞察
- 形成反思树结构
- 支持自我认知和他人认知

### 3. 规划能力 (Planning)
- 分层行动计划（日计划 → 小时计划 → 分钟行动）
- 动态重规划
- 目标导向行为

### 4. 涌现社交行为
- 信息传播
- 关系建立
- 群体协调

---

## ⚠️ 注意事项

### 成本提醒
- 运行新模拟需要调用 OpenAI API
- 25个智能体运行两天可能产生较高费用
- 建议先用3智能体场景测试

### 已知限制
- 智能体偶尔会产生记忆幻觉
- 可能继承LLM的正式语气
- 需要较好的网络连接

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

### 开发计划
- [ ] 支持更多 LLM 后端（本地模型、Claude等）
- [ ] 改进前端可视化
- [ ] 添加更多预设场景
- [ ] 优化成本效率

---

## 📄 许可证

本项目基于原项目的开源许可。请遵守相关许可证规定。

---

## 🙏 致谢

感谢原项目作者的开源贡献：
- Joon Sung Park
- Joseph C. O'Brien
- Carrie J. Cai
- Meredith Ringel Morris
- Percy Liang
- Michael S. Bernstein

---

## 📞 联系方式

如有问题，欢迎通过 GitHub Issue 联系。

---

**Happy Simulating! 🎮✨**
