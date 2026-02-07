# 🌐 CDN 加载问题修复指南

## 问题
Phaser 游戏引擎从 CDN (`cdn.jsdelivr.net`) 加载，在某些网络环境下无法访问，导致页面一直转圈。

## 解决方案
已将 Phaser 下载到本地，不再依赖 CDN。

---

## ✅ 修复内容

### 1. 下载 Phaser 到本地
```
environment/frontend_server/static_dirs/phaser.min.js (1MB)
```

### 2. 修改模板文件
已修改以下文件，使用本地 Phaser：
- `templates/demo/demo.html`
- `templates/home/home.html`
- `templates/path_tester/path_tester.html`

**修改前：**
```html
<script src='https://cdn.jsdelivr.net/npm/phaser@3.55.2/dist/phaser.js'></script>
```

**修改后：**
```html
<script src='{% static "phaser.min.js" %}'></script>
```

---

## 🚀 重新启动服务器

### 步骤 1: 停止当前服务器
按 `Ctrl+C` 停止当前运行的 Django 服务器。

### 步骤 2: 重新启动
```bash
cd generative_agents/environment/frontend_server
uv run python manage.py runserver
```

### 步骤 3: 刷新页面
在浏览器中按 `Ctrl + Shift + R` 强制刷新页面。

---

## 🧪 验证修复

### 方法 1: 查看网络请求
1. 按 `F12` 打开开发者工具
2. 切换到 **Network** 标签
3. 刷新页面
4. 查看是否有 `phaser.min.js` 请求，且状态为 200

### 方法 2: 查看控制台
打开 Console 标签，应该不再出现：
```
Failed to load resource: net::ERR_CONNECTION_TIMED_OUT (cdn.jsdelivr.net)
```

---

## 📁 文件变更

| 文件 | 变更 |
|------|------|
| `static_dirs/phaser.min.js` | 新增 - Phaser 本地文件 |
| `templates/demo/demo.html` | 修改 - 使用本地 Phaser |
| `templates/home/home.html` | 修改 - 使用本地 Phaser |
| `templates/path_tester/path_tester.html` | 修改 - 使用本地 Phaser |

---

## 💡 其他优化建议

如果页面仍然加载慢，可以考虑：

### 1. 压缩其他资源
```bash
# 压缩地图 JSON
# 使用工具压缩 the_ville_jan7.json
```

### 2. 启用 Gzip
在 `settings/local.py` 中添加：
```python
MIDDLEWARE = [
    'django.middleware.gzip.GZipMiddleware',  # 添加这行
    # ... 其他中间件
]
```

### 3. 使用浏览器缓存
```python
# settings/local.py
STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.ManifestStaticFilesStorage'
```

---

## ✅ 现在应该可以正常访问了！

刷新页面后，Phaser 将从本地加载，不再依赖 CDN。
