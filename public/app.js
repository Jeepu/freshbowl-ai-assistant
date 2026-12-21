/* 商家经营助手 (Demo Store: 春信轻食 FreshBowl) — 2-Round Branching SSE + Apple Vibrancy Workbench */

const ICONS = {
  sparkles: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.8 5.1L19 10l-5.2 1.9L12 17l-1.8-5.1L5 10l5.2-1.9L12 3z"/><path d="M19 3v4M21 5h-4M5 17v4M7 19H3"/></svg>`,
  pin: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 17v5"/><path d="M9 10.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H8a2 2 0 0 0 0 4 1 1 0 0 1 1 1z"/></svg>`,
  leaf: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg>`,
  chart: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="M7 16l4-4 4 4 5-6"/></svg>`,
  megaphone: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/></svg>`,
  plug: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/></svg>`,
  sliders: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><line x1="4" x2="4" y1="21" y2="14"/><line x1="4" x2="4" y1="10" y2="3"/><line x1="12" x2="12" y1="21" y2="12"/><line x1="12" x2="12" y1="8" y2="3"/><line x1="20" x2="20" y1="21" y2="16"/><line x1="20" x2="20" y1="12" y2="3"/><line x1="2" x2="6" y1="14" y2="14"/><line x1="10" x2="14" y1="8" y2="8"/><line x1="18" x2="22" y1="16" y2="16"/></svg>`,
  sun: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>`,
  moon: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>`,
  plus: `<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>`,
  send: `<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 5l7 7-7 7"/></svg>`,
  terminal: `<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><polyline points="4 17 10 11 4 5"/><line x1="12" x2="20" y1="19" y2="19"/></svg>`,
  close: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>`,
  chevronDown: `<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg>`,
  check: `<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>`,
  branch: `<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="6" x2="6" y1="3" y2="15"/><circle cx="18" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M18 9a9 9 0 0 1-9 9"/></svg>`,
  star: `<svg width="11" height="11" viewBox="0 0 24 24" fill="currentColor" stroke="none"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>`,
  cloudSun: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="M20 12h2"/><path d="m19.07 4.93-1.41 1.41"/><path d="M15.947 12.65a4 4 0 0 0-5.925-4.128"/><path d="M13 22H7a5 5 0 1 1 4.9-6H13a3 3 0 0 1 0 6Z"/></svg>`,
  cloudRain: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"/><path d="M16 14v6"/><path d="M8 14v6"/><path d="M12 16v6"/></svg>`,
  thumbsUp: `<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/></svg>`,
  thumbsDown: `<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M17 14V2"/><path d="M9 18.12 10 14H4.17a2 2 0 0 1-1.92-2.56l2.33-8A2 2 0 0 1 6.5 2H20a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-2.76a2 2 0 0 0-1.79 1.11L12 22a3.13 3.13 0 0 1-3-3.88Z"/></svg>`,
  bookOpen: `<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>`,
  messageSquare: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>`,
  starLg: `<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" stroke="none"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>`,
  brain: `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9.5 2A2.5 2.5 0 0 1 12 4.5v15a2.5 2.5 0 0 1-4.96.44 2.5 2.5 0 0 1-2.96-3.08 3 3 0 0 1-.34-5.58 2.5 2.5 0 0 1 1.32-4.24 2.5 2.5 0 0 1 4.44-2.54Z"/><path d="M14.5 2A2.5 2.5 0 0 0 12 4.5v15a2.5 2.5 0 0 0 4.96.44 2.5 2.5 0 0 0 2.96-3.08 3 3 0 0 0 .34-5.58 2.5 2.5 0 0 0-1.32-4.24 2.5 2.5 0 0 0-4.44-2.54Z"/></svg>`,
  camera: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/></svg>`,
  mic: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/></svg>`,
  keyboard: `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="14" x="2" y="5" rx="2"/><path d="M6 9h.01M10 9h.01M14 9h.01M18 9h.01M8 13h.01M12 13h.01M16 13h.01M7 17h10"/></svg>`,
  clock: `<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>`,
};

const RAG_KB_DOCS = {
  quality_sop: {
    id: "quality_sop",
    title: "《鲜切牛油果与低温鸡胸开盒效期 SOP v2.3》",
    category: "门店品控标准知识库",
    chunkId: "KB-SOP-014",
    score: "0.94",
    updatedAt: "2026-11-15",
    excerpt:
      "哈斯牛油果泥在 2–4℃ 冷藏开盒后最长安全食用窗为 24 小时；超过 24 小时极易发生褐变氧化发黑并伴随轻微苦涩味。低温慢煮鸡胸肉开袋后建议 36 小时内用完，临期 4 小时内须停止用于周卡复购主力菜品，并同步核查对应冷链供应商批次温控记录。",
  },
  review_recovery: {
    id: "review_recovery",
    title: "《轻食门店高频口感差评挽回与致歉券话术手册》",
    category: "口碑与老客留存知识库",
    chunkId: "KB-CRM-008",
    score: "0.91",
    updatedAt: "2026-11-22",
    excerpt:
      "当单一招牌 SKU 在 7 日内连续出现 ≥3 条口感/新鲜度差评并触发周卡续费滑坡时，应遵循「先停用异常批次、再精准定向补偿」原则：仅向近 14 天购买过受影响菜品或周卡的老客发放小额高门槛致歉换购券（如满 35 减 8，单人限 1 张），严禁全店普发大额券拉低正价心智。",
  },
  douyin_roi: {
    id: "douyin_roi",
    title: "《抖音本地推与千川净 ROI 核算口径白皮书》",
    category: "营销投放与财务知识库",
    chunkId: "KB-MKT-021",
    score: "0.93",
    updatedAt: "2026-11-18",
    excerpt:
      "餐饮商家切忌只看平台表观 GMV ROI：在扣除平台抽佣、食材成本与券后折让后，轻食门店净毛利率约 55%–60%，当千川单计划连续 3 天 CTR 低于 2.5% 且净 ROI 跌破 1.0 时，每继续投放即产生实质现金流亏损，应立即止损旧计划并更换 15 秒现制实拍新素材。",
  },
  price_war_playbook: {
    id: "price_war_playbook",
    title: "《商圈低价内卷期差异化引流组合策略库》",
    category: "商圈竞争与大盘策略库",
    chunkId: "KB-BENCH-005",
    score: "0.89",
    updatedAt: "2026-11-26",
    excerpt:
      "当 500 米同品类脱敏大盘中位价下探超 12% 且新客首单承压、但老客复购稳健时，切忌对招牌正价碗直接降价打价格战；建议单独配置贴近商圈中位线的「新客轻量体验碗」（控制蛋白克重保住 ≥¥12 单均毛利）承接冷启动流量，同时守住老客周卡利润盘。",
  },
  weather_ops_guide: {
    id: "weather_ops_guide",
    title: "《极端天气外卖运力波动与防误判置休指南》",
    category: "门店履约与风控知识库",
    chunkId: "KB-OPS-019",
    score: "0.95",
    updatedAt: "2026-11-28",
    excerpt:
      "午高峰强降雨引发平台骑手运力紧张与短时置休（30–45 分钟）属于典型外部不可抗力伪下跌。若近 7 日整体波动在 ±5% 以内且次日单量自然回弹，系统应明确拦截打折与下架冲动，避免因单日天气噪声引发长期毛利受损。",
  },
  attribution_manual: {
    id: "attribution_manual",
    title: "《商家经营助手 · 轻食单店精细化经营归因手册》",
    category: "商家经营方法论知识库",
    chunkId: "KB-PLAY-002",
    score: "0.88",
    updatedAt: "2026-11-20",
    excerpt:
      "中小餐饮门店营收下滑优先沿「新客获客 vs 老客留存」一分为二排查：老客复购与周卡续费同步滑坡时，优先下钻顾客评价与后厨开盒台账；新客首单断层而老客平稳时，优先排查投流素材衰减与商圈价格带偏移。",
  },
};

const state = {
  theme: localStorage.getItem("fb_theme") || "light",
  snapshot: null,
  activeView: "assistant",
  history: [],
  clarificationCount: 0,
  lastUserPrompt: "",
  lastResponse: null,
  lastEvaluatedVersion: null,
  revealedWidgets: [],
  drawerOpen: false,
  drawerTab: "sandbox",
  selectedEngineMode: "local",
  clientLlmMode: "local",
  clientApiKey: "",
  reviewFilter: "all",
  benchmarkFilters: {
    category: "salad",
    radius: "500m",
    price_band: "30_45",
    period: "7d_all",
  },
  aiLinkedViews: new Set(),
  justMergedChannels: false,
  feedbackDrawerOpen: false,
  historyRailOpen: false,
  historyFolderFilter: "全部",
  surveyDraft: {
    aiScore: 0,
    moduleScore: 0,
    favoriteModules: [],
    willingness: "",
    suggestion: "",
    submitted: false,
  },
  isSending: false,
};

function buildClientState() {
  if (!state.snapshot) return null;
  return {
    scenario_id: state.snapshot.scenario_id,
    data_version: state.snapshot.data_version,
    faults: state.snapshot.faults,
    todos: state.snapshot.todos,
    executed_actions: state.snapshot.executed_actions,
    memories: state.snapshot.memories,
    memory_policy: state.snapshot.memory_policy,
    chat_history: state.snapshot.chat_history,
    data: state.snapshot.data,
  };
}

function buildLlmOverride() {
  return {
    mode: state.clientLlmMode || "local",
    api_key: state.clientApiKey || "",
  };
}

let inFlightMutation = Promise.resolve();

function queueMutation(promiseFactory) {
  const next = inFlightMutation.then(promiseFactory, promiseFactory);
  inFlightMutation = next.catch(() => {});
  return next;
}

// --- Helpers ---
async function apiGet(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

async function apiPost(url, body) {
  const payload = { ...(body || {}), llm_override: buildLlmOverride() };
  if (url !== "/api/reset") {
    const cs = buildClientState();
    if (cs) payload.client_state = cs;
  }
  const runFetch = async () => {
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!res.ok) throw new Error(await res.text());
    return res.json();
  };
  if (url === "/api/chat") return runFetch();
  return queueMutation(runFetch);
}

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function pctDiff(curr, prev) {
  if (curr == null || prev == null || prev === 0) return null;
  return Number((((curr - prev) / prev) * 100).toFixed(1));
}

function ppDiff(curr, prev) {
  if (curr == null || prev == null) return null;
  return Number((curr - prev).toFixed(1));
}

function showToast(msg) {
  const toast = document.getElementById("hud-toast");
  toast.textContent = msg;
  toast.classList.remove("hidden");
  clearTimeout(toast._timer);
  toast._timer = setTimeout(() => toast.classList.add("hidden"), 2600);
}

function renderMarkdown(md) {
  const lines = escapeHtml(md).split("\n");
  let html = "";
  let inList = false;
  const formatInline = (text) =>
    text
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/`(.+?)`/g, "<code>$1</code>");

  for (const raw of lines) {
    const line = raw.trim();
    if (!line) {
      if (inList) { html += "</ul>"; inList = false; }
      continue;
    }
    if (line.startsWith("### ")) {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<h3>${formatInline(line.slice(4))}</h3>`;
    } else if (line.startsWith("- ")) {
      if (!inList) { html += "<ul>"; inList = true; }
      html += `<li>${formatInline(line.slice(2))}</li>`;
    } else {
      if (inList) { html += "</ul>"; inList = false; }
      html += `<p>${formatInline(line)}</p>`;
    }
  }
  if (inList) html += "</ul>";
  return html;
}

// --- Theme & SVG Injection ---
function applyTheme(theme) {
  state.theme = theme;
  localStorage.setItem("fb_theme", theme);
  document.documentElement.setAttribute("data-theme", theme);
  document.getElementById("theme-icon-slot").innerHTML = theme === "light" ? ICONS.sun : ICONS.moon;
  document.getElementById("theme-label").textContent = theme === "light" ? "浅色" : "深色";
  document.querySelectorAll("[data-set-theme]").forEach((b) => {
    b.classList.toggle("active", b.dataset.setTheme === theme);
  });
}

function injectStaticIcons() {
  document.getElementById("brand-icon-slot").innerHTML = ICONS.leaf;
  document.getElementById("new-chat-icon").innerHTML = ICONS.plus;
  document.getElementById("demo-icon-slot").innerHTML = ICONS.sliders;
  document.getElementById("send-icon-slot").innerHTML = ICONS.send;
  document.getElementById("close-drawer-icon").innerHTML = ICONS.close;
  const fbTabIcon = document.getElementById("fb-tab-icon");
  if (fbTabIcon) fbTabIcon.innerHTML = ICONS.messageSquare;
  const histIcon = document.getElementById("history-toggle-icon");
  if (histIcon) histIcon.innerHTML = ICONS.clock;
  document.querySelectorAll("[data-svg]").forEach((el) => {
    el.innerHTML = ICONS[el.dataset.svg] || "";
  });
  document.querySelectorAll("[data-svg-inline]").forEach((el) => {
    el.innerHTML = ICONS[el.dataset.svgInline] || "";
  });
}

// --- State Sync ---
async function loadState() {
  state.snapshot = await apiGet("/api/state");
  const serverMode = state.snapshot?.llm_status?.mode;
  if (serverMode === "deepseek" || serverMode === "local") {
    state.clientLlmMode = serverMode;
    state.selectedEngineMode = serverMode;
  }
  syncChromeUI();
  renderCurrentView();
  checkStaleBanner();
}

function syncChromeUI() {
  const snap = state.snapshot;
  if (!snap) return;

  const abnCount = snap.data.ingredients.filter((i) => i.status !== "normal").length;
  const ingBadge = document.getElementById("badge-ingredients");
  ingBadge.textContent = abnCount;
  ingBadge.classList.toggle("hidden", abnCount === 0);

  const todoCount = (snap.todos || []).length;
  const todoBadge = document.getElementById("badge-todos");
  todoBadge.textContent = todoCount;
  todoBadge.classList.toggle("hidden", todoCount === 0);

  const histCountEl = document.getElementById("history-count-tag");
  if (histCountEl) {
    histCountEl.textContent = (snap.chat_history || []).length;
  }
  if (state.historyRailOpen) {
    renderHistoryRail();
  }

  const topTodoPill = document.getElementById("topbar-todo-pill");
  const topLivePill = document.getElementById("topbar-live-pill");
  if (todoCount > 0) {
    document.getElementById("topbar-todo-text").textContent = `${todoCount} 项经营改善追踪中`;
    topTodoPill.classList.remove("hidden");
    topLivePill.classList.add("hidden");
  } else {
    topTodoPill.classList.add("hidden");
    topLivePill.classList.remove("hidden");
  }

  const homeDock = document.getElementById("home-todo-dock");
  if (todoCount > 0) {
    homeDock.innerHTML = snap.todos
      .slice(0, 3)
      .map(
        (t) => `<button class="home-todo-chip" data-goto-todo="${escapeHtml(t.id)}">${ICONS.pin}<span>追踪中：${escapeHtml(t.title)}</span></button>`
      )
      .join("");
    homeDock.classList.remove("hidden");
    homeDock.querySelectorAll("[data-goto-todo]").forEach((b) =>
      b.addEventListener("click", () => switchView("todos"))
    );
  } else {
    homeDock.classList.add("hidden");
  }

  const f = snap.data.funnel;
  const revPct = pctDiff(f.revenue, f.prev_revenue);
  const w = snap.data.weather_ops || {};
  const isRainy = w.is_rainy !== undefined ? Boolean(w.is_rainy) : Boolean(w.had_rain_pause);
  const city = w.city || "上海市杨浦区";
  const tempC = w.temp_c ?? (isRainy ? 14 : 18);
  const cond = w.condition || (isRainy ? "强降雨" : "多云");
  const deliveryNote = w.delivery_note || (isRainy ? "雨天路滑 · 取餐时效偏慢" : "配送运力正常");

  const weatherBtn = document.getElementById("home-weather-widget");
  if (weatherBtn) {
    weatherBtn.classList.toggle("rainy", isRainy);
    const wIcon = document.getElementById("home-weather-icon");
    const wLoc = document.getElementById("home-weather-loc");
    const wTemp = document.getElementById("home-weather-temp");
    const wNote = document.getElementById("home-weather-note");
    if (wIcon) wIcon.innerHTML = isRainy ? ICONS.cloudRain : ICONS.cloudSun;
    if (wLoc) wLoc.textContent = city;
    if (wTemp) wTemp.textContent = `${tempC}°C ${cond}`;
    if (wNote) wNote.textContent = deliveryNote;
  }

  const hour = new Date().getHours();
  const timeGreeting = hour < 11 ? "早安" : hour < 14 ? "午安" : hour < 19 ? "下午好" : "晚上好";
  const heroTitle = document.getElementById("hero-title");
  const heroSubtitle = document.getElementById("hero-subtitle");
  const todoNudge = document.getElementById("hero-todo-nudge");
  const todoNudgeText = document.getElementById("hero-todo-nudge-text");

  if (heroTitle && heroSubtitle) {
    if (isRainy) {
      heroTitle.textContent = `${timeGreeting}，主理人。今天雨天路滑，出门注意安全`;
      heroSubtitle.innerHTML = `${escapeHtml(city)}今日 <strong>${tempC}°C ${escapeHtml(cond)}</strong>，雨天骑手取餐时效变慢可能短时影响外卖订单。<br />建议先观察单日运力波动，切勿盲目打折或更换菜品。`;
    } else if (todoCount > 0) {
      const firstTodoTitle = snap.todos[0]?.title || "门店经营改善";
      heroTitle.textContent = `${timeGreeting}，主理人。你固定的 Todo 最近完成得怎么样了？`;
      heroSubtitle.innerHTML = `当前有 <strong>${todoCount} 项</strong>经营改善正在持续追踪（如「${escapeHtml(firstTodoTitle)}」），<br />点击下方追踪卡片可实时对比「固定基线 vs 最新门店数据」。`;
    } else {
      heroTitle.textContent = `${timeGreeting}，主理人。想看哪块经营情况？`;
      heroSubtitle.innerHTML = `已实时连接抖音门店漏斗、顾客口碑、品控台账与同品类脱敏大盘。<br />支持自主上传外部平台经营表并按线索分叉取数。`;
    }
  }

  if (todoNudge && todoNudgeText) {
    if (todoCount > 0 && isRainy) {
      todoNudgeText.textContent = `顺便提醒：你固定的 ${todoCount} 项经营改善 Todo 最近完成得怎么样了？`;
      todoNudge.classList.remove("hidden");
    } else {
      todoNudge.classList.add("hidden");
    }
  }

  const heroAlert = document.getElementById("hero-alert-text");
  if (isRainy && revPct > -10) {
    heroAlert.textContent = `雨天局部波动提醒（近7天 ${revPct >= 0 ? "+" : ""}${revPct}%）· 点击查看抗误判体检`;
  } else if (revPct <= -10) {
    heroAlert.textContent = `近7天营收波动 ${revPct}% · 检测到异常信号，点击发起排查`;
  } else {
    heroAlert.textContent = `门店经营总体平稳（${revPct >= 0 ? "+" : ""}${revPct}%）· 点击发起今日体检`;
  }

  const llm = snap.llm_status || { mode: "local", has_api_key: false };
  state.selectedEngineMode = llm.mode;
  const led = document.getElementById("engine-led");
  const shortLbl = document.getElementById("engine-short-label");
  if (llm.mode === "deepseek" && llm.has_api_key) {
    led.className = "engine-dot deepseek";
    shortLbl.textContent = "DeepSeek API";
  } else {
    led.className = "engine-dot local";
    shortLbl.textContent = "本地动态引擎";
  }

  syncSidebarAiLinks();
}

function syncSidebarAiLinks() {
  document.querySelectorAll(".rail-item[data-view]").forEach((btn) => {
    const view = btn.dataset.view;
    const isLinked = state.aiLinkedViews.has(view);
    btn.classList.toggle("ai-linked", isLinked);
    const tag = btn.querySelector(`[data-ai-tag="${view}"]`);
    if (tag) tag.classList.toggle("hidden", !isLinked);
  });
}

function updateAiLinkedViews(widgets, res) {
  const views = new Set();
  const mapWidgetToView = (w) => {
    if (w === "ingredients") return "ingredients";
    if (w === "marketing") return "marketing";
    if (w === "funnel" || w === "reviews") return "funnel_reviews";
    return null;
  };
  for (const w of widgets || []) {
    const v = mapWidgetToView(w);
    if (v) views.add(v);
  }
  for (const rp of res?.ui_directives?.reveal_prompts || []) {
    if (rp.tone === "alert") {
      const v = mapWidgetToView(rp.widget);
      if (v) views.add(v);
    }
  }
  state.aiLinkedViews = views;
  syncSidebarAiLinks();
}

function checkStaleBanner() {
  const banner = document.getElementById("stale-data-banner");
  if (!state.lastResponse || state.lastEvaluatedVersion === null || !state.snapshot) {
    banner.classList.add("hidden");
    return;
  }
  const stale = state.snapshot.data_version !== state.lastEvaluatedVersion && state.lastUserPrompt;
  banner.classList.toggle("hidden", !stale);
}

// --- View Navigation ---
async function switchView(viewName) {
  state.activeView = viewName;
  document.querySelectorAll(".rail-item[data-view]").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.view === viewName);
  });
  document.querySelectorAll(".stage-view").forEach((sec) => {
    sec.classList.toggle("active", sec.id === `view-${viewName}`);
  });
  if (viewName === "todos") {
    await inFlightMutation;
  }
  renderCurrentView();
  if (viewName === "assistant") checkStaleBanner();
}

function renderCurrentView() {
  if (!state.snapshot) return;
  if (state.activeView === "todos") renderTodosView();
  if (state.activeView === "ingredients") renderIngredientsPage();
  if (state.activeView === "funnel_reviews") renderFunnelReviewsPage();
  if (state.activeView === "marketing") renderMarketingPage();
  if (state.activeView === "mcp") renderMcpPage();
  if (state.drawerOpen) renderDrawerBody();
}

// --- Chat & Real SSE Streaming Choreography ---
function setAssistantMode(mode) {
  const shell = document.getElementById("assistant-shell");
  shell.classList.toggle("mode-focus", mode === "focus");
  shell.classList.toggle("mode-split", mode === "split");
}

function appendUserBubble(text) {
  const container = document.getElementById("chat-messages");
  const row = document.createElement("div");
  row.className = "msg-row user";
  row.innerHTML = `<div class="msg-bubble">${escapeHtml(text)}</div>`;
  container.appendChild(row);
  container.scrollTop = container.scrollHeight;
}

function createStreamingAssistantCard() {
  const container = document.getElementById("chat-messages");
  const row = document.createElement("div");
  row.className = "msg-row assistant";
  row.innerHTML = `
    <div class="msg-card">
      <div class="thinking-accordion is-streaming">
        <button type="button" class="thinking-toggle">
          <span class="thinking-toggle-left">
            <span class="thinking-spinner"></span>
            <span class="thinking-summary-text">正在校验意图与调度首轮数据…</span>
          </span>
          <span class="thinking-chevron">${ICONS.chevronDown}</span>
        </button>
        <div class="thinking-body">
          <div class="node-strip"></div>
          <div class="trace-steps-list"></div>
          <div class="branch-slot"></div>
        </div>
      </div>
      <div class="md-body"></div>
      <div class="dynamic-extras"></div>
    </div>
  `;

  const acc = row.querySelector(".thinking-accordion");
  row.querySelector(".thinking-toggle").addEventListener("click", () => {
    acc.classList.toggle("is-collapsed");
  });

  container.appendChild(row);
  container.scrollTop = container.scrollHeight;
  return row;
}

function renderNodeStrip(stripEl, nodesMap) {
  const ids = [1, 2, 3, 4, 5].filter((id) => nodesMap[id]);
  stripEl.innerHTML = ids
    .map((id) => {
      const n = nodesMap[id];
      return `<span class="node-pill ${escapeHtml(n.status)}" title="${escapeHtml((n.owner || "") + " · " + (n.detail || ""))}">${n.id}.${escapeHtml(n.name)}</span>`;
    })
    .join("");
}

async function consumeSseStream(url, body, onEvent) {
  const payload = { ...(body || {}), llm_override: buildLlmOverride() };
  const cs = buildClientState();
  if (cs) payload.client_state = cs;
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(await res.text());
  if (!res.body) throw new Error("浏览器不支持流式响应");

  const reader = res.body.getReader();
  const decoder = new TextDecoder("utf-8");
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    buffer = buffer.replace(/\r\n/g, "\n");

    let sepIndex;
    while ((sepIndex = buffer.indexOf("\n\n")) !== -1) {
      const rawBlock = buffer.slice(0, sepIndex);
      buffer = buffer.slice(sepIndex + 2);
      if (!rawBlock.trim()) continue;

      let eventName = "message";
      const dataLines = [];
      for (const line of rawBlock.split("\n")) {
        if (line.startsWith("event:")) {
          eventName = line.slice(6).trim();
        } else if (line.startsWith("data:")) {
          dataLines.push(line.slice(5).trimStart());
        }
      }
      if (!dataLines.length) continue;
      let parsed = null;
      try {
        parsed = JSON.parse(dataLines.join("\n"));
      } catch (_e) {
        parsed = dataLines.join("\n");
      }
      onEvent(eventName, parsed);
    }
  }
}

function selectRagCitations(res) {
  if (!res || res.needs_clarification) return [];
  const toolsCalled = new Set((res.tool_calls || []).map((t) => t.tool));
  const branch = res.branch_decision?.branch_type || "";
  const replyText = String(res.reply || "");
  const picks = [];

  if (branch === "weather_delivery") {
    picks.push(RAG_KB_DOCS.weather_ops_guide, RAG_KB_DOCS.attribution_manual);
  } else if (toolsCalled.has("query_marketing_and_competitors") || branch === "acquisition_marketing") {
    picks.push(RAG_KB_DOCS.douyin_roi, RAG_KB_DOCS.price_war_playbook);
  } else if (toolsCalled.has("query_ingredient_ledger") || toolsCalled.has("query_reviews_feedback")) {
    picks.push(RAG_KB_DOCS.quality_sop, RAG_KB_DOCS.review_recovery);
  } else if (toolsCalled.size > 0) {
    picks.push(RAG_KB_DOCS.attribution_manual);
  }
  return picks;
}

function openRagModal(docId) {
  const doc = RAG_KB_DOCS[docId];
  if (!doc) return;
  const overlay = document.getElementById("rag-modal-overlay");
  const titleEl = document.getElementById("rag-modal-title");
  const metaEl = document.getElementById("rag-modal-meta");
  const bodyEl = document.getElementById("rag-modal-body");
  if (!overlay || !bodyEl) return;

  if (titleEl) titleEl.textContent = doc.title;
  if (metaEl) metaEl.textContent = `${doc.category} · 模拟 RAG 语义检索命中片段`;
  bodyEl.innerHTML = `
    <div class="rag-chunk-meta">
      <span class="tag-pill blue">语义相关度 ${escapeHtml(doc.score)}</span>
      <span class="tag-pill green">片段编号 ${escapeHtml(doc.chunkId)}</span>
      <span style="font-size:11.5px;color:var(--text-muted);">知识库更新时间：${escapeHtml(doc.updatedAt)}</span>
    </div>
    <div class="rag-chunk-quote">${escapeHtml(doc.excerpt)}</div>
    <div class="rag-chunk-foot">
      <span>溯源说明：AI 回答已结合当前门店实时数据与上述内部运营知识库条款交叉校验。</span>
      <button type="button" class="secondary-btn" id="rag-modal-ok-btn">知道了</button>
    </div>
  `;
  bodyEl.querySelector("#rag-modal-ok-btn").addEventListener("click", closeRagModal);
  overlay.classList.remove("hidden");
}

function closeRagModal() {
  const overlay = document.getElementById("rag-modal-overlay");
  if (overlay) overlay.classList.add("hidden");
}

function buildResponseFeedbackHtml(isClarify) {
  const promptText = isClarify ? "这个追问引导对您有帮助吗？" : "这条经营分析对您有帮助吗？";
  return `
    <div class="ai-feedback-bar" data-fb-bar="1">
      <div class="ai-feedback-row">
        <span class="ai-feedback-prompt">${promptText}</span>
        <div class="fb-vote-group">
          <button type="button" class="fb-vote-btn" data-vote="up">${ICONS.thumbsUp}<span>有帮助</span></button>
          <button type="button" class="fb-vote-btn" data-vote="down">${ICONS.thumbsDown}<span>待改进</span></button>
        </div>
      </div>
      <div class="fb-badcase-row hidden" data-badcase-row="1">
        <span style="font-size:11px;color:var(--text-muted);">方便告诉我们哪里不够好吗：</span>
        <button type="button" class="fb-badcase-chip" data-reason="结论不够具体">结论不够具体</button>
        <button type="button" class="fb-badcase-chip" data-reason="数据口径有误">数据口径有误</button>
        <button type="button" class="fb-badcase-chip" data-reason="建议难落地">建议难落地</button>
      </div>
      <div class="fb-ack-note hidden" data-fb-ack="1"></div>
    </div>
  `;
}

function bindResponseFeedback(el, res) {
  const bar = el.querySelector("[data-fb-bar]");
  if (!bar) return;
  const upBtn = bar.querySelector('[data-vote="up"]');
  const downBtn = bar.querySelector('[data-vote="down"]');
  const badRow = bar.querySelector("[data-badcase-row]");
  const ackEl = bar.querySelector("[data-fb-ack]");
  const snippet = String(res?.reply || "").slice(0, 80);

  upBtn.addEventListener("click", async () => {
    upBtn.classList.add("active-up");
    downBtn.classList.remove("active-down");
    badRow.classList.add("hidden");
    ackEl.textContent = "感谢点赞 · 已记录为正向样本用于优化模型";
    ackEl.classList.remove("hidden");
    try {
      await apiPost("/api/feedback", {
        kind: "response_vote",
        vote: "up",
        prompt: state.lastUserPrompt,
        reply_snippet: snippet,
      });
    } catch (_e) {}
    showToast("已记录正向评价反馈");
  });

  downBtn.addEventListener("click", async () => {
    downBtn.classList.add("active-down");
    upBtn.classList.remove("active-up");
    badRow.classList.remove("hidden");
    ackEl.textContent = "已标记待改进，可选具体原因帮助 AI 迭代";
    ackEl.classList.remove("hidden");
    try {
      await apiPost("/api/feedback", {
        kind: "response_vote",
        vote: "down",
        prompt: state.lastUserPrompt,
        reply_snippet: snippet,
      });
    } catch (_e) {}
  });

  bar.querySelectorAll("[data-reason]").forEach((chip) => {
    chip.addEventListener("click", async () => {
      bar.querySelectorAll("[data-reason]").forEach((c) => c.classList.remove("picked"));
      chip.classList.add("picked");
      const reason = chip.dataset.reason;
      ackEl.textContent = `已归档改进原因「${reason}」· 感谢反馈`;
      ackEl.classList.remove("hidden");
      try {
        await apiPost("/api/feedback", {
          kind: "response_badcase",
          vote: "down",
          reason,
          prompt: state.lastUserPrompt,
          reply_snippet: snippet,
        });
      } catch (_e) {}
      showToast(`已记录反馈原因：${reason}`);
    });
  });
}

function mountAssistantExtras(el, res) {
  let html = "";

  if (res.needs_clarification && res.clarification_options?.length) {
    html += `<div class="clarify-row">${res.clarification_options
      .map((opt) => `<button class="clarify-chip" data-clarify="${escapeHtml(opt)}">${escapeHtml(opt)}</button>`)
      .join("")}</div>`;
    html += buildResponseFeedbackHtml(true);
    el.innerHTML = html;
    el.querySelectorAll("[data-clarify]").forEach((b) =>
      b.addEventListener("click", () => sendMessage(b.dataset.clarify))
    );
    bindResponseFeedback(el, res);
    return;
  }

  const ui = res.ui_directives || {};

  if (ui.evidence_pills?.length) {
    html += `<div class="evidence-pills-row">${ui.evidence_pills
      .map(
        (p) => `<button class="ev-pill ${p.tone === "danger" ? "danger" : ""}" data-spot-widget="${escapeHtml(p.target_widget)}">${escapeHtml(p.label)}</button>`
      )
      .join("")}</div>`;
  }

  if (ui.reveal_prompts?.length) {
    html += `<div class="reveal-prompts-stack">${ui.reveal_prompts
      .map((rp) => {
        const alreadyOpen = state.revealedWidgets.includes(rp.widget);
        return `
          <div class="reveal-card ${rp.tone === "alert" ? "alert" : ""}">
            <div class="reveal-card-text">
              <span class="reveal-badge">${escapeHtml(rp.badge)}</span> · ${escapeHtml(rp.text)}
            </div>
            <button class="reveal-btn" data-reveal-widget="${escapeHtml(rp.widget)}" ${alreadyOpen ? "disabled" : ""}>
              ${alreadyOpen ? `${ICONS.check}<span>已展开</span>` : escapeHtml(rp.button_label)}
            </button>
          </div>
        `;
      })
      .join("")}</div>`;
  }

  if (ui.action_cards?.length) {
    const executedIds = new Set((state.snapshot?.executed_actions || []).map((a) => a.id));
    html += `<div class="action-cards-stack"><div class="stack-label">可执行建议草稿</div>${ui.action_cards
      .map((act) => {
        const done = executedIds.has(act.id);
        return `
          <div class="action-draft-card">
            <div>
              <div class="action-priority">${escapeHtml(act.priority)}</div>
              <div class="action-title">${escapeHtml(act.title)}</div>
              <div class="action-impact">${escapeHtml(act.impact)}</div>
            </div>
            <button class="approve-btn" data-act-id="${escapeHtml(act.id)}" data-act-type="${escapeHtml(act.action_type)}" data-act-title="${escapeHtml(act.title)}" ${done ? "disabled" : ""}>
              ${done ? `${ICONS.check}<span>已批准执行</span>` : "批准执行"}
            </button>
          </div>
        `;
      })
      .join("")}</div>`;
  }

  if (ui.suggested_todo) {
    const td = ui.suggested_todo;
    const alreadyPinned = (state.snapshot?.todos || []).some((t) => t.title === td.title);
    html += `
      <div class="pin-todo-card">
        <div class="pin-todo-info">
          <strong>固定为长期追踪 Todo</strong>
          <span>${escapeHtml(td.title)}</span>
        </div>
        <button class="pin-todo-btn" id="pin-todo-cta-btn" ${alreadyPinned ? "disabled" : ""}>
          ${alreadyPinned ? `${ICONS.check}<span>已在追踪中</span>` : "固定到 Todo"}
        </button>
      </div>
    `;
  }

  const histCmp = res.historical_comparison || null;
  if (histCmp) {
    if (histCmp.blocked) {
      html += `<div class="hist-compare-card blocked">${ICONS.clock} ${escapeHtml(histCmp.reason || "本次数据不全，暂不与历史对话对比")}</div>`;
    } else {
      const toneCls = histCmp.status_tone === "red" ? "red" : "green";
      html += `
        <div class="hist-compare-card">
          <div class="hist-compare-head">
            <span class="hist-compare-title">${ICONS.clock}<span>历史同类回溯 · 曾于 ${escapeHtml(histCmp.history_date)}「${escapeHtml(histCmp.history_title)}」出现</span></span>
            <span class="tag-pill ${toneCls}">${escapeHtml(histCmp.status_label)}</span>
          </div>
          <div class="hist-compare-grid">
            <div class="hist-compare-col">
              <span>当时表现（${escapeHtml(histCmp.history_date)}）</span>
              <strong>${escapeHtml(histCmp.past_metrics)}</strong>
            </div>
            <div class="hist-compare-col">
              <span>本次最新表现</span>
              <strong>${escapeHtml(histCmp.current_metrics)}</strong>
            </div>
          </div>
          <div class="hist-compare-foot">
            <span class="hist-compare-delta">${escapeHtml(histCmp.delta_summary)}</span>
            <button type="button" class="hist-compare-link" data-open-hist-id="${escapeHtml(histCmp.history_id)}">查看该历史对话 →</button>
          </div>
        </div>
      `;
    }
  }

  const ragDocs = selectRagCitations(res);
  if (ragDocs.length) {
    html += `
      <div class="rag-citations-box">
        <div class="rag-citations-head">${ICONS.bookOpen}<span>知识库检索引用（RAG）</span></div>
        <div class="rag-citations-list">
          ${ragDocs
            .map(
              (doc, idx) =>
                `<button type="button" class="rag-cite-link" data-rag-doc="${escapeHtml(doc.id)}">[${idx + 1}] ${escapeHtml(doc.title)}</button>`
            )
            .join("")}
        </div>
      </div>
    `;
  }

  html += buildResponseFeedbackHtml(false);

  el.innerHTML = html;

  el.querySelectorAll("[data-spot-widget]").forEach((pill) => {
    const w = pill.dataset.spotWidget;
    const highlightCard = (on) => {
      const card = document.getElementById(`widget-${w}`);
      if (card) card.classList.toggle("spotlight", on);
    };
    pill.addEventListener("mouseenter", () => highlightCard(true));
    pill.addEventListener("mouseleave", () => highlightCard(false));
    pill.addEventListener("click", () => {
      if (!state.revealedWidgets.includes(w)) {
        state.revealedWidgets.push(w);
        renderEvidenceCanvas();
      }
      const card = document.getElementById(`widget-${w}`);
      if (card) {
        card.scrollIntoView({ behavior: "smooth", block: "center" });
        card.classList.add("spotlight");
        setTimeout(() => card.classList.remove("spotlight"), 1400);
      }
    });
  });

  el.querySelectorAll("[data-reveal-widget]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const w = btn.dataset.revealWidget;
      if (!state.revealedWidgets.includes(w)) {
        state.revealedWidgets.push(w);
        renderEvidenceCanvas();
      }
      btn.innerHTML = `${ICONS.check}<span>已展开</span>`;
      btn.disabled = true;
      const target = document.getElementById(`widget-${w}`);
      if (target) target.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  });

  el.querySelectorAll("[data-act-id]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      state.snapshot = await apiPost("/api/actions/execute", {
        action_id: btn.dataset.actId,
        action_type: btn.dataset.actType,
        title: btn.dataset.actTitle,
      });
      // Live-sync already-rendered right-canvas tool cards with updated store data
      if (state.lastResponse?.tool_calls) {
        for (const tc of state.lastResponse.tool_calls) {
          if (tc.tool === "query_ingredient_ledger" && tc.status === "ok" && tc.data) {
            tc.data.batches = JSON.parse(JSON.stringify(state.snapshot.data.ingredients));
            tc.data.abnormal_count = tc.data.batches.filter((b) => b.status !== "normal").length;
          }
          if (tc.tool === "query_marketing_and_competitors" && tc.status === "ok" && tc.data) {
            tc.data.marketing = JSON.parse(JSON.stringify(state.snapshot.data.marketing));
          }
        }
        renderEvidenceCanvas(state.lastResponse);
      }
      btn.innerHTML = `${ICONS.check}<span>已批准执行</span>`;
      btn.disabled = true;
      syncChromeUI();
      checkStaleBanner();
      showToast(`已批准执行：${btn.dataset.actTitle}`);
    });
  });

  const pinBtn = el.querySelector("#pin-todo-cta-btn");
  if (pinBtn && ui.suggested_todo) {
    pinBtn.addEventListener("click", async () => {
      state.snapshot = await apiPost("/api/todos", ui.suggested_todo);
      pinBtn.innerHTML = `${ICONS.check}<span>已在追踪中</span>`;
      pinBtn.disabled = true;
      syncChromeUI();
      showToast("已固定到「持续追踪」Todo，可随时核查改善情况");
    });
  }

  el.querySelectorAll("[data-rag-doc]").forEach((btn) => {
    btn.addEventListener("click", () => openRagModal(btn.dataset.ragDoc));
  });

  el.querySelectorAll("[data-open-hist-id]").forEach((btn) => {
    btn.addEventListener("click", () => openHistoryDetailModal(btn.dataset.openHistId));
  });

  bindResponseFeedback(el, res);
}

async function sendMessage(textOverride) {
  if (state.isSending) return;
  const input = document.getElementById("chat-input");
  const text = (textOverride ?? input.value).trim();
  if (!text) return;

  if (!textOverride) {
    input.value = "";
    input.style.height = "32px";
  }
  state.isSending = true;
  document.getElementById("send-btn").disabled = true;

  setAssistantMode("split");
  appendUserBubble(text);
  state.lastUserPrompt = text;

  const container = document.getElementById("chat-messages");
  const row = createStreamingAssistantCard();
  const acc = row.querySelector(".thinking-accordion");
  const summaryTextEl = row.querySelector(".thinking-summary-text");
  const nodeStripEl = row.querySelector(".node-strip");
  const stepsListEl = row.querySelector(".trace-steps-list");
  const branchSlotEl = row.querySelector(".branch-slot");
  const mdEl = row.querySelector(".md-body");
  const extrasEl = row.querySelector(".dynamic-extras");

  const nodesMap = {};
  const toolRowEls = {};
  const partialToolMap = {};
  let streamedReply = "";
  let finalRes = null;

  try {
    await consumeSseStream(
      "/api/chat/stream",
      {
        message: text,
        history: state.history,
        clarification_count: state.clarificationCount,
      },
      (evName, evData) => {
        if (evName === "node_update" && evData?.node) {
          nodesMap[evData.node.id] = evData.node;
          renderNodeStrip(nodeStripEl, nodesMap);
        } else if (evName === "thought" && evData?.text) {
          summaryTextEl.textContent = evData.text;
        } else if (evName === "tool_start" && evData?.tool) {
          const roundTag = `第 ${evData.round || 1} 轮`;
          const stepEl = document.createElement("div");
          stepEl.className = "trace-step-row";
          stepEl.innerHTML = `
            <span class="trace-step-main">
              <span class="round-badge">${roundTag}</span>
              <span>${escapeHtml(evData.label || evData.tool)}</span>
            </span>
            <span class="trace-meta">拉取中…</span>
          `;
          stepsListEl.appendChild(stepEl);
          toolRowEls[`${evData.round}-${evData.tool}`] = stepEl;
          summaryTextEl.textContent = `${roundTag}：${evData.label || evData.tool}`;
          container.scrollTop = container.scrollHeight;
        } else if (evName === "tool_done" && evData?.tool) {
          const resObj = evData.result || {};
          partialToolMap[evData.tool] = resObj;
          const stepEl = toolRowEls[`${evData.round}-${evData.tool}`];
          if (stepEl) {
            const meta = stepEl.querySelector(".trace-meta");
            const isErr = resObj.status !== "ok";
            meta.className = `trace-meta ${isErr ? "err" : ""}`;
            meta.textContent = `${isErr ? resObj.status : "完成"} · ${resObj.latency_ms ?? 0}ms`;
          }
          // Round 1 partial fly-in: show primary card on right canvas immediately!
          if (evData.partial_widgets?.length) {
            renderPartialCanvasWidgets(evData.partial_widgets, partialToolMap);
          }
        } else if (evName === "branch_decision" && evData) {
          summaryTextEl.textContent = "第 1 轮线索评估完成，正在执行分叉决策…";
          branchSlotEl.innerHTML = `
            <div class="branch-callout">
              <div class="branch-callout-title">${ICONS.branch}<span>Node 4 分叉判定</span></div>
              <div>${escapeHtml(evData.branch_reason || "")}</div>
              ${
                evData.skipped_tools?.length && evData.skipped_reason
                  ? `<div style="margin-top:3px;font-size:11px;color:var(--text-muted);">已裁剪：${escapeHtml(evData.skipped_reason)}</div>`
                  : ""
              }
            </div>
          `;
          container.scrollTop = container.scrollHeight;
        } else if (evName === "text_delta" && evData?.delta) {
          streamedReply += evData.delta;
          mdEl.innerHTML = renderMarkdown(streamedReply);
          container.scrollTop = container.scrollHeight;
        } else if (evName === "final_payload" && evData) {
          finalRes = evData;
        } else if (evName === "error" && evData?.error) {
          throw new Error(evData.error);
        }
      }
    );

    if (finalRes) {
      state.history.push({ role: "user", content: text });
      state.history.push({ role: "assistant", content: finalRes.reply });
      if (finalRes.needs_clarification) {
        state.clarificationCount += 1;
      } else {
        state.clarificationCount = 0;
        state.lastResponse = finalRes;
        state.lastEvaluatedVersion = finalRes.data_version;
        state.revealedWidgets = [...(finalRes.ui_directives?.active_widgets || [])];
        if (!finalRes.memory_context?.write_blocked) {
          const bt = finalRes.branch_decision?.branch_type || "";
          const tNames = (finalRes.tool_calls || []).map((t) => t.tool);
          const inferredFolder =
            bt === "weather_delivery" || /雨|置休/.test(finalRes.reply || "")
              ? "履约天气"
              : bt === "acquisition_marketing" || tNames.includes("query_marketing_and_competitors")
              ? "投流大盘"
              : "品控口碑";
          const inferredTopic = inferredFolder === "履约天气" ? "weather" : inferredFolder === "投流大盘" ? "marketing" : "quality";
          apiPost("/api/history/save", {
            title: text.slice(0, 18),
            folder: inferredFolder,
            topic: inferredTopic,
            metrics_brief: finalRes.historical_comparison?.current_metrics || "实时门店最新口径",
            user_query: text,
            reply_summary: String(finalRes.reply || "").replace(/[#*`>]/g, "").slice(0, 260),
            tools_used: tNames,
          })
            .then((updatedSnap) => {
              if (updatedSnap && updatedSnap.chat_history) {
                state.snapshot.chat_history = updatedSnap.chat_history;
                syncChromeUI();
              }
            })
            .catch(() => {});
        }
      }

      // Render final node strip cleanly
      const finalNodesMap = {};
      for (const n of finalRes.nodes || []) finalNodesMap[n.id] = n;
      renderNodeStrip(nodeStripEl, finalNodesMap);

      // Auto-collapse thinking accordion smoothly into a 1-line summary bar
      acc.classList.remove("is-streaming");
      acc.classList.add("is-collapsed");
      const tCount = (finalRes.tool_calls || []).length;
      const hasBranchRound2 = Boolean(finalRes.branch_decision?.next_tools?.length);
      if (finalRes.needs_clarification) {
        summaryTextEl.textContent = "Node 2 口径确认 · 等待选择排查切入点";
      } else if (tCount > 0) {
        const rLabel = hasBranchRound2 ? "已完成 2 轮分叉推理" : "已完成 1 轮推理";
        summaryTextEl.textContent = `${rLabel} · 调用 ${tCount} 个工具`;
      } else {
        summaryTextEl.textContent = "已完成本地规则校验";
      }

      mdEl.innerHTML = renderMarkdown(finalRes.reply || streamedReply);
      mountAssistantExtras(extrasEl, finalRes);
      renderEvidenceCanvas(finalRes);
      checkStaleBanner();
      container.scrollTop = container.scrollHeight;
    }
  } catch (err) {
    acc.classList.remove("is-streaming");
    acc.classList.add("is-collapsed");
    summaryTextEl.textContent = "请求异常";
    mdEl.innerHTML = `<p>请求出错：${escapeHtml(err.message)}</p>`;
  } finally {
    state.isSending = false;
    document.getElementById("send-btn").disabled = false;
  }
}

// --- Right Evidence Canvas & Interactive SVG Chart ---
function renderPartialCanvasWidgets(widgetNames, partialToolMap) {
  const container = document.getElementById("canvas-widgets");
  const subtitle = document.getElementById("canvas-subtitle");
  const traceBadge = document.getElementById("trace-count-badge");

  state.revealedWidgets = [...widgetNames];
  updateAiLinkedViews(widgetNames, null);
  traceBadge.textContent = String(Object.keys(partialToolMap).length);
  subtitle.textContent = "首轮核心证据已到达 · 正在分叉补查关联线索";

  let html = "";
  for (const w of widgetNames) {
    if (w === "funnel") html += buildFunnelWidgetHtml(partialToolMap.query_business_funnel, new Set());
    if (w === "reviews") html += buildReviewsWidgetHtml(partialToolMap.query_reviews_feedback, new Set());
    if (w === "ingredients") html += buildIngredientsWidgetHtml(partialToolMap.query_ingredient_ledger, new Set());
    if (w === "marketing") html += buildMarketingWidgetHtml(partialToolMap.query_marketing_and_competitors, new Set());
  }
  container.innerHTML = html;
  bindCanvasWidgetInteractions(container);
}

function renderEvidenceCanvas(latestRes) {
  const res = latestRes || state.lastResponse;
  const container = document.getElementById("canvas-widgets");
  const traceBadge = document.getElementById("trace-count-badge");
  const subtitle = document.getElementById("canvas-subtitle");

  if (!res || !res.tool_calls || res.tool_calls.length === 0) {
    updateAiLinkedViews([], null);
    traceBadge.textContent = "0";
    subtitle.textContent = "确认排查口径后将飞入对应证据模块";
    const d = state.snapshot?.data;
    const f = d?.funnel;
    const revPct = f ? pctDiff(f.revenue, f.prev_revenue) : 0;
    const abnCount = d ? d.ingredients.filter((i) => i.status !== "normal").length : 0;
    container.innerHTML = `
      <div class="ev-card">
        <div class="ev-card-title">等待确认诊断口径</div>
        <p style="font-size:13px;color:var(--text-secondary);line-height:1.6;margin-top:6px;">
          为避免盲目堆砌全量报表，请在左侧选择一个排查切入点，工作台将按线索分叉取数并飞入核心证据。
        </p>
      </div>
      ${
        f
          ? `<div class="ev-card">
              <div class="ev-card-head">
                <div class="ev-card-title">当前门店脉搏速览</div>
                <span class="tag-pill ${revPct <= -10 ? "red" : "green"}">待深入归因</span>
              </div>
              <div class="kpi-grid">
                <div class="kpi-box"><div class="kpi-label">7日营收</div><div class="kpi-val">¥${f.revenue.toLocaleString()}</div><div class="kpi-delta ${revPct < 0 ? "down" : "up"}">${revPct}%</div></div>
                <div class="kpi-box"><div class="kpi-label">老客复购</div><div class="kpi-val">${f.repeat_rate}%</div><div class="kpi-delta flat">上期 ${f.prev_repeat_rate}%</div></div>
                <div class="kpi-box"><div class="kpi-label">店铺评分</div><div class="kpi-val">${d.reviews.rating}</div><div class="kpi-delta flat">差评 ${d.reviews.negative_count} 条</div></div>
                <div class="kpi-box"><div class="kpi-label">品控台账</div><div class="kpi-val">${abnCount} 批</div><div class="kpi-delta ${abnCount > 0 ? "down" : "up"}">${abnCount > 0 ? "存在预警" : "全部新鲜"}</div></div>
              </div>
            </div>`
          : ""
      }
    `;
    return;
  }

  traceBadge.textContent = String(res.tool_calls.length);
  subtitle.textContent = `${res.mode_used === "deepseek_api" ? "DeepSeek Function Calling" : "2 轮线索分叉推理"} · 已展开 ${state.revealedWidgets.length} 个模块`;

  const tmap = {};
  for (const tc of res.tool_calls) tmap[tc.tool] = tc;
  const highlights = new Set(res.ui_directives?.highlights || []);
  const widgets = state.revealedWidgets.length ? state.revealedWidgets : ["funnel"];
  updateAiLinkedViews(widgets, res);

  let html = "";
  for (const w of widgets) {
    if (w === "funnel") html += buildFunnelWidgetHtml(tmap.query_business_funnel, highlights);
    if (w === "reviews") html += buildReviewsWidgetHtml(tmap.query_reviews_feedback, highlights);
    if (w === "ingredients") html += buildIngredientsWidgetHtml(tmap.query_ingredient_ledger, highlights);
    if (w === "marketing") html += buildMarketingWidgetHtml(tmap.query_marketing_and_competitors, highlights);
  }
  container.innerHTML = html;
  bindCanvasWidgetInteractions(container);

  if (state.drawerOpen) renderDrawerBody();
}

function bindCanvasWidgetInteractions(container) {
  container.querySelectorAll("[data-fix-batch]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      state.snapshot = await apiPost("/api/ingredient/replace", { batch_id: btn.dataset.fixBatch });
      syncChromeUI();
      checkStaleBanner();
      btn.innerHTML = `${ICONS.check}<span>已换新</span>`;
      btn.disabled = true;
      showToast("已记录新批次开盒，可点击顶部重问验证诊断更新");
    });
  });
  container.querySelectorAll("[data-jump-view]").forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.jumpView));
  });
  bindChartTooltips(container);
}

function buildTrendSvg(dailyTrend) {
  if (!dailyTrend || dailyTrend.length < 2) return "";
  const vals = dailyTrend.flatMap((d) => [d.revenue, d.prev]);
  const rawMin = Math.min(...vals);
  const rawMax = Math.max(...vals);
  const minV = Math.floor((rawMin * 0.92) / 100) * 100;
  const maxV = Math.ceil((rawMax * 1.05) / 100) * 100;
  const midV = Math.round((minV + maxV) / 2);

  const w = 520;
  const h = 116;
  const padLeft = 46;
  const padRight = 18;
  const padY = 14;

  const toX = (i) => padLeft + (i / (dailyTrend.length - 1)) * (w - padLeft - padRight);
  const toY = (v) => padY + ((maxV - v) / (maxV - minV || 1)) * (h - padY * 2);

  const yTicks = [maxV, midV, minV]
    .map((tv) => {
      const ty = toY(tv).toFixed(1);
      return `
        <line x1="${padLeft}" y1="${ty}" x2="${w - padRight}" y2="${ty}" stroke="var(--border-hairline)" stroke-width="1" />
        <text x="${padLeft - 6}" y="${Number(ty) + 3}" text-anchor="end" font-size="10" fill="var(--text-muted)">¥${(tv / 1000).toFixed(1)}k</text>
      `;
    })
    .join("");

  const currPts = dailyTrend.map((d, i) => `${toX(i).toFixed(1)},${toY(d.revenue).toFixed(1)}`).join(" ");
  const prevPts = dailyTrend.map((d, i) => `${toX(i).toFixed(1)},${toY(d.prev).toFixed(1)}`).join(" ");
  const areaPts = `${toX(0).toFixed(1)},${h - 4} ${currPts} ${toX(dailyTrend.length - 1).toFixed(1)},${h - 4}`;

  const guides = dailyTrend
    .map((d, i) => {
      const cx = toX(i).toFixed(1);
      return `<line class="chart-guide-line" data-guide-idx="${i}" x1="${cx}" y1="${padY - 4}" x2="${cx}" y2="${h - 2}" stroke="var(--text-muted)" stroke-width="1" stroke-dasharray="3 3" />`;
    })
    .join("");

  const dots = dailyTrend
    .map((d, i) => {
      const cx = toX(i).toFixed(1);
      const cy = toY(d.revenue).toFixed(1);
      return `
        <circle class="chart-point-ring" data-ring-idx="${i}" cx="${cx}" cy="${cy}" r="7" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5" />
        <circle cx="${cx}" cy="${cy}" r="3.2" fill="var(--accent)" />
        <circle class="chart-hit-dot" data-chart-idx="${i}" cx="${cx}" cy="${cy}" r="15" fill="transparent" />
      `;
    })
    .join("");

  const labels = dailyTrend
    .map(
      (d, i) =>
        `<text x="${toX(i).toFixed(1)}" y="${h + 15}" text-anchor="middle" font-size="10" fill="var(--text-muted)">${escapeHtml(d.day)}</text>`
    )
    .join("");

  const trendJson = escapeHtml(JSON.stringify(dailyTrend));

  return `
    <div class="chart-wrap" data-trend='${trendJson}'>
      <div class="chart-head">
        <span>近 7 日营业额走势（实线：本期 · 虚线：上期基线）</span>
        <span>单位：元 · 悬停看明细</span>
      </div>
      <svg viewBox="0 0 ${w} ${h + 22}" width="100%" height="134" style="overflow:visible;">
        <defs>
          <linearGradient id="revGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="var(--accent)" stop-opacity="0.22" />
            <stop offset="100%" stop-color="var(--accent)" stop-opacity="0.0" />
          </linearGradient>
        </defs>
        ${yTicks}
        ${guides}
        <polyline points="${prevPts}" fill="none" stroke="var(--text-muted)" stroke-width="1.4" stroke-dasharray="4 4" opacity="0.55" />
        <polygon points="${areaPts}" fill="url(#revGrad)" />
        <polyline class="trend-path" points="${currPts}" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
        ${dots}
        ${labels}
      </svg>
      <div class="chart-tooltip hidden"></div>
    </div>
  `;
}

function bindChartTooltips(rootEl) {
  rootEl.querySelectorAll(".chart-wrap[data-trend]").forEach((wrap) => {
    let points = [];
    try {
      points = JSON.parse(wrap.dataset.trend || "[]");
    } catch (_e) {
      return;
    }
    const tooltip = wrap.querySelector(".chart-tooltip");
    const svg = wrap.querySelector("svg");
    if (!tooltip || !svg || !points.length) return;

    const clearHover = () => {
      tooltip.classList.add("hidden");
      wrap.querySelectorAll(".chart-point-ring.active, .chart-guide-line.active").forEach((el) => {
        el.classList.remove("active");
      });
    };

    wrap.querySelectorAll(".chart-hit-dot").forEach((hit) => {
      const idx = Number(hit.dataset.chartIdx);
      const pt = points[idx];
      if (!pt) return;

      const showAtPoint = () => {
        clearHover();
        const ring = wrap.querySelector(`[data-ring-idx="${idx}"]`);
        const guide = wrap.querySelector(`[data-guide-idx="${idx}"]`);
        if (ring) ring.classList.add("active");
        if (guide) guide.classList.add("active");

        const diffAmt = pt.revenue - pt.prev;
        const diffPct = pctDiff(pt.revenue, pt.prev);
        const sign = diffAmt >= 0 ? "+" : "-";
        const pctSign = diffPct >= 0 ? "+" : "";
        const cls = diffAmt < 0 ? "delta-neg" : "delta-pos";

        tooltip.innerHTML = `
          <div class="chart-tooltip-day">${escapeHtml(pt.day)}</div>
          <div class="chart-tooltip-row"><span>本期营收</span><strong>¥${pt.revenue.toLocaleString()}</strong></div>
          <div class="chart-tooltip-row"><span>上期基线</span><span>¥${pt.prev.toLocaleString()}</span></div>
          <div class="chart-tooltip-row"><span>环比差额</span><span class="${cls}">${sign}¥${Math.abs(diffAmt).toLocaleString()} (${pctSign}${diffPct}%)</span></div>
        `;

        const wrapRect = wrap.getBoundingClientRect();
        const dotRect = hit.getBoundingClientRect();
        const leftPx = Math.max(98, Math.min(wrapRect.width - 98, dotRect.left - wrapRect.left + dotRect.width / 2));
        const topPx = dotRect.top - wrapRect.top + dotRect.height / 2;

        // Place below unless dot is near the very bottom of the chart, keeping .chart-head clear
        if (topPx < 130) {
          tooltip.classList.remove("pos-above");
          tooltip.classList.add("pos-below");
        } else {
          tooltip.classList.remove("pos-below");
          tooltip.classList.add("pos-above");
        }

        tooltip.style.left = `${leftPx}px`;
        tooltip.style.top = `${topPx}px`;
        tooltip.classList.remove("hidden");
      };

      hit.addEventListener("mouseenter", showAtPoint);
      hit.addEventListener("mouseleave", clearHover);
    });

    wrap.addEventListener("mouseleave", clearHover);
  });
}

function buildFunnelWidgetHtml(toolRes, highlights) {
  if (!toolRes) return "";
  if (toolRes.status !== "ok") {
    return `
      <div class="ev-card alert-border" id="widget-funnel">
        <div class="ev-card-head">
          <div class="ev-card-title">经营漏斗与核心大盘</div>
          <span class="tag-pill red">${escapeHtml(toolRes.status)}</span>
        </div>
        <p style="font-size:13px;color:var(--red);">${escapeHtml(toolRes.error)}</p>
      </div>
    `;
  }
  const f = toolRes.data.funnel;
  const revPct = pctDiff(f.revenue, f.prev_revenue);
  const newPct = pctDiff(f.new_customer_orders, f.prev_new_customer_orders);
  const repPp = ppDiff(f.repeat_rate, f.prev_repeat_rate);
  const passPp = ppDiff(f.pass_renewal_rate, f.prev_pass_renewal_rate);

  const isRevHot = highlights.has("revenue_drop");
  const isRetHot = highlights.has("retention_drop");
  const isAcqHot = highlights.has("acquisition_drop");

  return `
    <div class="ev-card ${isRevHot || isRetHot || isAcqHot ? "alert-border" : ""}" id="widget-funnel">
      <div class="ev-card-head">
        <div class="ev-card-title">经营转化漏斗与用户资产 <span class="tag-pill ${revPct <= -10 ? "red" : "green"}">${revPct >= 0 ? "+" : ""}${revPct}%</span></div>
        <div class="ev-head-actions">
          <span style="font-size:11.5px;color:var(--text-muted);">${escapeHtml(f.date_range_label)}</span>
          <button class="goto-module-btn" data-jump-view="funnel_reviews">前往「经营口碑」完整页 →</button>
        </div>
      </div>
      <div class="kpi-grid">
        <div class="kpi-box ${isRevHot ? "hot" : ""}">
          <div class="kpi-label">7日总营收</div>
          <div class="kpi-val">¥${f.revenue.toLocaleString()}</div>
          <div class="kpi-delta ${revPct < 0 ? "down" : "up"}">较上期 ${revPct}%</div>
        </div>
        <div class="kpi-box ${isAcqHot ? "hot" : ""}">
          <div class="kpi-label">新客首单</div>
          <div class="kpi-val">${f.new_customer_orders} 单</div>
          <div class="kpi-delta ${newPct <= -10 ? "down" : "flat"}">较上期 ${newPct}%</div>
        </div>
        <div class="kpi-box ${isRetHot ? "hot" : ""}">
          <div class="kpi-label">老客复购率</div>
          <div class="kpi-val">${f.repeat_rate}%</div>
          <div class="kpi-delta ${repPp <= -5 ? "down" : "flat"}">${repPp >= 0 ? "+" : ""}${repPp}pp</div>
        </div>
        <div class="kpi-box ${isRetHot ? "hot" : ""}">
          <div class="kpi-label">周卡/月卡续费</div>
          <div class="kpi-val">${f.pass_renewal_rate}%</div>
          <div class="kpi-delta ${passPp <= -8 ? "down" : "flat"}">${passPp >= 0 ? "+" : ""}${passPp}pp</div>
        </div>
      </div>
      ${buildTrendSvg(f.daily_trend)}
      <div class="funnel-rows">
        <div class="funnel-row">
          <span>曝光 → 进店率</span>
          <div class="bar-track"><div class="bar-fill ${isAcqHot ? "danger" : ""}" style="width:${Math.max(4, Math.min(100, f.visit_rate))}%"></div></div>
          <span>${f.visit_rate}% (前${f.prev_visit_rate}%)</span>
        </div>
        <div class="funnel-row">
          <span>进店 → 下单转化</span>
          <div class="bar-track"><div class="bar-fill" style="width:${Math.max(4, Math.min(100, f.order_conversion_rate))}%"></div></div>
          <span>${f.order_conversion_rate}% (前${f.prev_order_conversion_rate}%)</span>
        </div>
        <div class="funnel-row">
          <span>套餐/周卡核销</span>
          <div class="bar-track"><div class="bar-fill ${isRetHot ? "danger" : ""}" style="width:${Math.max(4, Math.min(100, f.bundle_redemption_rate))}%"></div></div>
          <span>${f.bundle_redemption_rate}% (前${f.prev_bundle_redemption_rate}%)</span>
        </div>
      </div>
    </div>
  `;
}

function renderStarsSvg(count) {
  const n = Math.max(0, Math.min(5, Number(count || 0)));
  let s = `<span class="rating-stars" aria-label="${n}星">`;
  for (let i = 0; i < n; i++) s += ICONS.star;
  s += `</span>`;
  return s;
}

function buildReviewsWidgetHtml(toolRes, highlights) {
  if (!toolRes) return "";
  if (toolRes.status !== "ok") {
    return `
      <div class="ev-card alert-border" id="widget-reviews">
        <div class="ev-card-head"><div class="ev-card-title">口碑与差评监测</div><span class="tag-pill red">工具异常已降级</span></div>
        <p style="font-size:13px;color:var(--red);">${escapeHtml(toolRes.error)}</p>
      </div>
    `;
  }
  const r = toolRes.data;
  const isHot = highlights.has("quality_reviews_spike");
  const clustersHtml = (r.clusters || [])
    .map((c) => `<span class="tag-pill ${c.sentiment === "quality" ? "red" : "amber"}">${escapeHtml(c.tag)} ×${c.count}</span>`)
    .join(" ");

  const sourceItems = (r.matched_items && r.matched_items.length ? r.matched_items : r.items) || [];
  const itemsHtml = sourceItems
    .slice(0, 4)
    .map((item) => {
      let text = escapeHtml(item.text);
      for (const kw of item.keywords || []) {
        text = text.replace(escapeHtml(kw), `<span class="hl-bad">${escapeHtml(kw)}</span>`);
      }
      return `
        <div class="review-item">
          <div class="review-meta">
            <span><strong>${escapeHtml(item.sku)}</strong> · ${escapeHtml(item.channel)} · ${renderStarsSvg(item.rating)}</span>
            <span>${escapeHtml(item.date)}</span>
          </div>
          <div>${text}</div>
        </div>
      `;
    })
    .join("");

  const hasQualityIssue = (r.clusters || []).some((c) => c.sentiment === "quality");

  return `
    <div class="ev-card ${isHot ? "alert-border" : ""}" id="widget-reviews">
      <div class="ev-card-head">
        <div class="ev-card-title">评价与口碑高亮 <span class="tag-pill ${r.negative_count >= 5 ? "red" : "green"}">${r.rating} 分 · 差评 ${r.negative_count} 条</span></div>
        <div class="ev-head-actions">
          <button class="goto-module-btn" data-jump-view="funnel_reviews">前往「经营口碑」完整页 →</button>
        </div>
      </div>
      ${
        hasQualityIssue
          ? `<div class="teaching-cue-bar">
               <span>排查路径：看到口感/新鲜度差评 → 点右侧按钮去「品控台账」核对开盒批次与进货供应商</span>
               <button class="teaching-cue-link" data-jump-view="ingredients">去品控台账溯源 →</button>
             </div>`
          : ""
      }
      <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px;">${clustersHtml}</div>
      ${itemsHtml}
    </div>
  `;
}

function buildIngredientsWidgetHtml(toolRes, highlights) {
  if (!toolRes) return "";
  if (toolRes.status !== "ok") {
    return `<div class="ev-card alert-border" id="widget-ingredients"><div class="ev-card-title">品控台账</div><p style="color:var(--red);">${escapeHtml(toolRes.error)}</p></div>`;
  }
  const batches = toolRes.data.batches || [];
  const isHot = highlights.has("ingredient_freshness_alert");
  const rowsHtml = batches
    .map((b) => {
      const badgeClass = b.status === "expired" ? "red" : b.status === "expiring" ? "amber" : "green";
      const badgeText =
        b.status === "expired"
          ? `超时 ${Math.abs(b.remaining_hours)}h`
          : b.status === "expiring"
          ? `临期 ${b.remaining_hours}h`
          : `新鲜 ${b.remaining_hours}h`;
      const actionBtn =
        b.status !== "normal"
          ? `<button class="secondary-btn" data-fix-batch="${escapeHtml(b.batch_id)}">换新批次</button>`
          : "";
      return `
        <div class="batch-row-card ${b.status !== "normal" ? "is-alert" : ""}">
          <div class="batch-row-info">
            <div class="batch-row-top">
              <strong>${escapeHtml(b.name)}</strong>
              <span style="color:var(--text-muted);font-size:11px;">${escapeHtml(b.batch_id)}</span>
              ${b.supplier ? `<span class="tag-pill blue">${escapeHtml(b.supplier)}</span>` : ""}
            </div>
            <div class="batch-row-sub">
              开盒 ${escapeHtml(b.opened_at)}（保质 ${b.shelf_life_hours}h · ${escapeHtml(b.storage_zone || "冷藏区")}）· 关联：${escapeHtml((b.linked_skus || []).join("、"))}
            </div>
          </div>
          <div class="batch-row-actions">
            <span class="tag-pill ${badgeClass}">${badgeText}</span>
            ${actionBtn}
          </div>
        </div>
      `;
    })
    .join("");

  return `
    <div class="ev-card ${isHot ? "alert-border" : ""}" id="widget-ingredients">
      <div class="ev-card-head">
        <div class="ev-card-title">生意前品控与供应商批次溯源</div>
        <div class="ev-head-actions">
          <span class="tag-pill ${toolRes.data.abnormal_count > 0 ? "red" : "green"}">异常 ${toolRes.data.abnormal_count} 批</span>
          <button class="goto-module-btn" data-jump-view="ingredients">前往「品控台账」完整页 →</button>
        </div>
      </div>
      <div class="teaching-cue-bar">
        <span>溯源习惯：遇到单品差评或周卡骤跌，随时去左侧「品控台账」查开盒时间与供应商，决定换批或换供</span>
      </div>
      <div class="batch-list">${rowsHtml}</div>
    </div>
  `;
}

function buildMarketingWidgetHtml(toolRes, highlights) {
  if (!toolRes) return "";
  if (toolRes.status !== "ok") {
    return `
      <div class="ev-card alert-border" id="widget-marketing">
        <div class="ev-card-head"><div class="ev-card-title">千川投流与同品类脱敏大盘</div><span class="tag-pill red">工具异常已降级</span></div>
        <p style="font-size:13px;color:var(--red);">${escapeHtml(toolRes.error)}</p>
      </div>
    `;
  }
  const m = toolRes.data.marketing;
  const bench = toolRes.data.market_benchmark;
  const ctrPct = pctDiff(m.ad_ctr, m.prev_ad_ctr);
  const isHot = highlights.has("ad_efficiency_drop") || highlights.has("competitor_price_pressure");

  const benchRows = (bench?.metrics || [])
    .slice(0, 4)
    .map((row) => {
      const unitPrefix = row.unit === "¥" ? "¥" : "";
      const unitSuffix = row.unit === "%" ? "%" : "";
      const pillCls = row.status === "healthy" ? "green" : row.status === "alert" ? "amber" : "red";
      return `
      <tr>
        <td><strong>${escapeHtml(row.label)}</strong></td>
        <td><strong>${unitPrefix}${row.store_val}${unitSuffix}</strong></td>
        <td>第 ${row.rank}/${row.pool_size} 位</td>
        <td>${unitPrefix}${row.avg}${unitSuffix}</td>
        <td>${unitPrefix}${row.median}${unitSuffix}</td>
        <td><span class="tag-pill ${pillCls}">${escapeHtml(row.percentile_text)}</span></td>
      </tr>
    `;
    })
    .join("");

  return `
    <div class="ev-card ${isHot ? "alert-border" : ""}" id="widget-marketing">
      <div class="ev-card-head">
        <div class="ev-card-title">自有投流与同品类脱敏大盘对标</div>
        <div class="ev-head-actions">
          <span class="tag-pill ${m.ad_roi < 1.8 ? "red" : "blue"}">GMV ROI ${m.ad_roi} · 净ROI ${m.net_roi ?? 1.5}</span>
          <button class="goto-module-btn" data-jump-view="marketing">前往「营销与大盘」多维筛选 →</button>
        </div>
      </div>
      <div class="kpi-grid">
        <div class="kpi-box ${ctrPct <= -25 ? "hot" : ""}">
          <div class="kpi-label">千川点击率 CTR</div>
          <div class="kpi-val">${m.ad_ctr}%</div>
          <div class="kpi-delta ${ctrPct <= -20 ? "down" : "flat"}">较上期 ${ctrPct}%</div>
        </div>
        <div class="kpi-box ${m.ad_roi < 1.8 ? "hot" : ""}">
          <div class="kpi-label">投放 GMV / 净ROI</div>
          <div class="kpi-val">${m.ad_roi} / ${m.net_roi ?? 1.5}</div>
          <div class="kpi-delta ${m.ad_roi < 1.8 ? "down" : "flat"}">上期 ${m.prev_ad_roi}</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-label">大盘套餐中位价</div>
          <div class="kpi-val">¥${bench?.median_bundle_price ?? 38.0}</div>
          <div class="kpi-delta ${bench?.price_war_active ? "down" : "flat"}">P25 低线 ¥${bench?.p25_bundle_price ?? 35.0}</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-label">500m 样本池综合排名</div>
          <div class="kpi-val">第 ${bench?.overall_rank ?? "-"}/${bench?.sample_pool_size ?? 18} 位</div>
          <div class="kpi-delta flat">达人 ${m.kol_orders} 单 · 脱敏聚合</div>
        </div>
      </div>
      ${
        benchRows
          ? `<div style="font-size:11.5px;color:var(--text-muted);margin-bottom:6px;">${escapeHtml(bench.privacy_note || "")}</div>
             <table class="clean-table">
               <thead><tr><th>对标指标</th><th>本店</th><th>Rank</th><th>均值</th><th>中位数</th><th>分位状态</th></tr></thead>
               <tbody>${benchRows}</tbody>
             </table>`
          : ""
      }
    </div>
  `;
}

// --- View 2: Pinned Todo Tracker View ---
function renderTodosView() {
  const todos = state.snapshot.todos || [];
  const d = state.snapshot.data;
  const container = document.getElementById("todos-view-content");

  if (!todos.length) {
    container.innerHTML = `
      <div class="ev-card" style="text-align:center;padding:42px 24px;">
        <div style="font-size:15px;font-weight:600;margin-bottom:8px;">暂无正在追踪的经营 Todo</div>
        <p style="font-size:13px;color:var(--text-secondary);margin-bottom:16px;">
          向 AI 发起一次经营诊断后，可以将核心结论固定到这里，方便后续随时点开评论区或投流看板确认是否真正改善。
        </p>
        <button class="accent-btn" id="empty-todo-go-ai">回到 AI 助理发起诊断</button>
      </div>
    `;
    document.getElementById("empty-todo-go-ai").addEventListener("click", () => switchView("assistant"));
    return;
  }

  const cardsHtml = todos
    .map((t) => {
      const base = t.baseline_metrics || {};
      let liveStatus = "";
      let improved = false;
      if (t.metric_key === "reviews") {
        const baseNeg = base.negative_count ?? 9;
        const basePass = base.pass_renewal_rate ?? 27.5;
        improved =
          d.reviews.negative_count < baseNeg &&
          d.reviews.negative_count <= 2 &&
          d.funnel.pass_renewal_rate >= basePass;
        liveStatus = `最新实时：差评 ${d.reviews.negative_count} 条 · 评分 ${d.reviews.rating} · 周卡续费 ${d.funnel.pass_renewal_rate}%`;
      } else if (t.metric_key === "marketing") {
        const netRoi = d.marketing.net_roi ?? 1.5;
        const breakEven = d.marketing.break_even_roi ?? 1.65;
        improved = netRoi >= 1.0 && d.marketing.ad_roi >= breakEven && d.marketing.ad_ctr >= 3.0;
        liveStatus = `最新实时：CTR ${d.marketing.ad_ctr}% · GMV ROI ${d.marketing.ad_roi} · 净ROI ${netRoi}`;
      } else {
        const baseRev = base.revenue ?? d.funnel.revenue;
        const baseNeg = base.negative_count ?? d.reviews.negative_count;
        improved = d.funnel.revenue > baseRev && d.reviews.negative_count <= baseNeg;
        liveStatus = `最新实时：7日营收 ¥${d.funnel.revenue.toLocaleString()} · 净毛利 ¥${(d.funnel.net_profit || 0).toLocaleString()}`;
      }

      const targetView = t.target_widget === "marketing" ? "marketing" : t.target_widget === "ingredients" ? "ingredients" : "funnel_reviews";

      return `
        <div class="todo-card">
          <div style="min-width:0;flex:1;">
            <div style="display:flex;align-items:center;gap:8px;margin-bottom:4px;flex-wrap:wrap;">
              <strong style="font-size:14.5px;">${escapeHtml(t.title)}</strong>
              <span class="tag-pill ${improved ? "green" : "amber"}">${improved ? "复合指标已达标" : "基线锁定 · 追踪中"}</span>
            </div>
            <p style="font-size:13px;color:var(--text-secondary);line-height:1.55;">${escapeHtml(t.summary)}</p>
            <div class="todo-card-meta">
              <span class="tag-pill blue">${escapeHtml(t.baseline_label)}</span>
              <span class="tag-pill ${improved ? "green" : "red"}">${escapeHtml(liveStatus)}</span>
              <span style="color:var(--text-muted);align-self:center;">复核周期 ${t.review_horizon_days || 7} 天 · 固定于 ${escapeHtml(t.created_at)}</span>
            </div>
          </div>
          <div class="todo-actions">
            <button class="secondary-btn" data-open-target="${targetView}">查看关联模块</button>
            <button class="kill-btn" data-resolve-todo="${escapeHtml(t.id)}">标记已解决</button>
          </div>
        </div>
      `;
    })
    .join("");

  container.innerHTML = `<div class="todo-grid">${cardsHtml}</div>`;

  container.querySelectorAll("[data-open-target]").forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.openTarget));
  });
  container.querySelectorAll("[data-resolve-todo]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      state.snapshot = await apiPost("/api/todos/resolve", { todo_id: btn.dataset.resolveTodo });
      syncChromeUI();
      renderTodosView();
      showToast("已解决并移除该追踪 Todo");
    });
  });
}

function renderMemoryView() {
  const container = document.getElementById("memory-view-content");
  if (!container || !state.snapshot) return;

  const memories = state.snapshot.memories || [];
  const enabledCount = memories.filter((m) => m.enabled).length;
  const policy = state.snapshot.memory_policy || {
    block_stale_metrics: true,
    block_fault_write: true,
    isolate_new_session: true,
  };
  const historyList = state.snapshot.chat_history || [];
  const shortTurns = Math.floor((state.history || []).length / 2);

  const memRowsHtml = memories
    .map(
      (m) => `
      <div class="memory-item-row ${m.enabled ? "" : "disabled"}">
        <div class="memory-item-body">
          <div class="memory-item-meta">
            <span class="tag-pill ${m.enabled ? "green" : "blue"}">${escapeHtml(m.category)}</span>
            <span style="font-size:11px;color:var(--text-muted);">${escapeHtml(m.source || "系统沉淀")} · 更新于 ${escapeHtml(m.updated_at || "近期")}</span>
          </div>
          <div class="memory-item-text">${escapeHtml(m.content)}</div>
        </div>
        <div class="memory-item-actions">
          <label class="switch-toggle" style="font-size:11.5px;">
            <input type="checkbox" data-mem-toggle="${escapeHtml(m.id)}" ${m.enabled ? "checked" : ""} />
            <span>${m.enabled ? "已注入" : "已停用"}</span>
          </label>
          <button type="button" class="memory-del-btn" data-mem-del="${escapeHtml(m.id)}" title="删除此记忆">删除</button>
        </div>
      </div>
    `
    )
    .join("");

  const histCardsHtml = historyList
    .map(
      (h) => `
      <div class="history-card">
        <div class="history-card-head">
          <strong style="font-size:13px;color:var(--text-primary);">${escapeHtml(h.title)}</strong>
          <div style="display:flex;align-items:center;gap:6px;">
            <span class="tag-pill ${h.is_preset ? "blue" : "green"}">${escapeHtml(h.data_version_label || "历史快照")}</span>
            <span style="font-size:11px;color:var(--text-muted);">${escapeHtml(h.created_at || "")}</span>
          </div>
        </div>
        <div class="history-readonly-bar">
          只读历史快照 · 记忆防污染约束：回看历史不覆盖实时经营数据，新诊断将自动隔离本条历史数值。
        </div>
        <div class="history-q">主理人问：${escapeHtml(h.user_query)}</div>
        <div class="history-a">AI 结论：${escapeHtml(h.reply_summary)}</div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-top:8px;flex-wrap:wrap;gap:6px;">
          <span style="font-size:11px;color:var(--text-muted);">曾调用工具：${escapeHtml((h.tools_used || []).join(" · ") || "基础漏斗")}</span>
          <button type="button" class="secondary-btn" data-reask-hist="${escapeHtml(h.user_query)}" style="padding:4px 10px;font-size:11.5px;">用最新数据重新排查 →</button>
        </div>
      </div>
    `
    )
    .join("");

  container.innerHTML = `
    <div class="memory-tier-grid">
      <div class="memory-tier-card">
        <div class="memory-tier-title">
          <span>① 短期工作记忆（会话内）</span>
          <span class="tag-pill blue">当前 ${shortTurns} 轮</span>
        </div>
        <div class="memory-tier-desc">
          用于衔接多轮连续追问与代词指代（如“查那批牛油果”）；点击「回到首页」或切换独立诊断话题时自动清空隔离，防止旧问题串台。
        </div>
      </div>
      <div class="memory-tier-card">
        <div class="memory-tier-title">
          <span>② 长期门店记忆（跨会话）</span>
          <span class="tag-pill green">${enabledCount} / ${memories.length} 条启用</span>
        </div>
        <div class="memory-tier-desc">
          只沉淀老板稳定的经营原则、常用冷链货源、原料消耗周期与口径习惯；已真实注入 DeepSeek 系统上下文，支持随时开关或手动新增。
        </div>
      </div>
      <div class="memory-tier-card guard">
        <div class="memory-tier-title">
          <span>③ 记忆禁读与防污染红线</span>
          <span class="tag-pill amber">强约束生效</span>
        </div>
        <div class="memory-tier-desc">
          实时营收、差评与库存效期<strong>严禁从记忆背诵</strong>，必须实时调工具拉库；接口 503 或缺数轮次严禁写入长期记忆，杜绝脏数据污染。
        </div>
      </div>
    </div>

    <div class="grid-2" style="margin-bottom:16px;align-items:start;">
      <div class="ev-card">
        <div class="ev-card-head" style="margin-bottom:10px;">
          <div class="ev-card-title">长期门店记忆库（透明可控 · 实时影响 AI 推理）</div>
          <span class="tag-pill green">实时注入 DeepSeek</span>
        </div>
        <div class="form-row" style="margin-bottom:12px;">
          <div>
            <div class="kpi-label">记忆分类</div>
            <select id="new-mem-cat" class="mac-input" style="width:108px;">
              <option value="经营原则">经营原则</option>
              <option value="货源偏好">货源偏好</option>
              <option value="消耗周期">消耗周期</option>
              <option value="运力经验">运力经验</option>
              <option value="口径习惯">口径习惯</option>
            </select>
          </div>
          <div style="flex:1;min-width:180px;">
            <div class="kpi-label">教 AI 记住一条新的门店习惯或原则</div>
            <input id="new-mem-text" class="mac-input" style="width:100%;" placeholder="如：周末午市备货量通常比工作日少 25%，勿过度补货" />
          </div>
          <button type="button" id="add-mem-btn" class="accent-btn">写入长期记忆</button>
        </div>
        ${memRowsHtml || '<p style="font-size:12.5px;color:var(--text-muted);">暂无长期记忆，可在上方手动添加。</p>'}
      </div>

      <div class="ev-card">
        <div class="ev-card-head" style="margin-bottom:10px;">
          <div class="ev-card-title">记忆读取与写入约束策略（何时读 / 何时不读）</div>
          <span class="tag-pill amber">防幻觉护栏</span>
        </div>
        <div class="policy-row">
          <div>
            <strong>禁止从历史记忆读取实时财务与库存数值</strong>
            <span>营收、净 ROI、差评条数与效期小时数必须每轮实时调工具拉库，data_version 变更即失效旧结论。</span>
          </div>
          <label class="switch-toggle">
            <input type="checkbox" data-policy-key="block_stale_metrics" ${policy.block_stale_metrics ? "checked" : ""} />
          </label>
        </div>
        <div class="policy-row">
          <div>
            <strong>故障（503）与样本不足轮次禁止写入记忆</strong>
            <span>防止接口超时或残缺推理结果沉淀为脏记忆，污染后续正常经营诊断。</span>
          </div>
          <label class="switch-toggle">
            <input type="checkbox" data-policy-key="block_fault_write" ${policy.block_fault_write ? "checked" : ""} />
          </label>
        </div>
        <div class="policy-row">
          <div>
            <strong>切换独立诊断或回首页自动隔离短期上下文</strong>
            <span>避免上一轮讨论的「牛油果品控问题」串台干扰新一轮的「千川投流」或「暴雨天」排查。</span>
          </div>
          <label class="switch-toggle">
            <input type="checkbox" data-policy-key="isolate_new_session" ${policy.isolate_new_session ? "checked" : ""} />
          </label>
        </div>
      </div>
    </div>

    <div class="ev-card">
      <div class="ev-card-head" style="margin-bottom:10px;">
        <div class="ev-card-title">历史诊断记录（只读归档快照 · 共 ${historyList.length} 条）</div>
        <span class="tag-pill blue">自动保存有效诊断 · 仅作回溯参考</span>
      </div>
      ${histCardsHtml || '<p style="font-size:12.5px;color:var(--text-muted);">暂无历史诊断记录。</p>'}
    </div>
  `;

  container.querySelector("#add-mem-btn").addEventListener("click", async () => {
    const cat = container.querySelector("#new-mem-cat").value;
    const text = container.querySelector("#new-mem-text").value.trim();
    if (!text) {
      showToast("请先输入希望 AI 记住的门店偏好或原则");
      return;
    }
    state.snapshot = await apiPost("/api/memory/add", { category: cat, content: text });
    syncChromeUI();
    renderMemoryView();
    showToast(`已写入长期记忆【${cat}】，后续诊断将自动遵循`);
  });

  container.querySelectorAll("[data-mem-toggle]").forEach((cb) => {
    cb.addEventListener("change", async () => {
      state.snapshot = await apiPost("/api/memory/toggle", { id: cb.dataset.memToggle, enabled: cb.checked });
      syncChromeUI();
      renderMemoryView();
      showToast(cb.checked ? "已启用该条长期记忆注入" : "已暂停该条长期记忆注入");
    });
  });

  container.querySelectorAll("[data-mem-del]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      state.snapshot = await apiPost("/api/memory/delete", { id: btn.dataset.memDel });
      syncChromeUI();
      renderMemoryView();
      showToast("已删除该条长期记忆");
    });
  });

  container.querySelectorAll("[data-policy-key]").forEach((cb) => {
    cb.addEventListener("change", async () => {
      state.snapshot = await apiPost("/api/memory/policy", { key: cb.dataset.policyKey, value: cb.checked });
      showToast("已更新 AI 记忆防污染约束策略");
    });
  });

  container.querySelectorAll("[data-reask-hist]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const q = btn.dataset.reaskHist;
      resetToHomeHero();
      sendMessage(q);
    });
  });
}

// --- Manual Pages ---
function renderIngredientsPage() {
  const snap = state.snapshot;
  const list = snap.data.ingredients || [];
  const abnormalList = list.filter((b) => b.status !== "normal");
  const totalWaste = list.reduce((sum, b) => sum + Number(b.estimated_waste_cost || 0), 0);
  const abnormalSuppliers = [...new Set(abnormalList.map((b) => b.supplier).filter(Boolean))];

  const rows = list
    .map((b) => {
      const cls = b.status === "expired" ? "red" : b.status === "expiring" ? "amber" : "green";
      const txt = b.status === "expired" ? `已超时 ${Math.abs(b.remaining_hours)}h` : b.status === "expiring" ? `临期 ${b.remaining_hours}h` : `新鲜 ${b.remaining_hours}h`;
      const waste = Number(b.estimated_waste_cost || 0);
      const restock = b.restock_order || null;
      const restockBadge = restock
        ? `<br/><span class="restock-ordered-tag">已补货 ${restock.boxes}箱 · ${escapeHtml(restock.eta)}</span>`
        : "";
      return `
        <tr class="${b.status !== "normal" ? "row-alert" : ""}">
          <td><strong>${escapeHtml(b.name)}</strong><br/><span style="color:var(--text-muted);font-size:11.5px;">${escapeHtml(b.batch_id)}</span></td>
          <td><strong>${escapeHtml(b.supplier || "未登记供应商")}</strong><br/><span style="color:var(--text-muted);font-size:11.5px;">${escapeHtml(b.storage_zone || "冷藏区")}</span></td>
          <td>${escapeHtml(b.opened_at)}<br/><span style="color:var(--text-muted);font-size:11.5px;">${escapeHtml(b.opened_by || "早班员工")}</span></td>
          <td>${b.shelf_life_hours} 小时</td>
          <td><span class="tag-pill ${cls}">${txt}</span>${restockBadge}</td>
          <td>${escapeHtml((b.linked_skus || []).join("、"))}${waste > 0 ? `<br/><span style="color:var(--red);font-size:11px;">预估报损 ¥${waste}</span>` : ""}</td>
          <td>
            <div class="ing-action-group">
              <button class="secondary-btn manual-replace-btn" data-bid="${escapeHtml(b.batch_id)}">换新开盒</button>
              <button class="restock-btn manual-restock-btn" data-bid="${escapeHtml(b.batch_id)}" title="标记当前批次耗尽并打开 AI 智能采买比价">耗尽补货</button>
            </div>
          </td>
        </tr>
      `;
    })
    .join("");

  document.getElementById("manual-ingredients-content").innerHTML = `
    <div class="kpi-grid" style="margin-bottom:16px;">
      <div class="kpi-box">
        <div class="kpi-label">在用原料批次</div>
        <div class="kpi-val">${list.length} 批</div>
        <div class="kpi-delta flat">实时覆盖主食与加购饮品</div>
      </div>
      <div class="kpi-box ${abnormalList.length > 0 ? "hot" : ""}">
        <div class="kpi-label">超时 / 临期预警</div>
        <div class="kpi-val">${abnormalList.length} 批</div>
        <div class="kpi-delta ${abnormalList.length > 0 ? "down" : "up"}">${abnormalList.length > 0 ? "需立即下架换新" : "全部新鲜可用"}</div>
      </div>
      <div class="kpi-box">
        <div class="kpi-label">异常预估损耗成本</div>
        <div class="kpi-val">¥${totalWaste.toLocaleString()}</div>
        <div class="kpi-delta ${totalWaste > 0 ? "down" : "up"}">${totalWaste > 0 ? "直接挤压单店毛利" : "损耗受控"}</div>
      </div>
      <div class="kpi-box ${abnormalSuppliers.length > 0 ? "hot" : ""}">
        <div class="kpi-label">异常集中进货商</div>
        <div class="kpi-val" style="font-size:14.5px;line-height:1.35;">${escapeHtml(abnormalSuppliers.join(" / ") || "暂无异常货源")}</div>
        <div class="kpi-delta flat">支持按批次追溯换供</div>
      </div>
    </div>

    <div class="ev-card allow-overflow" style="margin-bottom:16px;">
      <div class="ai-entry-head">
        <div class="ev-card-title">开店前登记新开盒食材（记录批次与供应商）</div>
        <div class="ai-entry-dropdown-wrap" id="ai-entry-dropdown-wrap">
          <button type="button" class="ai-entry-trigger" id="ai-entry-trigger-btn">
            ${ICONS.sparkles}
            <span>AI 快捷录入</span>
            ${ICONS.chevronDown}
          </button>
          <div class="ai-entry-menu hidden" id="ai-entry-menu">
            <button type="button" class="ai-entry-menu-item" data-ai-entry-mode="photo">
              <span class="ai-entry-menu-icon">${ICONS.camera}</span>
              <span class="ai-entry-menu-text">
                <strong>拍照识别录入（OCR + 时间戳）</strong>
                <span>拍摄原料标签，AI 自动提取文字并叠加当前系统时间入账</span>
              </span>
            </button>
            <button type="button" class="ai-entry-menu-item" data-ai-entry-mode="voice">
              <span class="ai-entry-menu-icon">${ICONS.mic}</span>
              <span class="ai-entry-menu-text">
                <strong>语音口述录入（AI 语音转台账）</strong>
                <span>直接口述开盒食材、供应商与温区，AI 自动结构化填表</span>
              </span>
            </button>
            <button type="button" class="ai-entry-menu-item" data-ai-entry-mode="text">
              <span class="ai-entry-menu-icon">${ICONS.keyboard}</span>
              <span class="ai-entry-menu-text">
                <strong>手动文本录入</strong>
                <span>聚焦下方表单手工填写批次与供应商信息</span>
              </span>
            </button>
          </div>
        </div>
      </div>
      <div class="form-row">
        <div>
          <div class="kpi-label">食材名称</div>
          <input id="new-ing-name" class="mac-input" placeholder="如：赣南鲜切橙肉" />
        </div>
        <div>
          <div class="kpi-label">进货供应商</div>
          <input id="new-ing-supplier" class="mac-input" value="鲜丰果蔬基地" style="width:130px;" />
        </div>
        <div>
          <div class="kpi-label">存放温区</div>
          <input id="new-ing-zone" class="mac-input" value="冷藏 2-4℃" style="width:110px;" />
        </div>
        <div>
          <div class="kpi-label">保质期 (h)</div>
          <input id="new-ing-life" type="number" class="mac-input" value="24" style="width:82px;" />
        </div>
        <div>
          <div class="kpi-label">剩余效期 (h)</div>
          <input id="new-ing-rem" type="number" class="mac-input" value="24" style="width:86px;" />
        </div>
        <div>
          <div class="kpi-label">关联菜品</div>
          <input id="new-ing-sku" class="mac-input" value="鲜橙烟熏鸭胸谷物碗" />
        </div>
        <button id="add-ing-btn" class="accent-btn">记录开盒批次</button>
      </div>
    </div>
    <div class="ev-card">
      <table class="clean-table">
        <thead><tr><th>食材 / 批次号</th><th>进货供应商 & 温区</th><th>开盒时间 / 经办</th><th>保质期</th><th>当前状态</th><th>关联菜品 & 损耗</th><th>处置</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>
  `;

  document.getElementById("add-ing-btn").addEventListener("click", async () => {
    state.snapshot = await apiPost("/api/ingredient/add", {
      name: document.getElementById("new-ing-name").value.trim() || "水波蛋原液",
      supplier: document.getElementById("new-ing-supplier").value.trim() || "绿源冷链农批",
      storage_zone: document.getElementById("new-ing-zone").value.trim() || "冷藏 2-4℃",
      shelf_life_hours: Number(document.getElementById("new-ing-life").value || 24),
      remaining_hours: Number(document.getElementById("new-ing-rem").value ?? 24),
      linked_skus: [document.getElementById("new-ing-sku").value.trim() || "招牌轻食碗"],
    });
    syncChromeUI();
    renderIngredientsPage();
    showToast("已登记新开盒食材批次与供应商信息");
  });

  document.querySelectorAll(".manual-replace-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      state.snapshot = await apiPost("/api/ingredient/replace", { batch_id: btn.dataset.bid });
      syncChromeUI();
      renderIngredientsPage();
      showToast("已更换新批次并重置效期");
    });
  });

  document.querySelectorAll(".manual-restock-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      openProcurementModal(btn.dataset.bid);
    });
  });

  const entryTrigger = document.getElementById("ai-entry-trigger-btn");
  const entryMenu = document.getElementById("ai-entry-menu");
  if (entryTrigger && entryMenu) {
    entryTrigger.addEventListener("click", (e) => {
      e.stopPropagation();
      entryMenu.classList.toggle("hidden");
    });
    entryMenu.querySelectorAll("[data-ai-entry-mode]").forEach((item) => {
      item.addEventListener("click", () => {
        entryMenu.classList.add("hidden");
        const mode = item.dataset.aiEntryMode;
        if (mode === "text") {
          const inp = document.getElementById("new-ing-name");
          if (inp) {
            inp.focus();
            showToast("已切换至手动文本录入，请填写食材信息后点击「记录开盒批次」");
          }
        } else {
          openAiEntryModal(mode);
        }
      });
    });
  }
}

function getNowTimestampLabel() {
  const now = new Date();
  const mm = String(now.getMonth() + 1).padStart(2, "0");
  const dd = String(now.getDate()).padStart(2, "0");
  const hh = String(now.getHours()).padStart(2, "0");
  const mi = String(now.getMinutes()).padStart(2, "0");
  return `${mm}-${dd} ${hh}:${mi}`;
}

function openAiEntryModal(mode) {
  const overlay = document.getElementById("ai-entry-modal-overlay");
  const titleEl = document.getElementById("ai-entry-modal-title");
  const subEl = document.getElementById("ai-entry-modal-sub");
  const bodyEl = document.getElementById("ai-entry-modal-body");
  if (!overlay || !bodyEl) return;

  const isPhoto = mode === "photo";
  const presets = isPhoto
    ? [
        {
          id: "p1",
          label: "拍摄：智利哈斯牛油果原箱标签",
          rawText: "【包装文字提取】品名：智利哈斯牛油果泥（净重2kg）｜供货商：沪鲜直采冷链｜储存条件：冷藏 2-4℃｜开盒保质期：24h",
          name: "哈斯牛油果泥（新箱）",
          supplier: "沪鲜直采冷链",
          zone: "冷藏 2-4℃",
          life: 24,
          sku: "招牌牛油果鸡胸轻食碗",
        },
        {
          id: "p2",
          label: "拍摄：正大低温慢煮鸡胸肉贴纸",
          rawText: "【包装文字提取】品名：正大低温慢煮鸡胸肉｜供货商：正大冷鲜直供｜储存条件：冷藏 0-4℃｜开袋保质期：36h",
          name: "低温慢煮鸡胸肉（新拆）",
          supplier: "正大冷鲜直供",
          zone: "冷藏 0-4℃",
          life: 36,
          sku: "招牌牛油果鸡胸轻食碗",
        },
      ]
    : [
        {
          id: "v1",
          label: "口述示例 1：早班开盒羽衣甘蓝",
          rawText: "“刚开了两箱有机羽衣甘蓝，绿谷有机农场今早送的，放进保鲜风幕柜了，保质期 48 小时，全线沙拉碗都在用。”",
          name: "有机羽衣甘蓝（早班新开）",
          supplier: "绿谷有机农场",
          zone: "保鲜风幕柜",
          life: 48,
          sku: "全线沙拉碗",
        },
        {
          id: "v2",
          label: "口述示例 2：午市前补开三文鱼丁",
          rawText: "“现在刚开一盒挪威三文鱼丁，挪威极地水产直供，放在 0-2 度冰鲜台，保质期 24 小时，用来做炙烤三文鱼藜麦碗。”",
          name: "挪威三文鱼丁（午市新开）",
          supplier: "挪威极地水产",
          zone: "冰鲜 0-2℃",
          life: 24,
          sku: "炙烤三文鱼藜麦碗",
        },
      ];

  let activeIdx = 0;

  const renderBody = () => {
    const p = presets[activeIdx];
    const nowStamp = getNowTimestampLabel();
    titleEl.textContent = isPhoto ? "拍照识别录入 · AI OCR + 系统时间戳（轻仿真演示）" : "语音口述录入 · AI 语音转台账（轻仿真演示）";
    subEl.textContent = isPhoto
      ? "模拟拍摄食材包装标签：AI 提取文字信息 + 自动叠加系统当前时间，5 秒完成开盒建档。"
      : "模拟后厨忙碌时直接语音口述：AI 自动识别食材、供应商、温区与当前时间，结构化写入台账。";

    bodyEl.innerHTML = `
      <div class="ai-preset-grid">
        ${presets
          .map(
            (pr, i) => `
          <button type="button" class="ai-preset-card ${i === activeIdx ? "active" : ""}" data-ai-preset="${i}">
            <strong>${escapeHtml(pr.label)}</strong>
            <span>点击模拟${isPhoto ? "拍照识别" : "语音输入"}并解析字段</span>
          </button>
        `
          )
          .join("")}
      </div>

      <div class="parse-steps">
        <div>1. ${isPhoto ? "视觉模型提取包装文字" : "语音转写口述原话"}：${escapeHtml(p.rawText)}</div>
        <div>2. 自动获取系统当前时间：<strong>${escapeHtml(nowStamp)}</strong>（自动写入开盒时间戳）</div>
        <div>3. 已结构化映射以下字段（支持人工微调后一键入账）：</div>
      </div>

      <div class="ai-extract-preview">
        <div class="ai-extract-field">
          <label>食材名称</label>
          <input id="ai-ex-name" class="mac-input" value="${escapeHtml(p.name)}" />
        </div>
        <div class="ai-extract-field">
          <label>进货供应商</label>
          <input id="ai-ex-sup" class="mac-input" value="${escapeHtml(p.supplier)}" />
        </div>
        <div class="ai-extract-field">
          <label>存放温区</label>
          <input id="ai-ex-zone" class="mac-input" value="${escapeHtml(p.zone)}" />
        </div>
        <div class="ai-extract-field">
          <label>保质期 (h)</label>
          <input id="ai-ex-life" type="number" class="mac-input" value="${p.life}" />
        </div>
        <div class="ai-extract-field">
          <label>系统自动时间戳</label>
          <input id="ai-ex-time" class="mac-input" value="${escapeHtml(nowStamp)} (AI 自动获取)" readonly />
        </div>
        <div class="ai-extract-field">
          <label>关联菜品</label>
          <input id="ai-ex-sku" class="mac-input" value="${escapeHtml(p.sku)}" />
        </div>
      </div>

      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:4px;">
        <button type="button" class="secondary-btn" id="ai-ex-cancel">取消</button>
        <button type="button" class="accent-btn" id="ai-ex-confirm">确认并一键入账</button>
      </div>
    `;

    bodyEl.querySelectorAll("[data-ai-preset]").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeIdx = Number(btn.dataset.aiPreset);
        renderBody();
      });
    });
    bodyEl.querySelector("#ai-ex-cancel").addEventListener("click", closeAiEntryModal);
    bodyEl.querySelector("#ai-ex-confirm").addEventListener("click", async () => {
      const lifeVal = Number(bodyEl.querySelector("#ai-ex-life").value || 24);
      state.snapshot = await apiPost("/api/ingredient/add", {
        name: bodyEl.querySelector("#ai-ex-name").value.trim() || p.name,
        supplier: bodyEl.querySelector("#ai-ex-sup").value.trim() || p.supplier,
        storage_zone: bodyEl.querySelector("#ai-ex-zone").value.trim() || p.zone,
        opened_by: isPhoto ? "AI 拍照 OCR 自动建档" : "AI 语音口述自动建档",
        opened_at: `${getNowTimestampLabel()} · AI 识别`,
        shelf_life_hours: lifeVal,
        remaining_hours: lifeVal,
        linked_skus: [bodyEl.querySelector("#ai-ex-sku").value.trim() || p.sku],
      });
      closeAiEntryModal();
      syncChromeUI();
      renderIngredientsPage();
      showToast(`已通过「${isPhoto ? "拍照识别" : "语音口述"}」叠加当前时间完成开盒入账`);
    });
  };

  renderBody();
  overlay.classList.remove("hidden");
}

function closeAiEntryModal() {
  const overlay = document.getElementById("ai-entry-modal-overlay");
  if (overlay) overlay.classList.add("hidden");
}

function buildProcurementOptions(batch) {
  const name = batch.name || "核心生鲜原料";
  const baseSupplier = batch.supplier || "绿源冷链农批";
  let cycleDays = 2.5;
  let recBoxes = 2;
  let basePrice = 136;
  if (/牛油果/.test(name)) {
    cycleDays = 2.2;
    recBoxes = 2;
    basePrice = 148;
  } else if (/鸡胸/.test(name)) {
    cycleDays = 2.0;
    recBoxes = 3;
    basePrice = 118;
  } else if (/三文鱼/.test(name)) {
    cycleDays = 1.8;
    recBoxes = 2;
    basePrice = 245;
  } else if (/羽衣甘蓝|橙/.test(name)) {
    cycleDays = 3.0;
    recBoxes = 2;
    basePrice = 76;
  }
  const sponsoredPrice = Math.round(basePrice * 0.92);
  const marketPrice = Math.round(basePrice * 1.04);
  return {
    cycleDays,
    recBoxes,
    quotes: [
      {
        id: "sponsored",
        supplier: `沪鲜直采 · 品牌冷链精选`,
        unitPrice: sponsoredPrice,
        eta: "明早 06:30 冷链直达",
        freshness: "4.95 分 · 坏果包赔",
        spec: "5kg/箱 · 0-4℃ 锁鲜直发",
        isSponsored: true,
        tagText: "平台优选推荐位",
      },
      {
        id: "current",
        supplier: baseSupplier,
        unitPrice: basePrice,
        eta: "明早 07:30 常规配送",
        freshness: "4.65 分 · 原合作供货商",
        spec: "5kg/箱 · 历史常购规格",
        isSponsored: false,
        tagText: "原直供商",
      },
      {
        id: "wholesale",
        supplier: "江杨农批同城集配",
        unitPrice: marketPrice,
        eta: "明日 09:00 城配车队",
        freshness: "4.50 分 · 起订门槛低",
        spec: "5kg/箱 · 现货直出",
        isSponsored: false,
        tagText: "同城比价",
      },
    ],
  };
}

function openProcurementModal(batchId) {
  const list = state.snapshot?.data?.ingredients || [];
  const batch = list.find((b) => b.batch_id === batchId);
  if (!batch) return;

  const overlay = document.getElementById("procurement-modal-overlay");
  const body = document.getElementById("procurement-modal-body");
  const model = buildProcurementOptions(batch);
  let selectedId = "sponsored";
  let qty = model.recBoxes;

  const renderModal = () => {
    const picked = model.quotes.find((q) => q.id === selectedId) || model.quotes[0];
    const totalCost = Math.round(picked.unitPrice * qty * 10) / 10;
    const savedVsCurrent = Math.max(0, Math.round((model.quotes[1].unitPrice - picked.unitPrice) * qty));

    body.innerHTML = `
      <div class="proc-cycle-card">
        <div class="proc-cycle-title">AI 周期消耗预测 · ${escapeHtml(batch.name)}（${escapeHtml(batch.batch_id)}）</div>
        <div class="proc-cycle-desc">
          系统通过近 4 周开盒台账学习到：本店该品类平均每 <strong>${model.cycleDays} 天</strong>消耗 1 批；结合未来 48 小时午市备餐峰值，推荐本次补货 <strong>${model.recBoxes} 箱</strong>，防断货且避免二次报损。
        </div>
      </div>

      <div class="proc-qty-row">
        <span><strong>补货数量</strong>（关联菜品：${escapeHtml((batch.linked_skus || []).join("、"))}）</span>
        <div class="qty-stepper">
          <button type="button" class="qty-step-btn" id="proc-qty-minus">−</button>
          <strong id="proc-qty-val">${qty} 箱</strong>
          <button type="button" class="qty-step-btn" id="proc-qty-plus">+</button>
        </div>
      </div>

      <div class="proc-supplier-list">
        ${model.quotes
          .map(
            (q) => `
          <div class="proc-supplier-card ${q.id === selectedId ? "selected" : ""}" data-qid="${q.id}">
            <div class="proc-supplier-meta">
              <div class="proc-supplier-head">
                <span>${escapeHtml(q.supplier)}</span>
                ${
                  q.isSponsored
                    ? `<span class="proc-sponsored-tag">${escapeHtml(q.tagText)}</span>`
                    : `<span class="tag-pill blue">${escapeHtml(q.tagText)}</span>`
                }
              </div>
              <div class="proc-supplier-sub">${escapeHtml(q.eta)} · ${escapeHtml(q.freshness)} · ${escapeHtml(q.spec)}</div>
            </div>
            <div class="proc-price-col">
              <div class="proc-price-main">¥${q.unitPrice}</div>
              <div class="proc-price-sub">每箱含冷链</div>
            </div>
          </div>
        `
          )
          .join("")}
      </div>

      <div class="proc-footer">
        <div>
          <div style="font-size:12px;color:var(--text-secondary);">预计进货总额（${qty} 箱 × ¥${picked.unitPrice}）</div>
          <div style="font-size:17px;font-weight:700;color:var(--text-primary);">
            ¥${totalCost.toLocaleString()}
            ${savedVsCurrent > 0 ? `<span style="font-size:11.5px;color:var(--accent);font-weight:600;margin-left:6px;">比原直供省 ¥${savedVsCurrent}</span>` : ""}
          </div>
        </div>
        <div style="display:flex;gap:8px;">
          <button type="button" class="secondary-btn" id="proc-cancel-btn">暂不下单</button>
          <button type="button" class="accent-btn" id="proc-confirm-btn">一键下单进货</button>
        </div>
      </div>
    `;

    body.querySelector("#proc-qty-minus").addEventListener("click", () => {
      if (qty > 1) {
        qty -= 1;
        renderModal();
      }
    });
    body.querySelector("#proc-qty-plus").addEventListener("click", () => {
      if (qty < 10) {
        qty += 1;
        renderModal();
      }
    });
    body.querySelectorAll(".proc-supplier-card").forEach((card) => {
      card.addEventListener("click", () => {
        selectedId = card.dataset.qid;
        renderModal();
      });
    });
    body.querySelector("#proc-cancel-btn").addEventListener("click", closeProcurementModal);
    body.querySelector("#proc-confirm-btn").addEventListener("click", async () => {
      state.snapshot = await apiPost("/api/ingredient/reorder", {
        batch_id: batch.batch_id,
        supplier_name: picked.supplier,
        boxes: qty,
        unit_price: picked.unitPrice,
        eta: picked.eta,
        is_sponsored: picked.isSponsored,
      });
      closeProcurementModal();
      syncChromeUI();
      renderIngredientsPage();
      showToast(`已向「${picked.supplier}」一键下单补货 ${qty} 箱（¥${totalCost}），${picked.eta}`);
    });
  };

  renderModal();
  overlay.classList.remove("hidden");
}

function closeProcurementModal() {
  const overlay = document.getElementById("procurement-modal-overlay");
  if (overlay) overlay.classList.add("hidden");
}

function openImportModal(defaultPlatform) {
  const overlay = document.getElementById("import-modal-overlay");
  const body = document.getElementById("import-modal-body");
  if (!overlay || !body) return;
  const targetPlat = ["meituan", "eleme", "jd"].includes(defaultPlatform) ? defaultPlatform : "meituan";
  const sources = state.snapshot?.data?.channel_sources || {};
  const platLabels = { meituan: "美团外卖", eleme: "饿了么", jd: "京东外卖" };

  const renderModal = (plat, isParsing, parseStageText) => {
    const src = sources[plat] || {};
    const defaultNames = {
      meituan: "美团商家版_近30天经营明细_1206.csv",
      eleme: "饿了么商家后台_近30天账单_1206.csv",
      jd: "京东外卖商家版_近30天经营明细_1206.csv",
    };
    const sampleName = defaultNames[plat] || src.default_file_name || `${plat}_30d.csv`;
    body.innerHTML = `
      <div>
        <div class="kpi-label" style="margin-bottom:6px;">选择待上传 / 更新的外卖平台</div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button type="button" class="filter-pill ${plat === "meituan" ? "active" : ""}" data-imp-plat="meituan">美团外卖</button>
          <button type="button" class="filter-pill ${plat === "eleme" ? "active" : ""}" data-imp-plat="eleme">饿了么</button>
          <button type="button" class="filter-pill ${plat === "jd" ? "active" : ""}" data-imp-plat="jd">京东外卖</button>
        </div>
      </div>

      <div class="upload-dropzone">
        <div style="font-size:12.5px;font-weight:600;">选择本人门店近 30 天导出的 CSV / Excel 经营报表</div>
        <div style="font-size:11.5px;color:var(--text-secondary);">支持美团、饿了么与京东外卖「近30天账单与评价导出」，仅在当前访客会话内存中解析合并并刷新更新时间。</div>
        <input id="imp-file-input" type="file" accept=".csv,.xlsx,.xls,.json" class="mac-input" style="font-size:12px;" />
        <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:4px;">
          <span style="font-size:11.5px;color:var(--text-muted);">演示快捷更新样本：<code>${escapeHtml(sampleName)}</code></span>
          <button type="button" id="imp-use-sample-btn" class="accent-btn" ${isParsing ? "disabled" : ""}>${isParsing ? "AI 正在解析中..." : "上传并 AI 解析更新"}</button>
        </div>
      </div>

      ${
        isParsing
          ? `<div class="parse-steps">
               <div>● Step 1/3：识别平台表头与日期口径（${escapeHtml(parseStageText)}）</div>
               <div>● Step 2/3：AI 对齐订单、净毛利与退单损耗字段</div>
               <div>● Step 3/3：刷新上传时间戳（重置为 0 天前）并合并至经营口碑看板</div>
             </div>`
          : ""
      }
    `;

    body.querySelectorAll("[data-imp-plat]").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (!isParsing) renderModal(btn.dataset.impPlat, false, "");
      });
    });

    const startImport = async (chosenFileName) => {
      renderModal(plat, true, chosenFileName);
      await new Promise((r) => setTimeout(r, 520));
      state.snapshot = await apiPost("/api/channels/import", {
        platform: plat,
        file_name: chosenFileName,
      });
      closeImportModal();
      syncChromeUI();
      renderFunnelReviewsPage();
      checkStaleBanner();
      showToast(`已通过 AI 解析「${chosenFileName}」并更新合并 ${platLabels[plat] || plat} 数据`);
    };

    const fileInput = body.querySelector("#imp-file-input");
    fileInput.addEventListener("change", () => {
      const fObj = fileInput.files && fileInput.files[0];
      if (fObj) startImport(fObj.name);
    });

    body.querySelector("#imp-use-sample-btn").addEventListener("click", () => {
      const fObj = fileInput.files && fileInput.files[0];
      startImport(fObj ? fObj.name : sampleName);
    });
  };

  renderModal(targetPlat, false, "");
  overlay.classList.remove("hidden");
}

function closeImportModal() {
  const overlay = document.getElementById("import-modal-overlay");
  if (overlay) overlay.classList.add("hidden");
}

function renderFunnelReviewsPage() {
  const f = state.snapshot.data.funnel;
  const r = state.snapshot.data.reviews;
  const sources = state.snapshot.data.channel_sources || {};
  const mt = sources.meituan || {};
  const el = sources.eleme || {};
  const jd = sources.jd || {};
  const anyExtEnabled = Boolean(mt.enabled || el.enabled || jd.enabled);
  const revPct = pctDiff(f.revenue, f.prev_revenue);
  const netPct = pctDiff(f.net_profit, f.prev_net_profit);
  const newPct = pctDiff(f.new_customer_orders, f.prev_new_customer_orders);
  const repPp = ppDiff(f.repeat_rate, f.prev_repeat_rate);
  const passPp = ppDiff(f.pass_renewal_rate, f.prev_pass_renewal_rate);

  const buildExtCardHtml = (key, fullName, src) => {
    const days = Number(src.days_since_upload ?? 0);
    const uploadedAt = src.last_uploaded_at || src.imported_at || "12-03 14:20";
    let cardWarnCls = "";
    let freshnessBadge = `<span class="freshness-pill fresh">${days === 0 ? "刚刚更新" : `${days} 天前 · 正常`}</span>`;
    let updateLabel = "更新数据";
    if (days >= 30) {
      cardWarnCls = "warn-red";
      freshnessBadge = `<span class="freshness-pill red">超 30 天（${days}天前）· 急需更新</span>`;
      updateLabel = "立即更新";
    } else if (days > 14) {
      cardWarnCls = "warn-amber";
      freshnessBadge = `<span class="freshness-pill amber">超 14 天（${days}天前）· 提醒更新</span>`;
      updateLabel = "去更新";
    }

    return `
      <div class="source-card ${src.enabled ? "active" : ""} ${cardWarnCls}">
        <div class="source-card-top">
          <label class="switch-toggle">
            <input type="checkbox" data-ext-toggle="${key}" ${src.enabled ? "checked" : ""} />
            <span>${escapeHtml(fullName)}</span>
          </label>
          <span class="tag-pill ${src.enabled ? "green" : "blue"}">${src.enabled ? "已合并" : "未勾选"}</span>
        </div>
        <div class="source-freshness">
          <span>上次上传：<strong>${escapeHtml(uploadedAt)}</strong></span>
          <div style="display:flex;align-items:center;gap:6px;">
            ${freshnessBadge}
            <button type="button" class="source-update-link" data-open-import="${key}">${updateLabel}</button>
          </div>
        </div>
      </div>
    `;
  };

  const chEntries = Object.values(f.channels || {});
  const chHtml = chEntries
    .map((ch) => {
      const chRevPct = pctDiff(ch.revenue, ch.prev_revenue);
      const chRepPp = ppDiff(ch.repeat_rate, ch.prev_repeat_rate);
      return `
        <div class="batch-row-card" style="margin-bottom:8px;">
          <div class="batch-row-info">
            <div class="batch-row-top">
              <strong>${escapeHtml(ch.label)}</strong>
              <span class="tag-pill ${chRevPct <= -10 ? "red" : "green"}">营收 ${chRevPct >= 0 ? "+" : ""}${chRevPct}%</span>
            </div>
            <div class="batch-row-sub">
              近7天 ¥${ch.revenue.toLocaleString()}（上期 ¥${ch.prev_revenue.toLocaleString()}）· 订单 ${ch.orders} 单（前 ${ch.prev_orders}）· 复购 ${ch.repeat_rate}%（${chRepPp >= 0 ? "+" : ""}${chRepPp}pp）
            </div>
          </div>
        </div>
      `;
    })
    .join("");

  const complianceHint = `<div style="font-size:11.5px;color:var(--text-muted);margin-top:8px;line-height:1.5;">
         提示：平台间竞对数据默认隔离，当前默认仅统计<strong>纯抖音原生数据</strong>；美团 / 饿了么 / 京东外卖已预置自主上传的近 30 天报表，勾选上方任意开关即可叠加合并，超 14 天黄标 / 超 30 天红标会高亮提醒及时重传更新。
       </div>`;

  const skuRows = f.skus
    .map((s) => {
      const pct = pctDiff(s.orders, s.prev_orders);
      return `
        <tr class="${pct <= -20 ? "row-alert" : ""}">
          <td><strong>${escapeHtml(s.name)}</strong><br/><span style="color:var(--text-muted);font-size:11px;">${escapeHtml(s.category)}</span></td>
          <td>¥${s.unit_price}</td>
          <td>${s.margin_pct ?? 60}%</td>
          <td>${s.orders} (前${s.prev_orders})</td>
          <td><span class="tag-pill ${pct <= -15 ? "red" : "green"}">${pct >= 0 ? "+" : ""}${pct}%</span></td>
          <td>${s.avg_rating ?? 4.8} 分</td>
        </tr>
      `;
    })
    .join("");

  const filterMode = state.reviewFilter || "all";
  const filteredReviews = (r.items || []).filter((item) => {
    if (filterMode === "negative") return Number(item.rating) <= 3;
    if (filterMode === "positive") return Number(item.rating) >= 4;
    return true;
  });

  const reviewsHtml = filteredReviews
    .map((i) => {
      const isNeg = Number(i.rating) <= 3;
      const hasReply = Boolean(i.merchant_reply);
      const traceCta =
        isNeg && (i.linked_batch_id || (i.keywords || []).some((k) => /牛油果|鸡胸|酸味|氧化|批次/.test(k)))
          ? `<button type="button" class="review-trace-link" data-jump-view="ingredients" onclick="event.stopPropagation()">去品控台账查${i.linked_batch_id ? "批次 " + escapeHtml(i.linked_batch_id) : "开盒供应商"} →</button>`
          : "";
      const replyBubble = hasReply
        ? `
          <div class="merchant-reply-bubble">
            <div class="merchant-reply-meta">
              <span>商家已回复 · ${escapeHtml(i.reply_source || "主理人回复")}</span>
              <span>${escapeHtml(i.replied_at || "")}</span>
            </div>
            <div>${escapeHtml(i.merchant_reply)}</div>
          </div>
        `
        : "";
      return `
        <div class="review-item clickable" data-open-review="${escapeHtml(i.id)}" title="点击查看评价与订单详情并回复">
          <div class="review-meta">
            <span><strong>${escapeHtml(i.customer_name || "顾客")}</strong> · ${escapeHtml(i.sku)} · ${escapeHtml(i.channel)} · ${renderStarsSvg(i.rating)}</span>
            <span>${escapeHtml(i.date)}</span>
          </div>
          <div>${escapeHtml(i.text)}</div>
          ${replyBubble}
          <div class="review-card-foot">
            <div class="review-card-foot-left">
              <span class="review-order-mini">订单 ${escapeHtml(i.order_id || "")}</span>
              ${traceCta}
            </div>
            <button type="button" class="review-reply-btn ${hasReply ? "replied" : ""}" data-open-review-btn="${escapeHtml(i.id)}">
              ${hasReply ? `${ICONS.check}<span>已回复 · 编辑</span>` : `${ICONS.messageSquare}<span>回复</span>`}
            </button>
          </div>
        </div>
      `;
    })
    .join("");

  document.getElementById("manual-funnel-content").innerHTML = `
    <div class="source-bar-card">
      <div class="source-bar-head">
        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
          <span class="ev-card-title">数据口径与多平台自主上传开关</span>
          <span class="tag-pill ${anyExtEnabled ? "blue" : "green"}" id="active-scope-badge">${escapeHtml(f.active_scope_label || "纯抖音原生数据（团购 + 随心团）")}</span>
        </div>
        <button type="button" id="open-import-modal-btn" class="accent-btn">+ 上传 / 更新外部近 30 天报表（AI解析）</button>
      </div>
      <div class="source-cards-grid">
        <div class="source-card active">
          <div class="source-card-top">
            <span style="font-size:12.5px;font-weight:600;">抖音本地生活</span>
            <span class="tag-pill green">原生实时</span>
          </div>
          <div class="source-freshness">
            <span>直连同步 · 默认必选</span>
            <span class="freshness-pill fresh">实时有效</span>
          </div>
        </div>
        ${buildExtCardHtml("meituan", "美团外卖", mt)}
        ${buildExtCardHtml("eleme", "饿了么", el)}
        ${buildExtCardHtml("jd", "京东外卖", jd)}
      </div>
    </div>

    <div class="kpi-grid cols-6" style="margin-bottom:16px;">
      <div class="kpi-box ${state.justMergedChannels ? "kpi-pulse-flash" : ""}"><div class="kpi-label">7日总营收</div><div class="kpi-val">¥${f.revenue.toLocaleString()}</div><div class="kpi-delta ${revPct <= -10 ? "down" : "flat"}">环比 ${revPct}%</div></div>
      <div class="kpi-box ${state.justMergedChannels ? "kpi-pulse-flash" : ""}"><div class="kpi-label">估算净毛利</div><div class="kpi-val">¥${(f.net_profit || 0).toLocaleString()}</div><div class="kpi-delta ${netPct <= -15 ? "down" : "flat"}">毛利率 ${f.gross_margin_pct}% (${netPct}%)</div></div>
      <div class="kpi-box ${state.justMergedChannels ? "kpi-pulse-flash" : ""}"><div class="kpi-label">新客首单</div><div class="kpi-val">${f.new_customer_orders} 单</div><div class="kpi-delta ${newPct <= -15 ? "down" : "flat"}">环比 ${newPct}%</div></div>
      <div class="kpi-box ${state.justMergedChannels ? "kpi-pulse-flash" : ""}"><div class="kpi-label">老客复购率</div><div class="kpi-val">${f.repeat_rate}%</div><div class="kpi-delta ${repPp <= -8 ? "down" : "flat"}">${repPp >= 0 ? "+" : ""}${repPp}pp</div></div>
      <div class="kpi-box ${state.justMergedChannels ? "kpi-pulse-flash" : ""}"><div class="kpi-label">周卡/月卡续费</div><div class="kpi-val">${f.pass_renewal_rate}%</div><div class="kpi-delta ${passPp <= -10 ? "down" : "flat"}">${passPp >= 0 ? "+" : ""}${passPp}pp</div></div>
      <div class="kpi-box ${state.justMergedChannels ? "kpi-pulse-flash" : ""}"><div class="kpi-label">综合评分</div><div class="kpi-val">${r.rating} 分</div><div class="kpi-delta ${r.negative_count >= 5 ? "down" : "flat"}">近7天差评 ${r.negative_count} 条</div></div>
    </div>

    <div class="grid-2" style="margin-bottom:16px;">
      <div class="ev-card">
        <div class="ev-card-title" style="margin-bottom:10px;">近 7 日营业额对比走势（随平台开关实时重算）</div>
        ${buildTrendSvg(f.daily_trend)}
      </div>
      <div class="ev-card">
        <div class="ev-card-title" style="margin-bottom:10px;">分平台与渠道营收对照（${escapeHtml(f.active_scope_label || "纯抖音")}）</div>
        ${chHtml}
        ${complianceHint}
        <div class="funnel-rows" style="margin-top:12px;">
          <div class="funnel-row"><span>曝光 → 进店</span><div class="bar-track"><div class="bar-fill" style="width:${f.visit_rate}%"></div></div><span>${f.visit_rate}% (前${f.prev_visit_rate}%)</span></div>
          <div class="funnel-row"><span>进店 → 下单</span><div class="bar-track"><div class="bar-fill" style="width:${f.order_conversion_rate}%"></div></div><span>${f.order_conversion_rate}% (前${f.prev_order_conversion_rate}%)</span></div>
          <div class="funnel-row"><span>套餐周卡核销</span><div class="bar-track"><div class="bar-fill" style="width:${f.bundle_redemption_rate}%"></div></div><span>${f.bundle_redemption_rate}% (前${f.prev_bundle_redemption_rate}%)</span></div>
        </div>
      </div>
    </div>

    <div class="grid-2">
      <div class="ev-card">
        <div class="ev-card-title" style="margin-bottom:10px;">核心单品与周卡/月卡动销（7 款在售）</div>
        <table class="clean-table">
          <thead><tr><th>商品/卡项</th><th>单价</th><th>毛利率</th><th>近7天单量</th><th>环比</th><th>口碑</th></tr></thead>
          <tbody>${skuRows}</tbody>
        </table>
      </div>
      <div class="ev-card">
        <div class="ev-card-head" style="margin-bottom:10px;">
          <div class="ev-card-title">顾客评价明细（${r.rating} 分 · 差评 ${r.negative_count} 条）</div>
          <div class="filter-pills-row">
            <button class="filter-pill ${filterMode === "all" ? "active" : ""}" data-rev-filter="all">全部</button>
            <button class="filter-pill ${filterMode === "negative" ? "active" : ""}" data-rev-filter="negative">仅看差评</button>
            <button class="filter-pill ${filterMode === "positive" ? "active" : ""}" data-rev-filter="positive">仅看好评</button>
          </div>
        </div>
        ${reviewsHtml || '<p style="font-size:12.5px;color:var(--text-muted);">当前筛选下暂无评价。</p>'}
      </div>
    </div>
  `;

  const root = document.getElementById("manual-funnel-content");
  bindChartTooltips(root);
  root.querySelector("#open-import-modal-btn").addEventListener("click", () => {
    const staleFirst = Number(jd.days_since_upload ?? 0) >= 30 ? "jd" : Number(el.days_since_upload ?? 0) > 14 ? "eleme" : "meituan";
    openImportModal(staleFirst);
  });
  root.querySelectorAll("[data-open-import]").forEach((btn) => {
    btn.addEventListener("click", () => openImportModal(btn.dataset.openImport));
  });
  root.querySelectorAll("[data-ext-toggle]").forEach((cb) => {
    cb.addEventListener("change", async () => {
      const plat = cb.dataset.extToggle;
      state.snapshot = await apiPost("/api/channels/toggle", {
        platform: plat,
        enabled: cb.checked,
      });
      state.justMergedChannels = true;
      syncChromeUI();
      renderFunnelReviewsPage();
      setTimeout(() => {
        state.justMergedChannels = false;
      }, 1000);
      checkStaleBanner();
      const label = { meituan: "美团外卖", eleme: "饿了么", jd: "京东外卖" }[plat] || plat;
      showToast(cb.checked ? `已将「${label}」数据合并至当前经营视图` : `已取消合并「${label}」，还原为当前勾选口径`);
    });
  });
  root.querySelectorAll("[data-rev-filter]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.reviewFilter = btn.dataset.revFilter;
      renderFunnelReviewsPage();
    });
  });
  root.querySelectorAll("[data-jump-view]").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      switchView(btn.dataset.jumpView);
    });
  });
  root.querySelectorAll("[data-open-review]").forEach((card) => {
    card.addEventListener("click", () => openReviewReplyModal(card.dataset.openReview));
  });
  root.querySelectorAll("[data-open-review-btn]").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      openReviewReplyModal(btn.dataset.openReviewBtn);
    });
  });
}

function closeReviewReplyModal() {
  const overlay = document.getElementById("review-reply-modal-overlay");
  if (overlay) overlay.classList.add("hidden");
}

function openReviewReplyModal(reviewId) {
  const revItems = state.snapshot?.data?.reviews?.items || [];
  const allItems = state.snapshot?.data?.reviews?.all_items || [];
  const item = revItems.find((r) => r.id === reviewId) || allItems.find((r) => r.id === reviewId);
  if (!item) return;

  const overlay = document.getElementById("review-reply-modal-overlay");
  const titleEl = document.getElementById("rev-modal-title");
  const subEl = document.getElementById("rev-modal-sub");
  const bodyEl = document.getElementById("rev-modal-body");
  if (!overlay || !bodyEl) return;

  const ingredients = state.snapshot?.data?.ingredients || [];
  let linkedBatch = null;
  if (item.linked_batch_id) {
    linkedBatch = ingredients.find((b) => b.batch_id === item.linked_batch_id) || null;
  } else if (Number(item.rating) <= 3) {
    linkedBatch = ingredients.find((b) => (/牛油果/.test(item.text) && /牛油果/.test(b.name)) || (/鸡胸/.test(item.text) && /鸡胸/.test(b.name))) || null;
  }

  let aiDraft = null;
  let aiLoading = false;
  let draftInputText = item.merchant_reply || "";
  let editedFromAi = false;

  titleEl.textContent = `评价详情与智能回复 · ${item.customer_name || "顾客"}`;
  subEl.textContent = `${item.channel} · 订单号 ${item.order_id || ""} · 评价时间 ${item.date}`;

  const renderModal = () => {
    const custInitial = (item.customer_name || "顾").slice(0, 1);
    const itemsChips = (item.order_items || [item.sku])
      .map((it) => `<span class="rev-item-chip">${escapeHtml(it)}</span>`)
      .join("");

    let kitchenHtml = "";
    if (linkedBatch) {
      const isAbn = linkedBatch.status !== "normal";
      const stTxt =
        linkedBatch.status === "expired"
          ? `已超时 ${Math.abs(linkedBatch.remaining_hours)}h`
          : linkedBatch.status === "expiring"
          ? `临期仅剩 ${linkedBatch.remaining_hours}h`
          : `已换新 · 新鲜剩余 ${linkedBatch.remaining_hours}h`;
      kitchenHtml = `
        <div class="rev-kitchen-link-bar ${isAbn ? "" : "ok"}">
          <strong>店内品控关联核查：</strong>${escapeHtml(linkedBatch.name)}（${escapeHtml(linkedBatch.batch_id)} · 供应商：${escapeHtml(linkedBatch.supplier || "冷链直供")}）当前状态：<strong>${stTxt}</strong>
        </div>
      `;
    }

    let aiBoxHtml = "";
    if (aiDraft) {
      const basisChips = (aiDraft.grounded_basis || [])
        .map((b) => `<span class="rev-ai-basis-chip">${escapeHtml(b)}</span>`)
        .join("");
      aiBoxHtml = `
        <div class="rev-ai-draft-box">
          <div class="rev-ai-draft-head">
            <span>${ICONS.sparkles} AI 拟写有理有据回复（请主理人核验后再发出）</span>
            <span class="tag-pill blue">${aiDraft.mode_used === "deepseek_api" ? "DeepSeek 实时生成" : "本地动态引擎"}</span>
          </div>
          ${basisChips ? `<div class="rev-ai-basis-row">${basisChips}</div>` : ""}
          <div class="rev-ai-draft-text">${escapeHtml(aiDraft.draft_text)}</div>
          <div class="rev-ai-draft-actions">
            <button type="button" class="danger-ghost-btn" id="rev-ai-cancel-btn">取消</button>
            <button type="button" class="secondary-btn" id="rev-ai-edit-btn">编辑</button>
            <button type="button" class="accent-btn" id="rev-ai-send-direct-btn">直接回复</button>
          </div>
        </div>
      `;
    }

    bodyEl.innerHTML = `
      <div class="rev-order-panel">
        <div class="rev-order-head">
          <div class="rev-customer-lockup">
            <span class="rev-cust-avatar">${escapeHtml(custInitial)}</span>
            <div>
              <div style="font-size:13px;font-weight:650;color:var(--text-primary);">
                ${escapeHtml(item.customer_name || "门店顾客")}
                <span class="tag-pill blue" style="margin-left:6px;font-size:10.5px;">${escapeHtml(item.customer_tier || "复购顾客")}</span>
              </div>
              <div style="font-size:11.2px;color:var(--text-muted);margin-top:2px;">
                订单号：<strong>${escapeHtml(item.order_id || "")}</strong> · ${escapeHtml(item.fulfill_mode || "外卖配送")} · 实付 <strong>¥${Number(item.order_amount || 39).toFixed(1)}</strong>
              </div>
            </div>
          </div>
          <div>${renderStarsSvg(item.rating)}</div>
        </div>
        <div style="font-size:11.2px;color:var(--text-muted);">下单商品明细：</div>
        <div class="rev-order-items-row">${itemsChips}</div>
        ${kitchenHtml}
      </div>

      <div class="rag-chunk-quote" style="border-left-color:${Number(item.rating) <= 3 ? "var(--red)" : "var(--accent)"};">
        <div style="font-size:11px;color:var(--text-muted);margin-bottom:4px;">顾客评价原文（${escapeHtml(item.date)}）</div>
        <div>${escapeHtml(item.text)}</div>
      </div>

      ${aiBoxHtml}

      <div class="rev-composer-wrap">
        <div style="font-size:12px;font-weight:600;color:var(--text-primary);">
          商家回复内容 ${editedFromAi ? '<span class="tag-pill blue" style="margin-left:6px;font-size:10.5px;">已载入 AI 草稿 · 可自由修改</span>' : ""}
        </div>
        <textarea id="rev-reply-input" class="rev-reply-textarea" placeholder="在此输入回复内容，或点击下方「AI 智能拟写」，结合订单与后厨实况生成有理有据的回复草稿…">${escapeHtml(draftInputText)}</textarea>
        <div class="rev-composer-actions">
          <button type="button" class="ai-compose-btn" id="rev-ai-draft-btn" ${aiLoading ? "disabled" : ""}>
            ${ICONS.sparkles}
            <span>${aiLoading ? "AI 正在结合订单与后厨实况拟写…" : "AI 智能拟写回复"}</span>
          </button>
          <div style="display:flex;gap:8px;">
            <button type="button" class="secondary-btn" id="rev-modal-cancel-btn">关闭</button>
            <button type="button" class="accent-btn" id="rev-send-reply-btn">确认发送回复</button>
          </div>
        </div>
      </div>
    `;

    const inputEl = bodyEl.querySelector("#rev-reply-input");
    if (inputEl) {
      inputEl.addEventListener("input", () => {
        draftInputText = inputEl.value;
      });
    }

    bodyEl.querySelector("#rev-modal-cancel-btn").addEventListener("click", closeReviewReplyModal);

    bodyEl.querySelector("#rev-ai-draft-btn").addEventListener("click", async () => {
      aiLoading = true;
      renderModal();
      try {
        aiDraft = await apiPost("/api/reviews/ai-reply", { review_id: item.id });
      } catch (err) {
        showToast(`AI 拟写失败：${err.message || "请重试"}`);
      } finally {
        aiLoading = false;
        renderModal();
      }
    });

    const cancelDraftBtn = bodyEl.querySelector("#rev-ai-cancel-btn");
    if (cancelDraftBtn) {
      cancelDraftBtn.addEventListener("click", () => {
        aiDraft = null;
        renderModal();
        showToast("已删除该条 AI 回复草稿");
      });
    }

    const editDraftBtn = bodyEl.querySelector("#rev-ai-edit-btn");
    if (editDraftBtn) {
      editDraftBtn.addEventListener("click", () => {
        draftInputText = aiDraft?.draft_text || "";
        editedFromAi = true;
        aiDraft = null;
        renderModal();
        const box = bodyEl.querySelector("#rev-reply-input");
        if (box) {
          box.focus();
          box.setSelectionRange(box.value.length, box.value.length);
        }
        showToast("已将 AI 草稿载入输入框，编辑满意后点击「确认发送回复」");
      });
    }

    const sendDirectBtn = bodyEl.querySelector("#rev-ai-send-direct-btn");
    if (sendDirectBtn) {
      sendDirectBtn.addEventListener("click", async () => {
        const textToSend = (aiDraft?.draft_text || "").trim();
        if (!textToSend) return;
        state.snapshot = await apiPost("/api/reviews/reply", {
          review_id: item.id,
          reply_text: textToSend,
          reply_source: "AI 拟写·主理人确认直发",
        });
        closeReviewReplyModal();
        syncChromeUI();
        renderFunnelReviewsPage();
        showToast(`已确认并发送对「${item.customer_name || "顾客"}」的评价回复`);
      });
    }

    bodyEl.querySelector("#rev-send-reply-btn").addEventListener("click", async () => {
      const textToSend = (draftInputText || "").trim();
      if (!textToSend) {
        showToast("请先输入回复内容，或点击「AI 智能拟写回复」生成草稿");
        return;
      }
      state.snapshot = await apiPost("/api/reviews/reply", {
        review_id: item.id,
        reply_text: textToSend,
        reply_source: editedFromAi ? "AI 拟写·主理人编辑" : "主理人手工回复",
      });
      closeReviewReplyModal();
      syncChromeUI();
      renderFunnelReviewsPage();
      showToast(`已发送对「${item.customer_name || "顾客"}」的评价回复`);
    });
  };

  renderModal();
  overlay.classList.remove("hidden");
}

function computeFilteredBenchmark(baseBench, filters) {
  const b = baseBench || {};
  const f = filters || { category: "salad", radius: "500m", price_band: "30_45", period: "7d_all" };
  const isDefault = f.category === "salad" && f.radius === "500m" && f.price_band === "30_45" && f.period === "7d_all";

  const catMeta = {
    salad: { label: "轻食沙拉（同细分）", poolMult: 1.0, priceDelta: 0, ctrDelta: 0, visitDelta: 0, repDelta: 0 },
    healthy_meal: { label: "健康简餐 / 能量碗", poolMult: 1.6, priceDelta: -1.6, ctrDelta: 0.2, visitDelta: 0.4, repDelta: -1.1 },
    all_catering: { label: "全餐饮大盘", poolMult: 3.4, priceDelta: -5.2, ctrDelta: 0.4, visitDelta: 1.1, repDelta: -2.8 },
  }[f.category] || { label: "轻食沙拉（同细分）", poolMult: 1.0, priceDelta: 0, ctrDelta: 0, visitDelta: 0, repDelta: 0 };

  const radMeta = {
    "500m": { label: "500米核心圈", poolMult: 1.0, priceDelta: 0, ctrDelta: 0 },
    "1000m": { label: "1000米写字楼圈", poolMult: 1.9, priceDelta: -0.6, ctrDelta: -0.1 },
    "3000m": { label: "3公里商圈", poolMult: 3.6, priceDelta: -1.8, ctrDelta: -0.2 },
  }[f.radius] || { label: "500米核心圈", poolMult: 1.0, priceDelta: 0, ctrDelta: 0 };

  const bandMeta = {
    "30_45": { label: "¥30-45 同价位", poolMult: 1.0, priceDelta: 0, lowShareDelta: 0 },
    "20_35": { label: "¥20-35 性价比", poolMult: 1.15, priceDelta: -5.2, lowShareDelta: 18 },
    all_price: { label: "全客单价带", poolMult: 1.45, priceDelta: -1.2, lowShareDelta: 6 },
  }[f.price_band] || { label: "¥30-45 同价位", poolMult: 1.0, priceDelta: 0, lowShareDelta: 0 };

  const perMeta = {
    "7d_all": { label: "近7天 · 全天", visitDelta: 0, ctrDelta: 0, wowDelta: 0 },
    "7d_lunch": { label: "近7天 · 午市高峰", visitDelta: 1.5, ctrDelta: 0.35, wowDelta: 1.1 },
    "30d_all": { label: "近30天 · 全天", visitDelta: 0.3, ctrDelta: 0.1, wowDelta: 0.8 },
  }[f.period] || { label: "近7天 · 全天", visitDelta: 0, ctrDelta: 0, wowDelta: 0 };

  const basePool = b.sample_pool_size || 18;
  const poolSize = isDefault
    ? basePool
    : Math.max(12, Math.round(basePool * catMeta.poolMult * radMeta.poolMult * bandMeta.poolMult));

  const clampNum = (v, d = 1) => Number(v.toFixed(d));
  const avgPrice = isDefault ? (b.avg_bundle_price ?? 38.6) : clampNum(Math.max(22, (b.avg_bundle_price ?? 38.6) + catMeta.priceDelta + radMeta.priceDelta + bandMeta.priceDelta));
  const medianPrice = isDefault ? (b.median_bundle_price ?? 38.0) : clampNum(Math.max(21, (b.median_bundle_price ?? 38.0) + catMeta.priceDelta + radMeta.priceDelta + bandMeta.priceDelta));
  const p25Price = isDefault ? (b.p25_bundle_price ?? 35.0) : clampNum(Math.max(18, (b.p25_bundle_price ?? 35.0) + catMeta.priceDelta + radMeta.priceDelta + bandMeta.priceDelta));
  const lowShare = isDefault ? (b.low_price_bundle_share_pct ?? 18) : Math.max(8, Math.min(88, (b.low_price_bundle_share_pct ?? 18) + bandMeta.lowShareDelta + (f.category === "all_catering" ? 12 : 0)));

  const metrics = (b.metrics || []).map((row) => {
    if (isDefault) return row;
    let avg = row.avg;
    let median = row.median;
    let top20 = row.top20;
    if (row.key === "exposure_visit_rate") {
      avg = clampNum(row.avg + catMeta.visitDelta + perMeta.visitDelta);
      median = clampNum(row.median + catMeta.visitDelta + perMeta.visitDelta);
      top20 = clampNum(row.top20 + catMeta.visitDelta + perMeta.visitDelta);
    } else if (row.key === "ad_ctr") {
      avg = clampNum(row.avg + catMeta.ctrDelta + radMeta.ctrDelta + perMeta.ctrDelta);
      median = clampNum(row.median + catMeta.ctrDelta + radMeta.ctrDelta + perMeta.ctrDelta);
      top20 = clampNum(row.top20 + catMeta.ctrDelta + perMeta.ctrDelta);
    } else if (row.key === "bundle_price") {
      avg = avgPrice;
      median = medianPrice;
      top20 = p25Price;
    } else if (row.key === "new_orders_wow") {
      avg = clampNum(row.avg + perMeta.wowDelta);
      median = clampNum(row.median + perMeta.wowDelta);
      top20 = clampNum(row.top20 + perMeta.wowDelta);
    } else if (row.key === "repeat_rate_30d") {
      avg = clampNum(row.avg + catMeta.repDelta);
      median = clampNum(row.median + catMeta.repDelta);
      top20 = clampNum(row.top20 + catMeta.repDelta);
    }

    const ratio = (b.overall_rank || 10) / Math.max(1, basePool);
    const diffFromMed = row.higher_better ? row.store_val - median : median - row.store_val;
    let rowRatio = row.rank / Math.max(1, row.pool_size);
    if (row.key === "bundle_price") {
      rowRatio = row.store_val > median + 4 ? 0.82 : row.store_val < median - 2 ? 0.25 : 0.48;
    } else if (diffFromMed >= 2) {
      rowRatio = Math.max(0.12, rowRatio - 0.12);
    } else if (diffFromMed <= -3) {
      rowRatio = Math.min(0.94, rowRatio + 0.08);
    }
    const newRank = Math.max(1, Math.min(poolSize, Math.round(rowRatio * poolSize)));
    const pctTop = Math.round((newRank / poolSize) * 100);
    const pctText =
      row.key === "bundle_price"
        ? row.store_val > median + 4
          ? `高于中位 ¥${clampNum(row.store_val - median)}`
          : "贴近中位价"
        : pctTop <= 25
        ? `Top ${pctTop}% 领先`
        : pctTop <= 55
        ? `前 ${pctTop}% 中游`
        : `后 ${Math.max(5, 100 - pctTop + 4)}% 偏弱`;

    return {
      ...row,
      avg,
      median,
      top20,
      rank: newRank,
      pool_size: poolSize,
      percentile_text: pctText,
      _baseRatio: ratio,
    };
  });

  const overallRank = isDefault
    ? b.overall_rank || 12
    : Math.max(1, Math.min(poolSize, Math.round(((b.overall_rank || 12) / Math.max(1, basePool)) * poolSize)));
  const topPct = Math.round((overallRank / poolSize) * 100);
  const overallPctLabel = isDefault
    ? b.overall_percentile_label || `第 ${overallRank} / ${poolSize} 位`
    : `第 ${overallRank} / ${poolSize} 位（${topPct <= 35 ? `Top ${topPct}%` : topPct <= 60 ? `前 ${topPct}%` : `后 ${Math.max(5, 100 - topPct + 5)}%`}）`;

  return {
    poolSize,
    overallRank,
    overallPctLabel,
    avgPrice,
    medianPrice,
    p25Price,
    lowShare,
    sliceLabel: `${catMeta.label} · ${radMeta.label} · ${bandMeta.label} · ${perMeta.label}`,
    privacyNote: b.privacy_note || "脱敏聚合大盘 · 仅展示同品类排名分位、平均值与中位数，严守平台数据隐私边界",
    metrics,
  };
}

function renderMarketingPage() {
  const d = state.snapshot.data;
  const m = d.marketing;
  const bench = computeFilteredBenchmark(d.market_benchmark, state.benchmarkFilters);
  const f = state.benchmarkFilters;
  const campaigns = m.campaigns || [];
  const coupons = m.coupons || [];
  const kols = m.kols || [];

  const ctrPct = pctDiff(m.ad_ctr, m.prev_ad_ctr);
  const netRoi = m.net_roi ?? 1.5;

  const campRows = campaigns
    .map(
      (c) => `
      <tr class="${c.net_roi < 1.0 ? "row-alert" : ""}">
        <td><strong>${escapeHtml(c.name)}</strong></td>
        <td>${escapeHtml(c.channel)}</td>
        <td>¥${c.daily_budget}/日 · ¥${c.spend_7d}</td>
        <td>${c.ctr}%</td>
        <td>${c.gmv_roi} / <strong style="color:${c.net_roi < 1.0 ? "var(--red)" : "var(--accent)"};">${c.net_roi}</strong></td>
        <td>${c.creative_age_days} 天</td>
        <td><span class="tag-pill ${c.net_roi < 1.0 ? "red" : "green"}">${escapeHtml(c.status)}</span></td>
      </tr>
    `
    )
    .join("");

  const couponRows = coupons
    .map(
      (cp) => `<tr><td><strong>${escapeHtml(cp.name)}</strong><br/><span style="color:var(--text-muted);font-size:11px;">${escapeHtml(cp.threshold)}</span></td><td>${cp.issued} 张</td><td>${cp.redeemed} 张</td><td><strong>${cp.redemption_rate}%</strong></td></tr>`
    )
    .join("");

  const kolRows = kols
    .map(
      (k) => `<tr><td><strong>${escapeHtml(k.name)}</strong><br/><span style="color:var(--text-muted);font-size:11px;">${escapeHtml(k.tier)}</span></td><td>¥${k.fee}</td><td>${k.orders} 单 (¥${k.gmv})</td><td><span class="tag-pill blue">${escapeHtml(k.status)}</span></td></tr>`
    )
    .join("");

  const filterGroups = [
    {
      dim: "category",
      label: "对标品类",
      options: [
        { id: "salad", text: "轻食沙拉（同细分）" },
        { id: "healthy_meal", text: "健康简餐 / 能量碗" },
        { id: "all_catering", text: "全餐饮大盘" },
      ],
    },
    {
      dim: "radius",
      label: "商圈范围",
      options: [
        { id: "500m", text: "500米核心圈" },
        { id: "1000m", text: "1000米写字楼圈" },
        { id: "3000m", text: "3公里商圈" },
      ],
    },
    {
      dim: "price_band",
      label: "客单价带",
      options: [
        { id: "30_45", text: "¥30-45 同价位" },
        { id: "20_35", text: "¥20-35 性价比" },
        { id: "all_price", text: "全客单价带" },
      ],
    },
    {
      dim: "period",
      label: "周期时段",
      options: [
        { id: "7d_all", text: "近7天 · 全天" },
        { id: "7d_lunch", text: "近7天 · 午市高峰" },
        { id: "30d_all", text: "近30天 · 全天" },
      ],
    },
  ];

  const filterBarHtml = filterGroups
    .map(
      (g) => `
      <div class="bm-filter-row">
        <span class="bm-filter-label">${escapeHtml(g.label)}</span>
        <div class="filter-pills-row">
          ${g.options
            .map(
              (opt) =>
                `<button type="button" class="filter-pill ${f[g.dim] === opt.id ? "active" : ""}" data-bm-dim="${g.dim}" data-bm-val="${opt.id}">${escapeHtml(opt.text)}</button>`
            )
            .join("")}
        </div>
      </div>
    `
    )
    .join("");

  const benchRows = bench.metrics
    .map((row) => {
      const unitPrefix = row.unit === "¥" ? "¥" : "";
      const unitSuffix = row.unit === "%" ? "%" : "";
      const pillCls = row.status === "healthy" ? "green" : row.status === "alert" ? "amber" : "red";
      return `
        <tr class="${row.status === "lagging" ? "row-alert" : ""}">
          <td><strong>${escapeHtml(row.label)}</strong></td>
          <td><strong>${unitPrefix}${row.store_val}${unitSuffix}</strong></td>
          <td><strong>第 ${row.rank} / ${row.pool_size} 位</strong></td>
          <td>${unitPrefix}${row.avg}${unitSuffix}</td>
          <td>${unitPrefix}${row.median}${unitSuffix}</td>
          <td>${unitPrefix}${row.top20}${unitSuffix}</td>
          <td><span class="tag-pill ${pillCls}">${escapeHtml(row.percentile_text)}</span></td>
        </tr>
      `;
    })
    .join("");

  document.getElementById("manual-marketing-content").innerHTML = `
    <div class="kpi-grid" style="margin-bottom:16px;">
      <div class="kpi-box"><div class="kpi-label">7日广告总消耗</div><div class="kpi-val">¥${m.ad_spend.toLocaleString()}</div><div class="kpi-delta flat">上期 ¥${m.prev_ad_spend.toLocaleString()}</div></div>
      <div class="kpi-box ${ctrPct <= -25 ? "hot" : ""}"><div class="kpi-label">综合点击率 CTR</div><div class="kpi-val">${m.ad_ctr}%</div><div class="kpi-delta ${ctrPct <= -20 ? "down" : "flat"}">环比 ${ctrPct}%</div></div>
      <div class="kpi-box ${netRoi < 1.0 ? "hot" : ""}"><div class="kpi-label">GMV ROI / 净ROI</div><div class="kpi-val">${m.ad_roi} / ${netRoi}</div><div class="kpi-delta ${netRoi < 1.0 ? "down" : "flat"}">保本线 GMV ROI ${m.break_even_roi ?? 1.65}</div></div>
      <div class="kpi-box"><div class="kpi-label">券核销 & 达人单量</div><div class="kpi-val">${m.coupon_redemption_rate}% · ${m.kol_orders}单</div><div class="kpi-delta flat">${escapeHtml(m.ad_status)}</div></div>
    </div>

    <div class="ev-card" style="margin-bottom:16px;">
      <div class="ev-card-head">
        <div class="ev-card-title">本店千川 / 本地推 / 随心团在投计划明细</div>
        <span style="font-size:11.5px;color:var(--text-muted);">${escapeHtml(m.festival_note || "")}</span>
      </div>
      <table class="clean-table">
        <thead><tr><th>计划名称</th><th>渠道</th><th>预算 / 7日消耗</th><th>CTR</th><th>GMV ROI / 净ROI</th><th>素材天数</th><th>状态</th></tr></thead>
        <tbody>${campRows}</tbody>
      </table>
    </div>

    <div class="grid-2" style="margin-bottom:16px;">
      <div class="ev-card">
        <div class="ev-card-title" style="margin-bottom:10px;">店铺活动券核销明细</div>
        <table class="clean-table">
          <thead><tr><th>活动券</th><th>发放</th><th>核销</th><th>核销率</th></tr></thead>
          <tbody>${couponRows}</tbody>
        </table>
      </div>
      <div class="ev-card">
        <div class="ev-card-title" style="margin-bottom:10px;">本地探店达人合作明细</div>
        <table class="clean-table">
          <thead><tr><th>达人账号</th><th>坑位费</th><th>核销单量 / GMV</th><th>状态</th></tr></thead>
          <tbody>${kolRows}</tbody>
        </table>
      </div>
    </div>

    <div class="ev-card">
      <div class="ev-card-head">
        <div class="ev-card-title">同品类脱敏大盘榜单与多维对标</div>
        <span class="tag-pill blue">当前样本池 ${bench.poolSize} 家</span>
      </div>
      <div class="privacy-banner">
        <span>${escapeHtml(bench.privacyNote)}</span>
        <span><strong>当前切片：</strong>${escapeHtml(bench.sliceLabel)}</span>
      </div>
      <div class="benchmark-filters-grid">
        ${filterBarHtml}
      </div>
      <div class="kpi-grid" style="grid-template-columns:repeat(3,1fr);margin-bottom:12px;">
        <div class="kpi-box"><div class="kpi-label">本店综合排名（Rank）</div><div class="kpi-val" style="font-size:16px;">${escapeHtml(bench.overallPctLabel)}</div><div class="kpi-delta flat">仅基于同口径均值/中位数测算</div></div>
        <div class="kpi-box"><div class="kpi-label">大盘主力套餐价格中位数 / 均值</div><div class="kpi-val" style="font-size:16px;">中位 ¥${bench.medianPrice} · 均值 ¥${bench.avgPrice}</div><div class="kpi-delta flat">P25 低价分位 ¥${bench.p25Price}（本店 ¥39.0）</div></div>
        <div class="kpi-box"><div class="kpi-label">大盘低价引流套餐占比</div><div class="kpi-val" style="font-size:16px;">${bench.lowShare}%</div><div class="kpi-delta flat">聚合统计 · 零单店具名隐私泄露</div></div>
      </div>
      <table class="clean-table">
        <thead><tr><th>对标维度</th><th>本店表现</th><th>同品类排名 (Rank)</th><th>大盘均值</th><th>大盘中位数</th><th>Top 20% 标杆</th><th>分位判断</th></tr></thead>
        <tbody>${benchRows}</tbody>
      </table>
    </div>
  `;

  const root = document.getElementById("manual-marketing-content");
  root.querySelectorAll("[data-bm-dim]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.benchmarkFilters[btn.dataset.bmDim] = btn.dataset.bmVal;
      renderMarketingPage();
    });
  });
}

async function renderMcpPage() {
  const manifest = await apiGet("/api/mcp/manifest");
  const toolsListHtml = manifest.tools
    .map(
      (t) => `<div style="padding:8px 0;border-bottom:1px solid var(--border-hairline);"><strong><code>${escapeHtml(t.name)}</code></strong><div style="font-size:12px;color:var(--text-secondary);margin-top:2px;">${escapeHtml(t.description)}</div></div>`
    )
    .join("");

  document.getElementById("manual-mcp-content").innerHTML = `
    <div class="grid-2">
      <div class="ev-card">
        <div class="ev-card-head">
          <div class="ev-card-title">4 个标准 MCP 只读工具</div>
          <span class="tag-pill green">JSON-RPC 2.0</span>
        </div>
        ${toolsListHtml}
        <div style="margin-top:12px;">
          <div class="kpi-label">豆包 / 外部客户端 MCP 配置</div>
          <pre class="code-block">${escapeHtml(JSON.stringify(manifest.sample_client_config, null, 2))}</pre>
        </div>
      </div>

      <div class="ev-card">
        <div class="ev-card-head">
          <div class="ev-card-title">模拟「豆包」通过 MCP 实时查询</div>
          <span class="tag-pill blue">RPC 联调</span>
        </div>
        <p style="font-size:12.5px;color:var(--text-secondary);margin-bottom:12px;">向本地 MCP 网关发送真实 <code>tools/call</code> 请求，验证同一套底座服务外部 AI 客户端。</p>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px;">
          <button class="secondary-btn mcp-test-btn" data-tool="query_ingredient_ledger" data-args='{"status_filter":"abnormal"}'>问豆包：“有临期食材吗？”</button>
          <button class="secondary-btn mcp-test-btn" data-tool="query_business_funnel" data-args='{"date_range":"7d","channel":"all"}'>问豆包：“近7天营收咋样？”</button>
          <button class="secondary-btn mcp-test-btn" data-tool="query_marketing_and_competitors" data-args='{"date_range":"7d","include_competitors":true}'>问豆包：“同品类大盘中位价是多少？”</button>
        </div>
        <pre id="mcp-rpc-output" class="code-block" style="max-height:300px;">点击上方模拟提问，查看 MCP JSON-RPC 实测响应…</pre>
      </div>
    </div>
  `;

  document.querySelectorAll(".mcp-test-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const out = document.getElementById("mcp-rpc-output");
      out.textContent = "正在携带只读 Token 调用 MCP Server...";
      const res = await fetch("/api/mcp/rpc", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: "Bearer readonly_demo_token_fb001",
        },
        body: JSON.stringify({
          jsonrpc: "2.0",
          id: Date.now(),
          method: "tools/call",
          params: { name: btn.dataset.tool, arguments: JSON.parse(btn.dataset.args) },
          _client_state: buildClientState(),
        }),
      });
      const resp = await res.json();
      out.textContent = JSON.stringify(resp, null, 2);
    });
  });
}

// --- Judge Demo Slide-Over Drawer ---
function openDrawer(tab) {
  if (state.feedbackDrawerOpen) toggleFeedbackDrawer(false);
  toggleAccountPopover(false);
  state.drawerOpen = true;
  if (tab) state.drawerTab = tab;
  document.getElementById("demo-drawer-overlay").classList.remove("hidden");
  document.querySelectorAll(".drawer-tab").forEach((t) =>
    t.classList.toggle("active", t.dataset.dtab === state.drawerTab)
  );
  renderDrawerBody();
}

function closeDrawer() {
  state.drawerOpen = false;
  document.getElementById("demo-drawer-overlay").classList.add("hidden");
}

function renderDrawerBody() {
  const body = document.getElementById("drawer-body");
  const snap = state.snapshot;
  if (!snap) return;

  if (state.drawerTab === "sandbox") {
    const d = snap.data;
    body.innerHTML = `
      <div class="ev-card">
        <div class="ev-card-title" style="margin-bottom:10px;">切换预设经营剧本</div>
        <div style="display:flex;flex-direction:column;gap:8px;">
          ${snap.scenarios
            .map(
              (s) => `
              <button class="secondary-btn sb-preset-btn" data-sid="${s.id}" style="text-align:left;padding:9px 12px;${s.id === snap.scenario_id ? "border-color:var(--accent);color:var(--accent);font-weight:600;" : ""}">
                <div>${escapeHtml(s.name)}</div>
                <div style="font-size:11px;color:var(--text-muted);font-weight:400;margin-top:2px;">${escapeHtml(s.summary)}</div>
              </button>
            `
            )
            .join("")}
        </div>
      </div>

      <div class="ev-card">
        <div class="ev-card-title" style="margin-bottom:8px;">实时篡改底层指标（验证 AI 重判）</div>
        <div class="sandbox-field"><span>近7天营业额</span><input id="sb-revenue" type="number" class="mac-input" value="${d.funnel.revenue}" style="width:100px;" /></div>
        <div class="sandbox-field"><span>老客复购率 %</span><input id="sb-repeat" type="number" step="0.1" class="mac-input" value="${d.funnel.repeat_rate}" style="width:100px;" /></div>
        <div class="sandbox-field"><span>近7天差评数</span><input id="sb-neg" type="number" class="mac-input" value="${d.reviews.negative_count}" style="width:100px;" /></div>
        <div class="sandbox-field"><span>千川 CTR %</span><input id="sb-ctr" type="number" step="0.1" class="mac-input" value="${d.marketing.ad_ctr}" style="width:100px;" /></div>
        <div class="sandbox-field"><span>千川 ROI</span><input id="sb-roi" type="number" step="0.05" class="mac-input" value="${d.marketing.ad_roi}" style="width:100px;" /></div>
        <div class="sandbox-field"><span>大盘低价内卷（中位价下探 ¥32.5）</span><input id="sb-comp-promo" type="checkbox" ${d.market_benchmark?.price_war_active ? "checked" : ""} /></div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px;">
          <button id="sb-apply-btn" class="accent-btn">应用修改</button>
          <button id="sb-fix-quality-btn" class="secondary-btn">一键修复品控与差评</button>
        </div>
      </div>
    `;

    body.querySelectorAll(".sb-preset-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        state.snapshot = await apiPost("/api/scenario", { scenario_id: btn.dataset.sid });
        syncChromeUI();
        renderCurrentView();
        renderDrawerBody();
        checkStaleBanner();
        showToast("已切换剧本，点击下方「关闭并立即诊断」或「回到首页」");
      });
    });

    body.querySelector("#sb-apply-btn").addEventListener("click", async () => {
      const promoOn = body.querySelector("#sb-comp-promo").checked;
      state.snapshot = await apiPost("/api/data", {
        funnel: {
          revenue: Number(body.querySelector("#sb-revenue").value),
          repeat_rate: Number(body.querySelector("#sb-repeat").value),
        },
        reviews: { negative_count: Number(body.querySelector("#sb-neg").value) },
        marketing: {
          ad_ctr: Number(body.querySelector("#sb-ctr").value),
          ad_roi: Number(body.querySelector("#sb-roi").value),
        },
        market_price_war: {
          price_war_active: promoOn,
        },
      });
      syncChromeUI();
      renderCurrentView();
      checkStaleBanner();
      showToast("指标已更新，可点击下方「关闭并立即诊断」或「回到首页」");
    });

    body.querySelector("#sb-fix-quality-btn").addEventListener("click", async () => {
      const fixedBatches = snap.data.ingredients.map((b) => ({
        batch_id: b.batch_id,
        remaining_hours: b.shelf_life_hours,
        opened_at: "11-30 08:30 (新开盒)",
      }));
      state.snapshot = await apiPost("/api/data", {
        ingredients: fixedBatches,
        reviews: { rating: 4.85, negative_count: 1, clear_quality_reviews: true },
      });
      syncChromeUI();
      renderDrawerBody();
      checkStaleBanner();
      showToast("已修复品控批次与差评，可点击「重新诊断」观察变化");
    });
    return;
  }

  if (state.drawerTab === "trace") {
    const faults = snap.faults || { insufficient_data: false, failed_tools: [] };
    const failedSet = new Set(faults.failed_tools || []);
    const res = state.lastResponse;
    const branchHtml = res?.branch_decision
      ? `<div class="branch-callout" style="margin-bottom:10px;">
           <div class="branch-callout-title">${ICONS.branch}<span>分叉决策依据（${escapeHtml(res.branch_decision.branch_type)}）</span></div>
           <div>${escapeHtml(res.branch_decision.branch_reason)}</div>
         </div>`
      : "";
    const toolsTrace = (res?.tool_calls || [])
      .map(
        (tc) => `
        <div style="margin-bottom:10px;">
          <div style="display:flex;justify-content:space-between;font-size:12px;margin-bottom:4px;">
            <strong>${escapeHtml(tc.tool)}</strong>
            <span class="tag-pill ${tc.status === "ok" ? "green" : "red"}">${escapeHtml(tc.status)} · ${tc.latency_ms}ms</span>
          </div>
          <pre class="code-block">args: ${escapeHtml(JSON.stringify(tc.arguments, null, 2))}\n${escapeHtml(tc.error ? "error: " + tc.error : "data: " + JSON.stringify(tc.data).slice(0, 240) + "...")}</pre>
        </div>
      `
      )
      .join("");

    body.innerHTML = `
      <div class="ev-card">
        <div class="ev-card-title" style="margin-bottom:8px;">Eval 故障注入开关</div>
        <div class="sandbox-field"><span>模拟「数据不足」(缺基线)</span><input id="flt-insuff" type="checkbox" ${faults.insufficient_data ? "checked" : ""} /></div>
        <div class="sandbox-field"><span>评价工具 503 失败</span><input id="flt-rev" type="checkbox" ${failedSet.has("query_reviews_feedback") ? "checked" : ""} /></div>
        <div class="sandbox-field"><span>营销工具 503 失败</span><input id="flt-mkt" type="checkbox" ${failedSet.has("query_marketing_and_competitors") ? "checked" : ""} /></div>
        <button id="flt-save-btn" class="secondary-btn" style="margin-top:10px;">应用故障开关</button>
      </div>
      <div class="ev-card">
        <div class="ev-card-title" style="margin-bottom:8px;">最近一次分叉与工具调用轨迹</div>
        ${branchHtml}
        ${toolsTrace || '<p style="font-size:12px;color:var(--text-muted);">暂未产生对话调用记录。</p>'}
      </div>
    `;

    body.querySelector("#flt-save-btn").addEventListener("click", async () => {
      const failed = [];
      if (body.querySelector("#flt-rev").checked) failed.push("query_reviews_feedback");
      if (body.querySelector("#flt-mkt").checked) failed.push("query_marketing_and_competitors");
      state.snapshot = await apiPost("/api/data", {
        faults: {
          insufficient_data: body.querySelector("#flt-insuff").checked,
          failed_tools: failed,
        },
      });
      syncChromeUI();
      checkStaleBanner();
      showToast("已更新故障模拟状态");
    });
    return;
  }

  const isDeepSeek = state.selectedEngineMode === "deepseek";
  const hasKey = Boolean(snap.llm_status?.has_api_key);
  const keySource = snap.llm_status?.key_source || "none";
  const badgeText =
    keySource === "server_env"
      ? "环境变量已安全托管"
      : hasKey
      ? "当前会话已填 Key"
      : "待填入 Key";
  const envHint =
    keySource === "server_env"
      ? `<div class="teaching-cue-bar" style="margin-bottom:12px;"><span>Vercel / 服务端已通过环境变量安全托管 DEEPSEEK_API_KEY（源码与浏览器均不可见），可直接启用。</span></div>`
      : "";

  body.innerHTML = `
    <div class="ev-card">
      <div class="ev-card-head" style="margin-bottom:8px;">
        <div class="ev-card-title">推理引擎与 DeepSeek API Key 接入</div>
        <span class="tag-pill ${hasKey ? "green" : "amber"}">${badgeText}</span>
      </div>
      ${envHint}
      <p style="font-size:12.5px;color:var(--text-secondary);line-height:1.6;margin-bottom:10px;">
        当服务端已配置 <code>DEEPSEEK_API_KEY</code> 时默认开启 <strong>DeepSeek API</strong>（每位访客独立会话隔离），也可随时切回「本地动态引擎」对比规则推理。
      </p>
      <div style="font-size:11.5px;color:var(--text-muted);margin-bottom:12px;">
        接口地址：<code>https://api.deepseek.com/chat/completions</code> · 模型：<code>deepseek-chat</code>
      </div>
      <div style="display:flex;gap:8px;margin-bottom:12px;">
        <button class="secondary-btn m-mode-btn" data-mmode="local" style="${!isDeepSeek ? "border-color:var(--accent);color:var(--accent);font-weight:600;" : ""}">本地动态引擎</button>
        <button class="secondary-btn m-mode-btn" data-mmode="deepseek" style="${isDeepSeek ? "border-color:var(--blue);color:var(--blue);font-weight:600;" : ""}">DeepSeek API</button>
      </div>
      <div class="${isDeepSeek && keySource !== "server_env" ? "" : "hidden"}">
        <div class="kpi-label">可选：临时填入 DeepSeek API Key（仅存当前标签页内存）</div>
        <input id="ds-key-input" type="password" class="mac-input" style="width:100%;margin-bottom:12px;" placeholder="如已在 Vercel 配置环境变量可留空；否则粘贴 sk-..." />
      </div>
      <button id="ds-save-btn" class="accent-btn">保存并启用配置</button>
    </div>
  `;

  body.querySelectorAll(".m-mode-btn").forEach((b) => {
    b.addEventListener("click", () => {
      state.selectedEngineMode = b.dataset.mmode;
      renderDrawerBody();
    });
  });

  body.querySelector("#ds-save-btn").addEventListener("click", async () => {
    const kEl = body.querySelector("#ds-key-input");
    const k = kEl ? kEl.value.trim() : "";
    state.clientLlmMode = state.selectedEngineMode;
    if (k) state.clientApiKey = k;
    state.snapshot.llm_status = await apiPost("/api/settings", {
      mode: state.clientLlmMode,
      api_key: state.clientApiKey,
    });
    syncChromeUI();
    renderDrawerBody();
    showToast(`已切换至：${state.snapshot.llm_status.mode === "deepseek" ? "DeepSeek API" : "本地动态引擎"}`);
  });
}

function resetToHomeHero() {
  closeDrawer();
  state.history = [];
  state.clarificationCount = 0;
  state.lastUserPrompt = "";
  state.lastResponse = null;
  state.lastEvaluatedVersion = null;
  state.revealedWidgets = [];
  state.aiLinkedViews = new Set();
  syncSidebarAiLinks();
  document.getElementById("chat-messages").innerHTML = "";
  document.getElementById("canvas-widgets").innerHTML = "";
  switchView("assistant");
  setAssistantMode("focus");
  checkStaleBanner();
}

// --- Bind Events ---
function bindEvents() {
  document.getElementById("theme-toggle-btn").addEventListener("click", () => {
    applyTheme(state.theme === "light" ? "dark" : "light");
  });

  document.querySelectorAll(".rail-item[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.view));
  });

  document.getElementById("topbar-todo-pill").addEventListener("click", () => switchView("todos"));
  document.getElementById("engine-mini-pill").addEventListener("click", () => openDrawer("model"));
  document.getElementById("demo-drawer-btn").addEventListener("click", () => openDrawer("sandbox"));
  document.getElementById("canvas-trace-btn").addEventListener("click", () => openDrawer("trace"));
  document.getElementById("close-drawer-btn").addEventListener("click", closeDrawer);
  document.getElementById("demo-drawer-overlay").addEventListener("click", (e) => {
    if (e.target.id === "demo-drawer-overlay") closeDrawer();
  });

  document.querySelectorAll(".drawer-tab").forEach((tab) => {
    tab.addEventListener("click", () => {
      state.drawerTab = tab.dataset.dtab;
      document.querySelectorAll(".drawer-tab").forEach((t) => t.classList.toggle("active", t === tab));
      renderDrawerBody();
    });
  });

  document.getElementById("new-chat-btn").addEventListener("click", () => {
    resetToHomeHero();
    showToast("已回到首页（保留当前剧本/修改后的数据）");
  });

  document.getElementById("drawer-go-home-btn").addEventListener("click", () => {
    resetToHomeHero();
    showToast("已回到首页，可直接使用当前数据提问");
  });

  document.getElementById("drawer-rediagnose-btn").addEventListener("click", async () => {
    const prompt = state.lastUserPrompt || "近7天全渠道生意为什么变差了？帮我排查一下";
    await inFlightMutation;
    closeDrawer();
    switchView("assistant");
    state.history = [];
    state.clarificationCount = 0;
    document.getElementById("chat-messages").innerHTML = "";
    sendMessage(prompt);
  });

  document.getElementById("drawer-reset-all-btn").addEventListener("click", async () => {
    state.snapshot = await apiPost("/api/reset", { scenario_id: "scenario_a" });
    syncChromeUI();
    resetToHomeHero();
    showToast("已全部归零重置，恢复至默认剧本 A 首页");
  });

  document.querySelectorAll(".starter-pill").forEach((p) => {
    p.addEventListener("click", () => sendMessage(p.dataset.prompt));
  });

  document.getElementById("hero-alert-pill").addEventListener("click", () => {
    sendMessage("近7天全渠道生意为什么变差了？帮我排查一下");
  });

  const weatherWidget = document.getElementById("home-weather-widget");
  if (weatherWidget) {
    weatherWidget.addEventListener("click", async () => {
      const wCur = state.snapshot?.data?.weather_ops || {};
      const curRain = wCur.is_rainy !== undefined ? Boolean(wCur.is_rainy) : Boolean(wCur.had_rain_pause);
      const nextRain = !curRain;
      state.snapshot = await apiPost("/api/data", {
        weather_ops: nextRain
          ? {
              city: "上海市杨浦区",
              temp_c: 14,
              condition: "强降雨",
              is_rainy: true,
              delivery_note: "雨天路滑 · 取餐时效偏慢",
            }
          : {
              city: "上海市杨浦区",
              temp_c: 18,
              condition: "多云",
              is_rainy: false,
              delivery_note: "配送运力正常",
            },
      });
      syncChromeUI();
      showToast(nextRain ? "已切换上海市杨浦区天气演示态：14°C 强降雨" : "已切换上海市杨浦区天气演示态：18°C 多云");
    });
  }

  const todoNudgeBtn = document.getElementById("hero-todo-nudge");
  if (todoNudgeBtn) {
    todoNudgeBtn.addEventListener("click", () => switchView("todos"));
  }

  const closeImpBtn = document.getElementById("close-import-modal-btn");
  if (closeImpBtn) closeImpBtn.addEventListener("click", closeImportModal);
  const impOverlay = document.getElementById("import-modal-overlay");
  if (impOverlay) {
    impOverlay.addEventListener("click", (e) => {
      if (e.target.id === "import-modal-overlay") closeImportModal();
    });
  }

  const closeProcBtn = document.getElementById("close-procurement-modal-btn");
  if (closeProcBtn) closeProcBtn.addEventListener("click", closeProcurementModal);
  const procOverlay = document.getElementById("procurement-modal-overlay");
  if (procOverlay) {
    procOverlay.addEventListener("click", (e) => {
      if (e.target.id === "procurement-modal-overlay") closeProcurementModal();
    });
  }

  const closeRagBtn = document.getElementById("close-rag-modal-btn");
  if (closeRagBtn) closeRagBtn.addEventListener("click", closeRagModal);
  const ragOverlay = document.getElementById("rag-modal-overlay");
  if (ragOverlay) {
    ragOverlay.addEventListener("click", (e) => {
      if (e.target.id === "rag-modal-overlay") closeRagModal();
    });
  }

  const fbPullTab = document.getElementById("feedback-pull-tab");
  const closeFbBtn = document.getElementById("close-fb-drawer-btn");
  if (fbPullTab) fbPullTab.addEventListener("click", () => toggleFeedbackDrawer(true));
  if (closeFbBtn) closeFbBtn.addEventListener("click", () => toggleFeedbackDrawer(false));

  const acctBtn = document.getElementById("account-menu-btn");
  const tenantBtn = document.getElementById("brand-tenant-btn");
  if (acctBtn) {
    acctBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      const pop = document.getElementById("account-popover");
      toggleAccountPopover(pop?.classList.contains("hidden"));
    });
  }
  if (tenantBtn) {
    tenantBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      toggleAccountPopover(true);
    });
  }
  document.addEventListener("click", (e) => {
    const pop = document.getElementById("account-popover");
    if (!pop || pop.classList.contains("hidden")) return;
    if (!pop.contains(e.target) && !e.target.closest("#account-menu-btn") && !e.target.closest("#brand-tenant-btn")) {
      toggleAccountPopover(false);
    }
  });
  document.querySelectorAll("[data-set-theme]").forEach((btn) => {
    btn.addEventListener("click", () => {
      applyTheme(btn.dataset.setTheme);
      showToast(`已切换为${btn.dataset.setTheme === "light" ? "浅色" : "深色"}毛玻璃外观`);
    });
  });
  const manageBtn = document.getElementById("acct-manage-profile-btn");
  if (manageBtn) manageBtn.addEventListener("click", () => openAccountInfoModal("profile"));
  const addStoreBtn = document.getElementById("acct-add-store-btn");
  if (addStoreBtn) addStoreBtn.addEventListener("click", () => openAccountInfoModal("switch"));
  const aboutBtn = document.getElementById("acct-about-btn");
  if (aboutBtn) aboutBtn.addEventListener("click", () => openAccountInfoModal("about"));
  const logoutBtn = document.getElementById("acct-logout-btn");
  if (logoutBtn) logoutBtn.addEventListener("click", () => openAccountInfoModal("login"));

  const closeAcctModalBtn = document.getElementById("close-acct-info-modal-btn");
  if (closeAcctModalBtn) closeAcctModalBtn.addEventListener("click", closeAccountInfoModal);
  const acctOverlay = document.getElementById("account-info-modal-overlay");
  if (acctOverlay) {
    acctOverlay.addEventListener("click", (e) => {
      if (e.target.id === "account-info-modal-overlay") closeAccountInfoModal();
    });
  }

  const closeAiEntryBtn = document.getElementById("close-ai-entry-modal-btn");
  if (closeAiEntryBtn) closeAiEntryBtn.addEventListener("click", closeAiEntryModal);
  const aiEntryOverlay = document.getElementById("ai-entry-modal-overlay");
  if (aiEntryOverlay) {
    aiEntryOverlay.addEventListener("click", (e) => {
      if (e.target.id === "ai-entry-modal-overlay") closeAiEntryModal();
    });
  }

  const histToggleBtn = document.getElementById("assistant-history-toggle-btn");
  const closeHistRailBtn = document.getElementById("close-history-rail-btn");
  const histNewChatBtn = document.getElementById("hist-new-chat-btn");
  if (histToggleBtn) {
    histToggleBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      toggleHistoryRail(!state.historyRailOpen);
    });
  }
  if (closeHistRailBtn) closeHistRailBtn.addEventListener("click", () => toggleHistoryRail(false));
  if (histNewChatBtn) {
    histNewChatBtn.addEventListener("click", () => {
      toggleHistoryRail(false);
      resetToHomeHero();
      showToast("已开启全新诊断对话（隔离上一会话短期上下文）");
    });
  }
  const closeHistModalBtn = document.getElementById("close-hist-modal-btn");
  if (closeHistModalBtn) closeHistModalBtn.addEventListener("click", closeHistoryDetailModal);
  const histModalOverlay = document.getElementById("history-detail-modal-overlay");
  if (histModalOverlay) {
    histModalOverlay.addEventListener("click", (e) => {
      if (e.target.id === "history-detail-modal-overlay") closeHistoryDetailModal();
    });
  }

  const closeRevModalBtn = document.getElementById("close-rev-modal-btn");
  if (closeRevModalBtn) closeRevModalBtn.addEventListener("click", closeReviewReplyModal);
  const revModalOverlay = document.getElementById("review-reply-modal-overlay");
  if (revModalOverlay) {
    revModalOverlay.addEventListener("click", (e) => {
      if (e.target.id === "review-reply-modal-overlay") closeReviewReplyModal();
    });
  }

  document.addEventListener("click", (e) => {
    const entryMenu = document.getElementById("ai-entry-menu");
    if (entryMenu && !entryMenu.classList.contains("hidden") && !e.target.closest("#ai-entry-dropdown-wrap")) {
      entryMenu.classList.add("hidden");
    }
    const histRail = document.getElementById("assistant-history-rail");
    if (
      state.historyRailOpen &&
      histRail &&
      !histRail.contains(e.target) &&
      !e.target.closest("#assistant-history-toggle-btn")
    ) {
      toggleHistoryRail(false);
    }
  });

  document.getElementById("send-btn").addEventListener("click", () => sendMessage());
  const chatInputEl = document.getElementById("chat-input");
  chatInputEl.addEventListener("input", () => {
    chatInputEl.style.height = "32px";
    chatInputEl.style.height = `${Math.min(110, Math.max(32, chatInputEl.scrollHeight))}px`;
  });
  chatInputEl.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
      chatInputEl.style.height = "32px";
    }
  });

  document.getElementById("retest-last-btn").addEventListener("click", () => {
    if (state.lastUserPrompt) sendMessage(state.lastUserPrompt);
  });

  document.querySelectorAll(".ask-module-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      switchView("assistant");
      sendMessage(btn.dataset.prompt);
    });
  });
}

function toggleFeedbackDrawer(open) {
  state.feedbackDrawerOpen = Boolean(open);
  const drawer = document.getElementById("feedback-slide-drawer");
  const tab = document.getElementById("feedback-pull-tab");
  if (!drawer || !tab) return;
  drawer.classList.toggle("hidden", !state.feedbackDrawerOpen);
  tab.classList.toggle("hidden", state.feedbackDrawerOpen);
  if (state.feedbackDrawerOpen) {
    renderFeedbackDrawer();
  }
}

function renderFeedbackDrawer() {
  const body = document.getElementById("fb-drawer-body");
  if (!body) return;
  const draft = state.surveyDraft;

  if (draft.submitted) {
    body.innerHTML = `
      <div class="fb-done-box">
        <div class="fb-done-badge">${ICONS.check}</div>
        <div style="font-size:13.5px;font-weight:650;color:var(--text-primary);">感谢您的宝贵反馈！</div>
        <div style="font-size:12px;color:var(--text-secondary);line-height:1.55;">
          本次评价（AI 评分 ${draft.aiScore || 5}★ · 板块评分 ${draft.moduleScore || 5}★）已归档至产品体验评估池，将直接指导下一版迭代。
        </div>
        <button type="button" class="secondary-btn" id="fb-refill-btn" style="margin-top:4px;">再填写一份</button>
      </div>
    `;
    body.querySelector("#fb-refill-btn").addEventListener("click", () => {
      state.surveyDraft = {
        aiScore: 0,
        moduleScore: 0,
        favoriteModules: [],
        willingness: "",
        suggestion: "",
        submitted: false,
      };
      renderFeedbackDrawer();
    });
    return;
  }

  const renderStars = (field, currentVal) => {
    const scoreLabels = ["", "很不满意", "有待提升", "一般", "比较满意", "非常满意"];
    return `
      <div class="fb-stars-row">
        ${[1, 2, 3, 4, 5]
          .map(
            (n) =>
              `<button type="button" class="fb-star-btn ${n <= currentVal ? "lit" : ""}" data-star-field="${field}" data-star-val="${n}" title="${n} 星">${ICONS.starLg}</button>`
          )
          .join("")}
        <span class="fb-star-score">${currentVal ? `${currentVal} 星 · ${scoreLabels[currentVal]}` : "请点击打分"}</span>
      </div>
    `;
  };

  const modules = ["AI 归因教学", "品控台账与补货", "多平台收口", "脱敏大盘对标", "持续追踪 Todo"];
  const freqOpts = ["每天开店都会用", "每周复盘使用", "再观望看看"];

  body.innerHTML = `
    <div class="fb-q-block">
      <div class="fb-q-label">1. AI 归因分析的准确度与易懂度</div>
      ${renderStars("aiScore", draft.aiScore)}
    </div>

    <div class="fb-q-block">
      <div class="fb-q-label">2. 品控台账 / 多平台收口等板块实用性</div>
      ${renderStars("moduleScore", draft.moduleScore)}
    </div>

    <div class="fb-q-block">
      <div class="fb-q-label">3. 您觉得目前最有帮助的板块（可多选）</div>
      <div class="fb-chips-wrap">
        ${modules
          .map(
            (m) =>
              `<button type="button" class="fb-choice-chip ${draft.favoriteModules.includes(m) ? "selected" : ""}" data-fb-mod="${escapeHtml(m)}">${escapeHtml(m)}</button>`
          )
          .join("")}
      </div>
    </div>

    <div class="fb-q-block">
      <div class="fb-q-label">4. 您日常经营是否愿意持续使用？</div>
      <div class="fb-chips-wrap">
        ${freqOpts
          .map(
            (opt) =>
              `<button type="button" class="fb-choice-chip ${draft.willingness === opt ? "selected" : ""}" data-fb-freq="${escapeHtml(opt)}">${escapeHtml(opt)}</button>`
          )
          .join("")}
      </div>
    </div>

    <div class="fb-q-block">
      <div class="fb-q-label">5. 您觉得平台还有哪些需要改进的地方？</div>
      <textarea id="fb-suggestion-input" class="fb-textarea" placeholder="欢迎填写希望新增的指标、交互建议或使用痛点…">${escapeHtml(draft.suggestion)}</textarea>
    </div>

    <button type="button" class="accent-btn" id="fb-submit-btn" style="width:100%;">提交体验问卷</button>
  `;

  body.querySelectorAll("[data-star-field]").forEach((btn) => {
    btn.addEventListener("click", () => {
      draft[btn.dataset.starField] = Number(btn.dataset.starVal);
      renderFeedbackDrawer();
    });
  });

  body.querySelectorAll("[data-fb-mod]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const m = btn.dataset.fbMod;
      if (draft.favoriteModules.includes(m)) {
        draft.favoriteModules = draft.favoriteModules.filter((x) => x !== m);
      } else {
        draft.favoriteModules.push(m);
      }
      renderFeedbackDrawer();
    });
  });

  body.querySelectorAll("[data-fb-freq]").forEach((btn) => {
    btn.addEventListener("click", () => {
      draft.willingness = btn.dataset.fbFreq;
      renderFeedbackDrawer();
    });
  });

  const sugEl = body.querySelector("#fb-suggestion-input");
  if (sugEl) {
    sugEl.addEventListener("input", () => {
      draft.suggestion = sugEl.value;
    });
  }

  body.querySelector("#fb-submit-btn").addEventListener("click", async () => {
    if (!draft.aiScore && !draft.moduleScore && !draft.suggestion.trim()) {
      draft.aiScore = 5;
      draft.moduleScore = 5;
    }
    try {
      await apiPost("/api/feedback", {
        kind: "ux_survey",
        ai_score: draft.aiScore || 5,
        module_score: draft.moduleScore || 5,
        favorite_modules: draft.favoriteModules,
        willingness: draft.willingness || "未选择",
        suggestion: draft.suggestion.trim(),
      });
    } catch (_e) {}
    draft.submitted = true;
    renderFeedbackDrawer();
    showToast("体验问卷已提交，感谢您的宝贵建议！");
  });
}

function toggleAccountPopover(open) {
  const pop = document.getElementById("account-popover");
  const btn = document.getElementById("account-menu-btn");
  if (!pop) return;
  const show = Boolean(open);
  pop.classList.toggle("hidden", !show);
  if (btn) btn.setAttribute("aria-expanded", show ? "true" : "false");
  if (show) {
    document.querySelectorAll("[data-set-theme]").forEach((b) => {
      b.classList.toggle("active", b.dataset.setTheme === state.theme);
    });
  }
}

function closeAccountInfoModal() {
  const overlay = document.getElementById("account-info-modal-overlay");
  if (overlay) overlay.classList.add("hidden");
}

function openAccountInfoModal(kind) {
  toggleAccountPopover(false);
  const overlay = document.getElementById("account-info-modal-overlay");
  const titleEl = document.getElementById("acct-info-modal-title");
  const subEl = document.getElementById("acct-info-modal-sub");
  const bodyEl = document.getElementById("acct-info-modal-body");
  if (!overlay || !bodyEl) return;

  const store = state.snapshot?.store || {};
  if (kind === "profile") {
    titleEl.textContent = "商家账号与门店资料管理";
    subEl.textContent = "多租户 SaaS 账号隔离 · 当前已认证入驻门店";
    bodyEl.innerHTML = `
      <div class="acct-kv-grid">
        <div class="acct-kv-box"><span>入驻门店名称</span><strong>${escapeHtml(store.store_name || "春信轻食 FreshBowl")}</strong></div>
        <div class="acct-kv-box"><span>所在分店 / 商圈</span><strong>${escapeHtml(store.branch_name || "上海杨浦店")}</strong></div>
        <div class="acct-kv-box"><span>登录商户账号</span><strong>${escapeHtml(store.account_email || "store@chunxin-fresh.cn")}</strong></div>
        <div class="acct-kv-box"><span>商户编号 / 套餐</span><strong>${escapeHtml(store.store_id || "FB-SH-001")} · 标准版</strong></div>
        <div class="acct-kv-box"><span>主营业态</span><strong>${escapeHtml(store.category || "现制轻食沙拉 / 健康餐")}</strong></div>
        <div class="acct-kv-box"><span>营业时间</span><strong>${escapeHtml(store.business_hours || "09:30 - 21:00")}</strong></div>
      </div>
      <div style="font-size:12px;color:var(--text-secondary);line-height:1.6;">
        数据权限说明：当前账号仅可访问本门店直连抖音数据、自主上传的外部平台报表与后厨开盒台账；同品类大盘仅展示聚合脱敏分位，严守商户隐私边界。
      </div>
      <div style="display:flex;justify-content:flex-end;">
        <button type="button" class="accent-btn" id="acct-modal-ok">完成</button>
      </div>
    `;
    bodyEl.querySelector("#acct-modal-ok").addEventListener("click", closeAccountInfoModal);
  } else if (kind === "switch") {
    titleEl.textContent = "多门店接入与切换（多租户 SaaS）";
    subEl.textContent = "「商家经营助手」支持任意餐饮与本地生活商家入驻";
    bodyEl.innerHTML = `
      <div class="acct-store-item active" style="margin-bottom:4px;">
        <span class="acct-mini-avatar">春</span>
        <div class="acct-store-item-info">
          <strong>春信轻食 FreshBowl · 上海杨浦店</strong>
          <span>演示主力案例门店 · 已直连抖音 + 预置 3 外卖平台表</span>
        </div>
        <span class="acct-check-badge">当前登录</span>
      </div>
      <div class="acct-kv-box" style="line-height:1.6;font-size:12px;color:var(--text-secondary);">
        <strong>支持多行业小店入驻</strong>：无论是现制轻食、社区煎饼小摊还是连锁茶饮，新门店只需绑定主平台账号并上传自有账单，即可获得独立隔离的 AI 归因工作台与开盒品控台账。
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;">
        <button type="button" class="secondary-btn" id="acct-modal-ok">保持当前演示门店</button>
      </div>
    `;
    bodyEl.querySelector("#acct-modal-ok").addEventListener("click", closeAccountInfoModal);
  } else if (kind === "about") {
    titleEl.textContent = "关于「商家经营助手」";
    subEl.textContent = "面向中小实体商家的可视化 AI 经营工作台 · v1.0";
    bodyEl.innerHTML = `
      <div class="rag-chunk-quote">
        <strong>产品初心</strong>：灵感源自 2026 年 3 月常州寒风中手工排号的梅干菜饼夫妻小摊——许多小本生意用不起重软件，也不懂如何向纯聊天框 AI 提问。<br/><br/>
        <strong>设计理念</strong>：我们选择「可视化经营平台 + AI 助理」双轮结合，让每一步归因有理有据、边查边教；当前演示账号「春信轻食（源自雪中春信）」为平台标准入驻商户案例。
      </div>
      <div class="acct-kv-grid">
        <div class="acct-kv-box"><span>当前推理架构</span><strong>5 节点 Hybrid Agent</strong></div>
        <div class="acct-kv-box"><span>默认大模型</span><strong>DeepSeek API（支持本地兜底）</strong></div>
      </div>
      <div style="display:flex;justify-content:flex-end;">
        <button type="button" class="accent-btn" id="acct-modal-ok">知道了</button>
      </div>
    `;
    bodyEl.querySelector("#acct-modal-ok").addEventListener("click", closeAccountInfoModal);
  } else {
    titleEl.textContent = "登录「商家经营助手」";
    subEl.textContent = "仿真多租户商家登录窗口 · 一键切回演示门店";
    bodyEl.innerHTML = `
      <div class="acct-kv-box">
        <span>商户登录邮箱 / 手机号</span>
        <input type="text" class="mac-input" style="width:100%;margin-top:4px;" value="store@chunxin-fresh.cn" readonly />
      </div>
      <div class="acct-kv-box">
        <span>选择演示入驻门店</span>
        <strong style="margin-top:3px;">春信轻食 FreshBowl · 上海杨浦店（FB-SH-001）</strong>
      </div>
      <div style="display:flex;justify-content:flex-end;gap:8px;">
        <button type="button" class="secondary-btn" id="acct-modal-cancel">取消</button>
        <button type="button" class="accent-btn" id="acct-modal-relogin">一键登录演示门店</button>
      </div>
    `;
    bodyEl.querySelector("#acct-modal-cancel").addEventListener("click", closeAccountInfoModal);
    bodyEl.querySelector("#acct-modal-relogin").addEventListener("click", () => {
      closeAccountInfoModal();
      showToast("已重新登录演示门店：春信轻食 · 上海杨浦店");
    });
  }

  overlay.classList.remove("hidden");
}

function toggleHistoryRail(open) {
  state.historyRailOpen = Boolean(open);
  const rail = document.getElementById("assistant-history-rail");
  if (!rail) return;
  rail.classList.toggle("hidden", !state.historyRailOpen);
  if (state.historyRailOpen) {
    renderHistoryRail();
  }
}

function renderHistoryRail() {
  const tabsEl = document.getElementById("hist-folder-tabs");
  const listEl = document.getElementById("hist-rail-list");
  if (!tabsEl || !listEl || !state.snapshot) return;

  const allItems = state.snapshot.chat_history || [];
  const folders = ["全部", "已置顶", "品控口碑", "投流大盘", "履约天气"];
  const activeFolder = state.historyFolderFilter || "全部";

  tabsEl.innerHTML = folders
    .map((f) => {
      const cnt =
        f === "全部"
          ? allItems.length
          : f === "已置顶"
          ? allItems.filter((x) => x.pinned).length
          : allItems.filter((x) => x.folder === f).length;
      return `<button type="button" class="hist-folder-tab ${f === activeFolder ? "active" : ""}" data-hfolder="${escapeHtml(f)}">${escapeHtml(f)} (${cnt})</button>`;
    })
    .join("");

  tabsEl.querySelectorAll("[data-hfolder]").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      state.historyFolderFilter = btn.dataset.hfolder;
      renderHistoryRail();
    });
  });

  const filtered = allItems
    .filter((item) => {
      if (activeFolder === "全部") return true;
      if (activeFolder === "已置顶") return Boolean(item.pinned);
      return item.folder === activeFolder;
    })
    .slice()
    .sort((a, b) => Number(Boolean(b.pinned)) - Number(Boolean(a.pinned)));

  if (!filtered.length) {
    listEl.innerHTML = `<div style="padding:20px 8px;text-align:center;font-size:12px;color:var(--text-muted);">该分类下暂无历史对话</div>`;
    return;
  }

  listEl.innerHTML = filtered
    .map(
      (h) => `
      <div class="hist-rail-item ${h.pinned ? "pinned" : ""}" data-open-hist-card="${escapeHtml(h.id)}">
        <div class="hist-item-top">
          <span class="tag-pill ${h.pinned ? "blue" : "green"}" style="font-size:10px;padding:1px 6px;">${h.pinned ? "已置顶 · " : ""}${escapeHtml(h.folder || "品控口碑")}</span>
          <span style="font-size:10.5px;color:var(--text-muted);">${escapeHtml(h.date_short || h.created_at || "")}</span>
        </div>
        <div class="hist-item-title">${escapeHtml(h.title)}</div>
        <div class="hist-item-metrics">${escapeHtml(h.metrics_brief || h.reply_summary.slice(0, 38))}</div>
        <div class="hist-item-actions" onclick="event.stopPropagation()">
          <button type="button" class="hist-mini-btn ${h.pinned ? "pinned" : ""}" data-pin-hist="${escapeHtml(h.id)}">
            ${ICONS.pin}<span>${h.pinned ? "取消置顶" : "Pin 置顶"}</span>
          </button>
          <select class="hist-folder-select" data-move-hist="${escapeHtml(h.id)}" title="移动到文件夹">
            ${["品控口碑", "投流大盘", "履约天气"]
              .map((fn) => `<option value="${fn}" ${h.folder === fn ? "selected" : ""}>${fn}</option>`)
              .join("")}
          </select>
        </div>
      </div>
    `
    )
    .join("");

  listEl.querySelectorAll("[data-open-hist-card]").forEach((card) => {
    card.addEventListener("click", () => openHistoryDetailModal(card.dataset.openHistCard));
  });

  listEl.querySelectorAll("[data-pin-hist]").forEach((btn) => {
    btn.addEventListener("click", async (e) => {
      e.stopPropagation();
      state.snapshot = await apiPost("/api/history/pin", { id: btn.dataset.pinHist });
      renderHistoryRail();
      showToast("已更新重要对话置顶状态");
    });
  });

  listEl.querySelectorAll("[data-move-hist]").forEach((sel) => {
    sel.addEventListener("change", async (e) => {
      e.stopPropagation();
      state.snapshot = await apiPost("/api/history/folder", { id: sel.dataset.moveHist, folder: sel.value });
      renderHistoryRail();
      showToast(`已归档至「${sel.value}」文件夹`);
    });
  });
}

function openHistoryDetailModal(histId) {
  const list = state.snapshot?.chat_history || [];
  const item = list.find((h) => h.id === histId);
  if (!item) return;

  toggleHistoryRail(false);
  const overlay = document.getElementById("history-detail-modal-overlay");
  const titleEl = document.getElementById("hist-modal-title");
  const metaEl = document.getElementById("hist-modal-meta");
  const bodyEl = document.getElementById("hist-modal-body");
  if (!overlay || !bodyEl) return;

  titleEl.textContent = item.title;
  metaEl.textContent = `${item.folder || "品控口碑"} · ${item.created_at || ""} · ${item.data_version_label || "只读历史快照"}`;
  bodyEl.innerHTML = `
    <div class="rag-chunk-meta">
      <span class="tag-pill ${item.pinned ? "blue" : "green"}">${item.pinned ? "已置顶 · " : ""}${escapeHtml(item.folder || "品控口碑")}</span>
      <span class="tag-pill amber">只读历史快照 · 不覆盖实时数值</span>
    </div>
    <div class="acct-kv-box">
      <span>当时核心表现指标</span>
      <strong>${escapeHtml(item.metrics_brief || "历史门店口径")}</strong>
    </div>
    <div class="rag-chunk-quote">
      <strong>主理人当时提问：</strong>${escapeHtml(item.user_query)}<br/><br/>
      <strong>AI 当时结论：</strong>${escapeHtml(item.reply_summary)}
    </div>
    <div class="rag-chunk-foot">
      <span>当时调用工具：${escapeHtml((item.tools_used || []).join(" · ") || "基础漏斗")}</span>
      <div style="display:flex;gap:8px;">
        <button type="button" class="secondary-btn" id="hist-modal-close-ok">关闭</button>
        <button type="button" class="accent-btn" id="hist-modal-recheck">用最新数据对比再查一次 →</button>
      </div>
    </div>
  `;
  bodyEl.querySelector("#hist-modal-close-ok").addEventListener("click", closeHistoryDetailModal);
  bodyEl.querySelector("#hist-modal-recheck").addEventListener("click", () => {
    closeHistoryDetailModal();
    resetToHomeHero();
    sendMessage(item.user_query);
  });
  overlay.classList.remove("hidden");
}

function closeHistoryDetailModal() {
  const overlay = document.getElementById("history-detail-modal-overlay");
  if (overlay) overlay.classList.add("hidden");
}

window.addEventListener("DOMContentLoaded", async () => {
  injectStaticIcons();
  applyTheme(state.theme);
  bindEvents();
  await loadState();
});
