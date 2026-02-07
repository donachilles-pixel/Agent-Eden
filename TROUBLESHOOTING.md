# 🔧 浏览器卡住问题排查指南

## 问题现象
- 浏览器打开页面后一直转圈
- 页面无响应
- 无法看到地图或角色

---

## 🔍 排查步骤

### 步骤1: 检查浏览器控制台

1. 按 `F12` 打开开发者工具
2. 切换到 **Console** (控制台) 标签
3. 查看是否有红色错误信息

**常见错误：**
```
❌ Failed to load resource: net::ERR_BLOCKED_BY_CLIENT  // 广告拦截器
❌ Uncaught ReferenceError: Phaser is not defined        // Phaser加载失败
❌ Uncaught SyntaxError: Invalid or unexpected token     // 编码问题
❌ Failed to load resource: the server responded with... // 静态文件404
```

---

### 步骤2: 检查网络请求

1. 按 `F12` 打开开发者工具
2. 切换到 **Network** (网络) 标签
3. 刷新页面 (F5)
4. 查看是否有红色失败的请求

**常见问题：**
- `the_ville_jan7.json` 404 - 地图文件找不到
- 图片资源 404 - 静态文件路径错误
- Phaser.js 加载失败 - CDN访问问题

---

### 步骤3: 检查是否是Emoji问题

在 Console 中输入：
```javascript
// 测试emoji支持
console.log("🦁");
```

如果显示乱码或报错，说明浏览器不支持该emoji。

**解决方案：** 使用修复版本的模板文件

---

## 🛠️ 已知问题和解决方案

### 问题1: Emoji编码问题 (最常见)

**症状：** 页面白屏，控制台显示编码错误

**原因：** `main_script.html` 第288行有狮子emoji `🦁`

**解决：**
```bash
# 备份原文件
cd generative_agents/environment/frontend_server/templates/demo
cp main_script.html main_script.html.backup

# 使用修复版本
cp main_script_fixed.html main_script.html
```

---

### 问题2: Phaser CDN加载失败

**症状：** 控制台显示 `Phaser is not defined`

**原因：** 无法访问 CDN `https://cdn.jsdelivr.net`

**解决：** 下载Phaser到本地

1. 下载 Phaser:
```bash
cd generative_agents/environment/frontend_server/static_dirs
curl -L -o phaser.js https://cdn.jsdelivr.net/npm/phaser@3.55.2/dist/phaser.js
```

2. 修改 `demo.html`，将：
```html
<script src='https://cdn.jsdelivr.net/npm/phaser@3.55.2/dist/phaser.js'></script>
```
改为：
```html
<script src='{% static "phaser.js" %}'></script>
```

---

### 问题3: 静态文件404

**症状：** 大量资源加载失败 (红色请求)

**原因：** Django静态文件配置问题

**解决：**
```bash
# 收集静态文件
cd generative_agents/environment/frontend_server
uv run python manage.py collectstatic --noinput

# 重启服务器
# 停止当前服务器，然后重新运行
uv run python manage.py runserver
```

---

### 问题4: 地图JSON加载失败

**症状：** 控制台显示 `Failed to load the_ville_jan7.json`

**检查文件是否存在：**
```bash
ls generative_agents/environment/frontend_server/static_dirs/assets/the_ville/visuals/the_ville_jan7.json
```

如果不存在，需要重新下载或创建。

---

## 🧪 测试修复

### 方法1: 使用简化测试页面

创建一个简单的HTML文件测试Phaser是否正常工作：

```html
<!DOCTYPE html>
<html>
<head>
    <title>Test</title>
    <script src="https://cdn.jsdelivr.net/npm/phaser@3.55.2/dist/phaser.js"></script>
</head>
<body>
    <div id="game"></div>
    <script>
        var config = {
            type: Phaser.AUTO,
            width: 800,
            height: 600,
            scene: {
                preload: function() {},
                create: function() {
                    this.add.text(400, 300, 'Phaser Works!', { fontSize: '32px' }).setOrigin(0.5);
                }
            }
        };
        var game = new Phaser.Game(config);
    </script>
</body>
</html>
```

如果这个页面能正常显示 "Phaser Works!"，说明Phaser本身没问题。

---

### 方法2: 禁用Emoji

如果怀疑是emoji问题，可以临时修改 `main_script.html`：

找到第288行：
```javascript
"🦁", {
```

改为：
```javascript
"...", {  // 移除emoji
```

然后刷新页面。

---

### 方法3: 检查资源加载

在浏览器控制台输入：
```javascript
// 检查关键资源是否加载
fetch('/static/assets/the_ville/visuals/the_ville_jan7.json')
  .then(r => r.json())
  .then(d => console.log('Map loaded:', d))
  .catch(e => console.error('Map failed:', e));
```

---

## ✅ 验证修复

修复后，浏览器控制台应该显示：
```
[LLM] Initialized Kimi API
[LLM] Model: moonshot-v1-8k
...
Game created successfully
```

页面应该：
1. 先显示 "Loading game resources..."
2. 然后显示地图和角色
3. 点击 Play 按钮可以播放动画

---

## 🆘 如果还是不行

### 提供以下信息：
1. 浏览器类型和版本 (Chrome? Edge? Firefox?)
2. 控制台截图 (按F12后的错误信息)
3. Network标签页的截图
4. 操作系统 (Windows? Mac?)

### 尝试其他浏览器
- 如果Chrome不行，试试 Edge 或 Firefox
- 禁用浏览器扩展（特别是广告拦截器）

### 清除缓存
```
Ctrl + Shift + R  // 强制刷新
```

---

**最可能的原因：Emoji编码问题**，请先尝试替换 `main_script.html` 中的emoji。
