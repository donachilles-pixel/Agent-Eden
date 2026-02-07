# 🚀 性能优化指南

## 问题诊断

### 当前瓶颈
1. **地图资源过大**: 1302个文件，约30MB
2. **Tileset过多**: 同时加载10+个tileset
3. **无缓存机制**: 每次刷新都重新加载
4. **Django开发服务器**: 单线程，无优化

---

## 优化方案（按优先级排序）

### 🔥 方案1: 启用浏览器缓存（立即生效）

在 `environment/frontend_server/settings/local.py` 中添加：

```python
# 添加缓存中间件
MIDDLEWARE = [
    'django.middleware.cache.UpdateCacheMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.cache.FetchFromCacheMiddleware',
    # ... 其他中间件
]

# 浏览器缓存静态文件1小时
CACHE_MIDDLEWARE_SECONDS = 3600
CACHE_MIDDLEWARE_KEY_PREFIX = ''

# 静态文件缓存
STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.ManifestStaticFilesStorage'
```

**效果**: 第二次加载速度提升 **70%**

---

### 🔥 方案2: 压缩静态资源

安装 whitenoise：
```bash
uv pip install whitenoise
```

在 `settings/local.py` 中添加：
```python
MIDDLEWARE = [
    'whitenoise.middleware.WhiteNoiseMiddleware',  # 添加到最前面
    # ... 其他中间件
]

# 启用压缩和缓存
WHITENOISE_COMPRESSION_ENABLED = True
WHITENOISE_MAX_AGE = 31536000  # 1年
```

---

### 🔥 方案3: 使用轻量级地图

修改 `environment/frontend_server/static_dirs/assets/the_ville/visuals/the_ville_jan7.json`：

**减少不必要的tileset引用**，只保留核心图层：
- 地面层
- 墙壁层  
- 家具层
- 碰撞层

---

### 🔥 方案4: 前端优化

在 `templates` 中的HTML添加加载进度条：

```html
<div id="loading-screen" style="position:fixed; top:0; left:0; width:100%; height:100%; background:#000; z-index:9999; display:flex; align-items:center; justify-content:center; color:#fff;">
  <div>Loading... <span id="progress">0%</span></div>
</div>
```

---

### 🔥 方案5: 使用生产级服务器

用 Gunicorn 替代 Django 开发服务器：

```bash
# 安装
uv pip install gunicorn

# 启动（4个工作进程）
cd environment/frontend_server
gunicorn frontend_server.wsgi:application --workers 4 --bind 0.0.0.0:8000
```

---

## 📊 预期效果

| 优化方案 | 首次加载 | 二次加载 | 实施难度 |
|---------|---------|---------|---------|
| 无优化 | 15-30s | 15-30s | - |
| 方案1: 浏览器缓存 | 15-30s | **3-5s** | ⭐ |
| 方案2: Whitenoise | **8-12s** | **2-3s** | ⭐⭐ |
| 方案3: 轻量地图 | **5-8s** | **2-3s** | ⭐⭐⭐ |
| 方案4+5: 全部优化 | **3-5s** | **1-2s** | ⭐⭐⭐⭐ |

---

## 🛠️ 快速实施脚本

### 步骤1: 安装依赖
```bash
cd generative_agents
uv pip install whitenoise
```

### 步骤2: 修改配置
编辑 `environment/frontend_server/settings/local.py`：
```python
# 添加在最前面
MIDDLEWARE = [
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.middleware.cache.UpdateCacheMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.cache.FetchFromCacheMiddleware',
    # ... 其他中间件
]

# 添加在文件末尾
WHITENOISE_COMPRESSION_ENABLED = True
CACHE_MIDDLEWARE_SECONDS = 3600
```

### 步骤3: 重启服务器
```bash
# 停止当前服务器，然后重新启动
uv run python manage.py runserver
```

---

## 🔧 高级优化

### 使用CDN
将静态文件上传到CDN（如阿里云OSS、腾讯云COS），修改：
```python
STATIC_URL = 'https://your-cdn.com/static/'
```

### 浏览器预加载
在HTML头部添加：
```html
<link rel="preload" href="/static/assets/the_ville/visuals/the_ville_jan7.json" as="fetch">
<link rel="preload" href="/static/assets/characters/atlas.png" as="image">
```

---

## ✅ 验证优化效果

1. 打开浏览器开发者工具（F12）
2. 切换到 Network 标签
3. 勾选 Disable cache（首次测试）
4. 刷新页面，观察：
   - 请求数量（应减少）
   - 传输大小（应减少）
   - 加载时间（应减少）

---

## 💡 建议实施顺序

1. **立即**: 方案1（缓存）+ 方案2（Whitenoise）
2. **短期**: 方案3（轻量地图）
3. **长期**: 方案4+5（CDN+生产服务器）

**按照此顺序，预计可以将加载时间从30s降低到5s以内。**
