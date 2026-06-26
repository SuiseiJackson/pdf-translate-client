# PDF Translate Client / PDF 翻譯客戶端 / PDF 翻译客户端

Languages: [简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

## 简体中文

一个本地运行的 PDF 翻译小程序。你可以在浏览器中打开本地页面，上传 PDF，左侧查看原 PDF，右侧一键调用 Google 翻译接口翻译 PDF 中的文字。

### 功能

- 本地上传并预览 PDF
- 按页提取 PDF 文字
- 一键在线翻译
- 支持选择目标语言
- 原文和译文按页对照显示
- 不需要把项目部署到服务器

### 重要说明

这个项目使用 Google Translate 的公共网页接口进行翻译，适合作为学习项目和个人工具原型。它不是 Google Cloud Translation 官方付费 API，稳定性可能会受网络和 Google 服务策略影响。

当前版本主要支持“文字型 PDF”。如果 PDF 是扫描图片，通常需要先加入 OCR 功能才能识别文字。

### 安装

先安装 Python 3.10 或更新版本，然后在项目文件夹中运行：

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 启动

```bash
python app.py
```

启动后打开：

```text
http://127.0.0.1:5000
```

### 使用方法

1. 打开本地页面。
2. 选择一个 PDF 文件。
3. 点击“上传并预览”。
4. 选择目标语言。
5. 点击“一键翻译”。
6. 在右侧查看每页译文。

## 繁體中文

一個本地運行的 PDF 翻譯小程式。你可以在瀏覽器中開啟本地頁面，上傳 PDF，左側查看原 PDF，右側一鍵調用 Google 翻譯接口翻譯 PDF 中的文字。

### 功能

- 本地上傳並預覽 PDF
- 按頁提取 PDF 文字
- 一鍵在線翻譯
- 支援選擇目標語言
- 原文和譯文按頁對照顯示
- 不需要把項目部署到伺服器

### 重要說明

這個項目使用 Google Translate 的公共網頁接口進行翻譯，適合作為學習項目和個人工具原型。它不是 Google Cloud Translation 官方付費 API，穩定性可能會受網絡和 Google 服務策略影響。

目前版本主要支援「文字型 PDF」。如果 PDF 是掃描圖片，通常需要先加入 OCR 功能才能識別文字。

### 安裝

先安裝 Python 3.10 或更新版本，然後在項目資料夾中運行：

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 啟動

```bash
python app.py
```

啟動後開啟：

```text
http://127.0.0.1:5000
```

### 使用方法

1. 開啟本地頁面。
2. 選擇一個 PDF 檔案。
3. 點擊「上傳並預覽」。
4. 選擇目標語言。
5. 點擊「一鍵翻譯」。
6. 在右側查看每頁譯文。

## English

A local PDF translation app. You can open a local web page in your browser, upload a PDF, preview the original PDF on the left, and translate extracted text on the right using a Google Translate web endpoint.

### Features

- Upload and preview PDF files locally
- Extract text page by page
- Translate with one click
- Choose the target language
- Display source text and translated text by page
- No server deployment required

### Important Notes

This project uses a public Google Translate web endpoint. It is suitable for learning projects and personal tool prototypes. It is not the official paid Google Cloud Translation API, so stability may depend on network access and Google service behavior.

The current version mainly supports text-based PDFs. If a PDF is scanned as images, OCR support is usually needed before text can be translated.

### Installation

Install Python 3.10 or later, then run these commands in the project folder:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### Start

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

### How to Use

1. Open the local page.
2. Choose a PDF file.
3. Click "Upload and Preview".
4. Choose the target language.
5. Click "Translate".
6. View translated text by page on the right.
