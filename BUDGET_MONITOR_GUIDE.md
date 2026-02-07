# 💰 Token预算监控使用指南

## 概述

为了防止模拟运行时意外消耗过多API费用，我们为项目添加了**Token预算监控**功能。该功能会：

- 实时估算API调用费用
- 在达到预算上限时自动停止
- 提供详细的费用报告
- 支持动态调整预算限制

---

## ⚙️ 配置说明

在 `reverie/backend_server/utils.py` 中可以配置监控参数：

```python
# Enable budget monitoring
ENABLE_BUDGET_MONITOR = True

# Maximum budget per run in USD ($)
MAX_BUDGET_PER_RUN = 10.0

# Warning threshold (will warn when reaching this percentage)
BUDGET_WARNING_THRESHOLD = 0.8  # 80%

# Estimated cost per API call (GPT-3.5-turbo average)
COST_PER_LLM_CALL = 0.002  # $0.002 per call

# Estimated LLM calls per step per persona
AVG_LLM_CALLS_PER_STEP_PER_PERSONA = 3

# Auto-save when stopping due to budget limit
AUTO_SAVE_ON_BUDGET_LIMIT = True
```

---

## 🚀 使用方法

### 1. 启动模拟服务器

```bash
cd reverie/backend_server
python reverie.py
```

启动时会显示预算监控信息：
```
============================================================
💰 BUDGET MONITOR ENABLED
   Max Budget: $10.00
   Warning at: $8.00
   Personas: 3
   Est. cost per step: $0.0180
   Max recommended steps: 555
============================================================
```

### 2. 运行模拟

```
Enter option: run 100
```

运行前会显示预算预览：
```
============================================================
📊 BUDGET PREVIEW
============================================================
Steps to run:       100
Estimated cost:     $1.8000
Current cost:       $0.0000
Budget limit:       $10.00
Remaining budget:   $10.0000
============================================================
```

### 3. 查看预算报告

```
Enter option: print budget
```

输出示例：
```
============================================================
💰 BUDGET REPORT
============================================================
Budget Limit:       $10.00
Estimated Cost:     $3.6000 (36.0%)
Remaining Budget:   $6.4000
============================================================
Simulation Stats:
  Steps Completed:  200
  LLM Calls (est):  ~1800
  Runtime:          125.4 seconds
  Cost per step:    $0.0180
============================================================
Estimated Remaining Steps: ~355
============================================================
```

### 4. 调整预算限制

如果在运行中发现预算不够，可以动态调整：
```
Enter option: set budget 20
```

这会将预算限制修改为 $20.00。

---

## ⚠️ 预算警告

当费用达到预算的 **80%** 时，会显示警告：

```
============================================================
⚠️  BUDGET WARNING: 80% of budget used!
   Estimated Cost: $8.0123 / $10.00
   Steps: 445
   Remaining budget allows ~111 more steps
============================================================
```

---

## 🛑 自动停止

当费用达到预算上限时，模拟会自动停止：

```
============================================================
🛑 BUDGET LIMIT REACHED!
   Estimated Cost: $10.0234
   Budget Limit: $10.00
   Steps Completed: 556
   LLM Calls: ~5004
============================================================

💾 Auto-saving simulation...
✅ Simulation saved successfully!

⚠️  Simulation stopped to prevent excessive costs.
   You can resume by starting a new run with remaining budget.
```

---

## 💡 最佳实践

### 1. 小步数测试
```
Enter option: run 10    # 先测试10步，观察费用
Enter option: print budget
Enter option: run 50    # 确认正常后再增加
```

### 2. 定期保存
```
Enter option: run 100
Enter option: save      # 手动保存
Enter option: run 100
```

### 3. 调整预算策略
- 开发测试：设置较低预算（$5）
- 正式运行：根据需要设置（$20-50）
- 大规模模拟：设置更高预算，但分多次运行

### 4. 监控成本
- 每100步会自动输出成本信息
- 使用 `print budget` 随时查看详细报告

---

## 📝 费用计算公式

```
每步费用 = 智能体数量 × 每步每智能体LLM调用次数 × 每次调用费用

总费用 = 总步数 × 每步费用

示例（3个智能体）：
- 每步费用 = 3 × 3 × $0.002 = $0.018
- 运行100步 = 100 × $0.018 = $1.80
- 运行1000步 = 1000 × $0.018 = $18.00
```

---

## 🔧 故障排除

### 预算监控未启用
检查 `utils.py` 中：
```python
ENABLE_BUDGET_MONITOR = True
```

### 费用估算不准确
根据实际情况调整参数：
```python
COST_PER_LLM_CALL = 0.005  # 如果使用GPT-4，费用更高
AVG_LLM_CALLS_PER_STEP_PER_PERSONA = 5  # 如果智能体交互频繁
```

### 自动保存失败
确保 `AUTO_SAVE_ON_BUDGET_LIMIT = True`
并检查磁盘空间是否充足。

---

## ⚡ 快速命令参考

| 命令 | 功能 |
|------|------|
| `run <n>` | 运行n步 |
| `save` | 手动保存 |
| `fin` | 保存并退出 |
| `print budget` | 查看预算报告 |
| `set budget <n>` | 设置预算为$n |
| `print current time` | 查看模拟时间 |
| `exit` | 退出不保存 |

---

**记住：预算监控是估算值，实际费用可能略有差异。建议始终保留一定的预算余量。**
