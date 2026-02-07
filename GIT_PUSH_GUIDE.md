# 🚀 Git 推送指南 - Agent Eden

本指南帮助你将本地代码推送到 GitHub 仓库：
https://github.com/donachilles-pixel/Agent-Eden.git

---

## 📋 前置要求

确保已安装：
- [Git](https://git-scm.com/downloads)
- Python 3.9.12（可选，仅运行时需要）

---

## 🔄 推送步骤

### 方法1：直接推送到你的仓库（推荐）

在 `generative_agents` 目录下执行：

```bash
# 1. 初始化 Git 仓库
git init

# 2. 添加所有文件
git add .

# 3. 提交更改
git commit -m "Initial commit: Agent Eden - Generative Agents Platform"

# 4. 添加远程仓库
git remote add origin https://github.com/donachilles-pixel/Agent-Eden.git

# 5. 推送到主分支
git push -u origin main
# 或如果是 master 分支：
# git push -u origin master
```

---

### 方法2：作为 Fork（保留原项目历史）

如果你想保留原项目的 Git 历史：

```bash
# 1. 在 GitHub 上 Fork 原仓库
# 访问 https://github.com/joonspk-research/generative_agents
# 点击右上角的 "Fork" 按钮

# 2. 克隆你的 Fork
git clone https://github.com/donachilles-pixel/generative_agents.git
mv generative_agents Agent-Eden
cd Agent-Eden

# 3. 添加上游仓库
git remote add upstream https://github.com/joonspk-research/generative_agents.git

# 4. 创建新分支进行修改
git checkout -b my-modifications

# 5. 进行修改后提交
git add .
git commit -m "My modifications"

# 6. 推送到你的仓库
git push origin my-modifications
```

---

## 🔧 常见问题

### 问题1：权限 denied
```
fatal: unable to access 'https://github.com/...': The requested URL returned error: 403
```

**解决**：使用 SSH 或生成 Personal Access Token
```bash
# 方法A：使用 SSH
git remote set-url origin git@github.com:donachilles-pixel/Agent-Eden.git

# 方法B：使用 Token
git remote set-url origin https://TOKEN@github.com/donachilles-pixel/Agent-Eden.git
```

### 问题2：分支名称不匹配
```
error: src refspec main does not match any
```

**解决**：检查并切换分支
```bash
# 查看当前分支
git branch

# 创建并切换到 main 分支
git checkout -b main

# 然后重新推送
git push -u origin main
```

### 问题3：文件太大推送失败
```
remote: error: File xxx is too large
```

**解决**：已配置 .gitignore 排除大文件，检查是否有遗漏
```bash
# 查看要推送的文件大小
git ls-files | xargs -I {} ls -lh {}

# 如果已有大文件被跟踪，取消跟踪
git rm --cached <大文件>
```

---

## 📁 已配置的文件

以下文件已为你准备好：

| 文件 | 说明 |
|------|------|
| `.gitignore` | 排除临时文件、缓存、虚拟环境等 |
| `README_zh.md` | 中文项目说明 |
| `README.md` | 原英文说明（保留） |
| `运行指南.md` | 本地运行详细指南 |

---

## 🌿 分支策略建议

```
main          主分支（稳定版本）
  │
  ├── develop 开发分支
  │     │
  │     ├── feature/memory-improvement   功能分支
  │     ├── feature/new-frontend
  │     └── bugfix/xxx
  │
  └── experiment/xxx  实验性功能
```

---

## 📝 提交信息规范

建议的提交信息格式：

```
type(scope): subject

body

footer
```

**Type 类型**：
- `feat`: 新功能
- `fix`: 修复
- `docs`: 文档
- `style`: 格式
- `refactor`: 重构
- `test`: 测试
- `chore`: 构建/工具

**示例**：
```
feat(memory): 添加新的记忆检索算法

- 实现基于向量的相似度搜索
- 优化检索速度提升 50%

Closes #123
```

---

## 🔗 相关链接

- 你的仓库：https://github.com/donachilles-pixel/Agent-Eden
- 原项目：https://github.com/joonspk-research/generative_agents
- 论文：https://arxiv.org/abs/2304.03442

---

## ✅ 推送后检查清单

- [ ] 代码成功推送到 GitHub
- [ ] README 正确显示
- [ ] .gitignore 生效（无临时文件）
- [ ] 分支设置正确
- [ ] 可以克隆到其他地方运行

---

**完成！现在你可以在 GitHub 上管理你的 Agent Eden 项目了！🎉**
