from __future__ import annotations

import re
import time
import uuid
from pathlib import Path
from typing import Iterable

import fitz
import requests
from flask import Flask, jsonify, render_template, request, send_file
from werkzeug.utils import secure_filename


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

GOOGLE_TRANSLATE_URL = "https://translate.googleapis.com/translate_a/single"
MAX_CONTENT_LENGTH = 50 * 1024 * 1024
CHUNK_SIZE = 1600

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH


def normalize_text(text: str) -> str:
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def chunk_text(text: str, size: int = CHUNK_SIZE) -> Iterable[str]:
    text = normalize_text(text)
    if not text:
        return []

    chunks: list[str] = []
    current = ""
    sentences = re.split(r"(?<=[。！？.!?])\s+|\n\n", text)

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue

        if len(current) + len(sentence) + 1 <= size:
            current = f"{current} {sentence}".strip()
        else:
            if current:
                chunks.append(current)
            while len(sentence) > size:
                chunks.append(sentence[:size])
                sentence = sentence[size:]
            current = sentence

    if current:
        chunks.append(current)

    return chunks


def extract_pages(pdf_path: Path) -> list[dict]:
    pages: list[dict] = []

    with fitz.open(pdf_path) as document:
        for index, page in enumerate(document, start=1):
            text = normalize_text(page.get_text("text"))
            pages.append({
                "page": index,
                "text": text,
                "char_count": len(text)
            })

    return pages


def translate_chunk(text: str, target_language: str) -> str:
    params = {
        "client": "gtx",
        "sl": "auto",
        "tl": target_language,
        "dt": "t",
        "q": text
    }
    response = requests.get(GOOGLE_TRANSLATE_URL, params=params, timeout=20)
    response.raise_for_status()
    data = response.json()
    return "".join(part[0] for part in data[0] if part and part[0])


def translate_text(text: str, target_language: str) -> str:
    translated_parts = []

    for chunk in chunk_text(text):
        translated_parts.append(translate_chunk(chunk, target_language))
        time.sleep(0.15)

    return "\n\n".join(translated_parts)


def get_pdf_path(file_id: str) -> Path:
    path = UPLOAD_DIR / f"{file_id}.pdf"
    if not path.exists():
        raise FileNotFoundError("PDF file was not found.")
    return path


@app.route("/")
def index():
    return render_template("index.html")


@app.post("/api/upload")
def upload_pdf():
    uploaded_file = request.files.get("pdf")

    if not uploaded_file or not uploaded_file.filename:
        return jsonify({"error": "请选择一个 PDF 文件。"}), 400

    filename = secure_filename(uploaded_file.filename)
    if not filename.lower().endswith(".pdf"):
        return jsonify({"error": "只支持 PDF 文件。"}), 400

    file_id = uuid.uuid4().hex
    pdf_path = UPLOAD_DIR / f"{file_id}.pdf"
    uploaded_file.save(pdf_path)

    try:
        pages = extract_pages(pdf_path)
    except Exception:
        pdf_path.unlink(missing_ok=True)
        return jsonify({"error": "无法读取这个 PDF 文件。"}), 400

    return jsonify({
        "file_id": file_id,
        "filename": filename,
        "page_count": len(pages),
        "text_pages": pages,
        "pdf_url": f"/pdf/{file_id}"
    })


@app.get("/pdf/<file_id>")
def preview_pdf(file_id: str):
    try:
        pdf_path = get_pdf_path(file_id)
    except FileNotFoundError:
        return jsonify({"error": "PDF 文件不存在。"}), 404

    return send_file(pdf_path, mimetype="application/pdf")


@app.post("/api/translate")
def translate_pdf():
    payload = request.get_json(silent=True) or {}
    file_id = payload.get("file_id")
    target_language = payload.get("target_language", "zh-CN")

    if target_language not in {"zh-CN", "zh-TW", "en", "ja", "ko"}:
        return jsonify({"error": "目标语言不受支持。"}), 400

    try:
        pdf_path = get_pdf_path(str(file_id))
        pages = extract_pages(pdf_path)
    except FileNotFoundError:
        return jsonify({"error": "请先上传 PDF。"}), 404

    translated_pages = []

    try:
        for page in pages:
            text = page["text"]
            translated_pages.append({
                "page": page["page"],
                "source": text,
                "translation": translate_text(text, target_language) if text else "",
                "char_count": page["char_count"]
            })
    except requests.RequestException:
        return jsonify({"error": "连接 Google 翻译失败，请检查网络后重试。"}), 502

    return jsonify({
        "target_language": target_language,
        "pages": translated_pages
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
