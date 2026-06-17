# PDF Translate Client

一个本地运行的 PDF 翻译小程序。你可以在浏览器中打开本地页面，上传 PDF，左侧查看原 PDF，右侧一键调用 Google 翻译接口翻译 PDF 中的文字。

## 功能

- 本地上传并预览 PDF
- 按页提取 PDF 文字
- 一键在线翻译
- 支持选择目标语言
- 原文和译文按页对照显示
- 不需要把项目部署到服务器

## 重要说明

这个项目使用 Google Translate 的公共网页接口进行翻译，适合作为学习项目和个人工具原型。它不是 Google Cloud Translation 官方付费 API，稳定性可能会受网络和 Google 服务策略影响。

当前版本主要支持“文字型 PDF”。如果 PDF 是扫描图片，通常需要先加入 OCR 功能才能识别文字。

## 安装

先安装 Python 3.10 或更新版本，然后在项目文件夹中运行：

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 启动

```bash
python app.py
```

启动后打开：

```text
http://127.0.0.1:5000
```

## 使用方法

1. 打开本地页面。
2. 选择一个 PDF 文件。
3. 点击“上传并预览”。
4. 选择目标语言。
5. 点击“一键翻译”。
6. 在右侧查看每页译文。

## 项目结构

```text
pdf-translate-client/
  app.py
  requirements.txt
  templates/
    index.html
  static/
    style.css
    app.js
```

## 后续可升级方向

- 给扫描版 PDF 增加 OCR
- 导出翻译后的 Word 或 PDF
- 支持双语对照 PDF
- 增加翻译缓存和历史记录
- 接入 Google Cloud Translation 官方 API
