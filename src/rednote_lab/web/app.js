const form = document.querySelector("#brief-form");
const sampleButton = document.querySelector("#sample-button");
const resultContent = document.querySelector("#result-content");
const emptyState = document.querySelector("#empty-state");
const formMessage = document.querySelector("#form-message");

const sample = {
  product: "便携手冲咖啡杯",
  audience: "早八通勤、又不想喝速溶的上班族",
  pain_point: "时间紧但想喝一杯稳定的手冲咖啡",
  selling_points: "杯体与滤杯一体，冲煮刻度清晰，拆洗步骤少",
  evidence: "产品说明书容量参数，连续 7 天通勤实拍记录，清洗计时视频",
  duration_seconds: "45",
  tone: "克制、生活化",
  call_to_action: "先收藏这套检查方法，再按预算和使用频率选择",
};

sampleButton.addEventListener("click", () => {
  Object.entries(sample).forEach(([key, value]) => {
    const field = form.elements.namedItem(key);
    if (field) field.value = value;
  });
  formMessage.textContent = "示例已载入，可以直接生成。";
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const submit = form.querySelector("button[type='submit']");
  submit.disabled = true;
  submit.querySelector("span").textContent = "正在生成…";
  formMessage.textContent = "";
  try {
    const data = Object.fromEntries(new FormData(form).entries());
    data.duration_seconds = Number(data.duration_seconds);
    const response = await fetch("/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });
    const payload = await response.json();
    if (!response.ok) throw new Error(payload.error || "生成失败");
    renderResult(payload);
  } catch (error) {
    formMessage.textContent = error.message;
  } finally {
    submit.disabled = false;
    submit.querySelector("span").textContent = "生成创作方案";
  }
});

function renderResult(plan) {
  emptyState.hidden = true;
  resultContent.hidden = false;
  resultContent.innerHTML = `
    <div class="result-header">
      <div><p class="step">02 / 创作方案</p><h2>可以开始拍了</h2><p class="result-meta">${escapeHtml(plan.meta.engine)} · 发布前需要人工复核</p></div>
      <button type="button" class="copy-button" id="copy-result">复制 JSON</button>
    </div>
    <div class="score-grid">${Object.entries(plan.scores).map(([name, value]) => `
      <div class="score"><b>${value}</b><span>${scoreName(name)}</span></div>`).join("")}</div>
    <section class="result-section"><h3>标题备选</h3>${plan.title_options.map((title, i) => `<div class="title-option">0${i + 1}. ${escapeHtml(title)}</div>`).join("")}</section>
    <section class="result-section"><h3>前 3 秒</h3><div class="hook">${escapeHtml(plan.hook)}</div></section>
    <section class="result-section"><h3>逐镜分镜</h3>${plan.shots.map((shot) => `
      <article class="shot">
        <div class="shot-time">${shot.start_second}–${shot.end_second}s</div>
        <div><strong>${escapeHtml(shot.visual)}</strong><p>${escapeHtml(shot.narration)}</p><span class="overlay">${escapeHtml(shot.overlay)}</span>${shot.evidence_ref ? `<p class="evidence">证据：${escapeHtml(shot.evidence_ref)}</p>` : ""}</div>
      </article>`).join("")}</section>
    <section class="result-section"><h3>发布文案</h3><div class="caption">${escapeHtml(plan.caption)}</div><div class="hashtags">${plan.hashtags.map(tag => `#${escapeHtml(tag)}`).join(" ")}</div></section>
    <section class="result-section"><h3>风险检查</h3>${renderRisks(plan.risk_findings)}</section>`;
  document.querySelector("#copy-result").addEventListener("click", async (event) => {
    await navigator.clipboard.writeText(JSON.stringify(plan, null, 2));
    event.currentTarget.textContent = "已复制";
  });
  resultContent.scrollIntoView({ behavior: "smooth", block: "start" });
}

function renderRisks(findings) {
  if (!findings.length) return '<div class="risk safe">未命中内置词表。注意：这不等于内容合规，仍需人工核验。</div>';
  return findings.map(item => `<div class="risk"><b>${escapeHtml(item.severity)}</b>${escapeHtml(item.message)}。${escapeHtml(item.suggestion)}</div>`).join("");
}

function scoreName(name) {
  return ({ hook: "开场", evidence: "证据", pacing: "节奏", cta: "行动", compliance: "合规" })[name] || name;
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>'"]/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "'": "&#39;", '"': "&quot;" })[char]);
}
