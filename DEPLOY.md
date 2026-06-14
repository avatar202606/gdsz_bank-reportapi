# 银行报告生成服务 - 部署指南

## 功能说明

Python Flask 服务，接收银行报告模版（.docx）+ 4张照片 + 日期，自动：
1. 将照片插入模版第5个表格的2×2网格
2. 修改文档中所有日期为指定日期
3. 返回生成的 .docx 文件

---

## 本地测试

```bash
# 安装依赖
pip install -r requirements.txt

# 启动服务
python app.py

# 测试接口
# 浏览器访问 http://127.0.0.1:5000/
# 或 curl http://127.0.0.1:5000/health
```

---

## 部署到 Render.com（免费）

### 步骤1：上传代码到 GitHub

1. 访问 https://github.com/new 创建新仓库（如 `bank-report-api`）
2. 上传以下文件：
   - `app.py`
   - `process.py`
   - `requirements.txt`
   - `Procfile`

### 步骤2：在 Render.com 创建 Web Service

1. 访问 https://render.com 注册/登录
2. 点 "New +" → "Web Service"
3. 连接 GitHub 仓库
4. 配置：
   - **Name**: bank-report-api
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free
5. 点 "Create Web Service"

### 步骤3：获取服务地址

部署完成后，Render 会给你一个地址，如：
```
https://bank-report-api.onrender.com
```

---

## 小程序调用方式

在小程序云函数中，用 `wx.request` 调用：

```javascript
// cloudfunctions/generateReport/index.js
const cloud = require('wx-server-sdk')
const request = require('request')

exports.main = async (event) => {
  const { templateId, photos, reportDate } = event
  
  // 1. 下载模版和照片到临时目录
  // 2. 构造 FormData
  // 3. 调用 Python 服务
  
  const url = 'https://你的服务地址.onrender.com/generate'
  
  // 用 multipart/form-data 上传文件
  // ...
}
```

---

## API 接口说明

### GET /
服务状态检查

### GET /health
健康检查（Render 需要）

### POST /generate
生成报告

**请求参数（multipart/form-data）：**
- `template`: 模版 .docx 文件
- `photo_0`: 第1张照片
- `photo_1`: 第2张照片
- `photo_2`: 第3张照片
- `photo_3`: 第4张照片
- `reportDate`: 报告日期（格式：YYYY-MM-DD）

**响应：**
- 成功：返回 .docx 文件（附件下载）
- 失败：JSON `{"success": false, "error": "错误信息"}`

---

## 注意事项

1. **免费版限制**：Render.com 免费版有每月 750 小时限制，不访问时会休眠
2. **冷启动**：免费版休眠后首次访问需要 30-60 秒唤醒
3. **文件大小**：建议模版文件 < 10MB，照片 < 5MB/张
4. **超时时间**：处理时间超过 30 秒可能超时，建议优化图片尺寸

---

## 故障排查

### 服务无法启动
- 检查 `requirements.txt` 是否完整
- 查看 Render 日志（Dashboard → Logs）

### 照片插入失败
- 确认模版第5个表格是 2×2 结构
- 检查照片格式（支持 jpg/png）

### 日期未修改
- 确认模版中的日期格式是 `YYYY年M月D日`
- 检查日期正则表达式是否匹配

---

## 联系方式

有问题请联系开发者。
