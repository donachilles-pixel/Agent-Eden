# 🌙 Kimi (Moonshot) API 使用指南

## 概述

本项目已适配 **Kimi (Moonshot)** API，可以替代 OpenAI API 运行斯坦福小镇模拟。

Kimi API 优势：
- 🚀 国内访问速度快
- 💰 价格相对较低
- 🔌 兼容 OpenAI 格式
- 🇨🇳 中文支持优秀

---

## ⚙️ 配置方法

### 1. 获取 Kimi API Key

1. 访问 [Moonshot 开放平台](https://platform.moonshot.cn/)
2. 注册账号并登录
3. 进入"API Key 管理"
4. 创建新的 API Key

### 2. 配置项目

编辑 `reverie/backend_server/utils.py`：

```python
# 选择使用的 API: "openai" 或 "kimi"
LLM_PROVIDER = "kimi"  # 切换到 Kimi

# Kimi API Key
openai_api_key = "sk-your-kimi-api-key-here"  # 替换为你的 Kimi API Key

# Kimi 模型选择
KIMI_MODEL = "moonshot-v1-8k"  # 可选:
                              # moonshot-v1-8k   (8K上下文，速度快)
                              # moonshot-v1-32k  (32K上下文)
                              # moonshot-v1-128k (128K上下文)
```

### 3. 安装/更新依赖

```bash
cd reverie/backend_server
uv pip install openai>=1.0.0
```

---

## 🚀 运行模拟

配置完成后，正常启动即可：

```bash
# 启动环境服务器
cd environment/frontend_server
python manage.py runserver

# 启动模拟服务器（新窗口）
cd reverie/backend_server
python reverie.py
```

启动时会显示：
```
============================================================
[LLM] Initialized Kimi API
[LLM] Model: moonshot-v1-8k
[LLM] Base URL: https://api.moonshot.cn/v1
============================================================

============================================================
[BUDGET] BUDGET MONITOR ENABLED
   LLM Provider: KIMI
   Model: moonshot-v1-8k
   Max Budget: $10.00
   ...
============================================================
```

---

## 📊 模型选择建议

| 模型 | 上下文长度 | 适用场景 | 速度 |
|------|-----------|---------|------|
| `moonshot-v1-8k` | 8K | 小规模模拟（3-5个智能体） | 快 ⭐ |
| `moonshot-v1-32k` | 32K | 中等规模（10-15个智能体） | 中等 |
| `moonshot-v1-128k` | 128K | 大规模模拟（25个智能体） | 较慢 |

**推荐**：对于3个智能体的基础场景，使用 `moonshot-v1-8k` 即可。

---

## 💰 费用说明

### Kimi 定价（参考）

| 模型 | 输入费用 | 输出费用 |
|------|---------|---------|
| moonshot-v1-8k | ¥0.006 / 1K tokens | ¥0.006 / 1K tokens |
| moonshot-v1-32k | ¥0.012 / 1K tokens | ¥0.012 / 1K tokens |
| moonshot-v1-128k | ¥0.024 / 1K tokens | ¥0.024 / 1K tokens |

### 预算估算

假设使用 `moonshot-v1-8k`：
```
每步费用 = 3智能体 × 3次调用 × $0.003 = $0.009/步

运行 1000 步 ≈ $9 (约 ¥65)
运行 100 步 ≈ $0.9 (约 ¥6.5)
```

---

## ⚠️ 注意事项

### 1. Embedding 限制

**Kimi API 不支持 Embedding 接口**。

项目已自动适配：
- 使用哈希算法生成伪向量作为 fallback
- 保持接口兼容性
- 不影响核心对话功能

### 2. 网络连接

确保网络可以访问：
```
https://api.moonshot.cn/v1
```

### 3. 预算监控

Kimi 费用已配置在预算监控中：
```python
COST_PER_LLM_CALL = 0.003  # Kimi 约 $0.003/次
```

---

## 🔧 故障排除

### 问题1：API 连接失败

```
[LLM ERROR] Connection error
```

**解决**：
1. 检查 API Key 是否正确
2. 检查网络连接
3. 确认 `LLM_PROVIDER = "kimi"`

### 问题2：模型不存在

```
[LLM ERROR] model not found
```

**解决**：
确认模型名称正确：
```python
KIMI_MODEL = "moonshot-v1-8k"  # 不是 gpt-3.5-turbo
```

### 问题3：Token 限制

```
[EMBEDDING ERROR] ...
```

**解决**：
这是正常的，embedding 使用 fallback 方案，不影响运行。

### 问题4：预算估算不准确

根据实际使用情况调整：
```python
# utils.py
COST_PER_LLM_CALL = 0.005  # 如果实际费用更高
```

---

## 🔄 切换回 OpenAI

如需切换回 OpenAI：

```python
# utils.py
LLM_PROVIDER = "openai"
openai_api_key = "sk-your-openai-key"
OPENAI_MODEL = "gpt-3.5-turbo"
```

---

## 📞 支持

- Kimi 官方文档：https://platform.moonshot.cn/docs
- 项目 GitHub：https://github.com/donachilles-pixel/Agent-Eden

---

**现在你可以使用 Kimi API 运行模拟了！** 🎉
