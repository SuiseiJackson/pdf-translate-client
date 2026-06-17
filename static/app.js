const pdfInput = document.querySelector("#pdfInput");
const uploadButton = document.querySelector("#uploadButton");
const translateButton = document.querySelector("#translateButton");
const targetLanguage = document.querySelector("#targetLanguage");
const pdfFrame = document.querySelector("#pdfFrame");
const viewer = document.querySelector(".viewer");
const statusText = document.querySelector("#statusText");
const pageCount = document.querySelector("#pageCount");
const resultList = document.querySelector("#resultList");

let currentFileId = null;

function setStatus(message, type = "") {
  statusText.textContent = message;
  statusText.className = `status ${type}`.trim();
}

function setLoading(isLoading) {
  uploadButton.disabled = isLoading;
  translateButton.disabled = isLoading || !currentFileId;
}

function escapeHtml(text) {
  return String(text || "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function renderExtractedPages(pages) {
  pageCount.textContent = `${pages.length} 页`;
  const totalChars = pages.reduce((sum, page) => sum + page.char_count, 0);

  if (totalChars === 0) {
    resultList.innerHTML = `<div class="empty-result">没有提取到文字。这个 PDF 可能是扫描图片，需要 OCR。</div>`;
    return;
  }

  resultList.innerHTML = pages.map((page) => `
    <article class="page-result">
      <h3>第 ${page.page} 页 - 已提取 ${page.char_count} 个字符</h3>
      <p class="source">${escapeHtml(page.text.slice(0, 500))}${page.text.length > 500 ? "..." : ""}</p>
    </article>
  `).join("");
}

function renderTranslations(pages) {
  resultList.innerHTML = pages.map((page) => `
    <article class="page-result">
      <h3>第 ${page.page} 页</h3>
      <p>${escapeHtml(page.translation || "这一页没有可翻译文字。")}</p>
      ${page.source ? `<div class="source">${escapeHtml(page.source)}</div>` : ""}
    </article>
  `).join("");
}

uploadButton.addEventListener("click", async () => {
  const file = pdfInput.files[0];

  if (!file) {
    setStatus("请先选择 PDF", "message-error");
    return;
  }

  const formData = new FormData();
  formData.append("pdf", file);

  setStatus("正在上传...");
  setLoading(true);
  resultList.innerHTML = `<div class="empty-result">正在读取 PDF 文字...</div>`;

  try {
    const response = await fetch("/api/upload", {
      method: "POST",
      body: formData
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "上传失败");
    }

    currentFileId = data.file_id;
    pdfFrame.src = data.pdf_url;
    viewer.classList.add("has-pdf");
    translateButton.disabled = false;
    setStatus(`已加载 ${data.page_count} 页`, "message-success");
    renderExtractedPages(data.text_pages);
  } catch (error) {
    currentFileId = null;
    translateButton.disabled = true;
    setStatus(error.message, "message-error");
    resultList.innerHTML = `<div class="empty-result">${escapeHtml(error.message)}</div>`;
  } finally {
    setLoading(false);
  }
});

translateButton.addEventListener("click", async () => {
  if (!currentFileId) {
    setStatus("请先上传 PDF", "message-error");
    return;
  }

  setStatus("正在翻译...");
  setLoading(true);
  resultList.innerHTML = `<div class="empty-result">正在连接 Google 翻译，请稍等...</div>`;

  try {
    const response = await fetch("/api/translate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        file_id: currentFileId,
        target_language: targetLanguage.value
      })
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "翻译失败");
    }

    setStatus("翻译完成", "message-success");
    renderTranslations(data.pages);
  } catch (error) {
    setStatus(error.message, "message-error");
    resultList.innerHTML = `<div class="empty-result">${escapeHtml(error.message)}</div>`;
  } finally {
    setLoading(false);
  }
});
