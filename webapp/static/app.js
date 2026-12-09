(() => {
  "use strict";

  const I18N = {
    vi: {
      subtitle: "Loại bỏ dấu hiệu văn phong AI, giữ nguyên ý nghĩa và giọng viết tự nhiên.",
      patternsBtn: "26 Mẫu nhận diện",
      sampleLabel: "Văn bản mẫu",
      samplePlaceholder: "— Chọn ví dụ có sẵn —",
      textLangLabel: "Ngôn ngữ văn bản",
      langAuto: "Tự nhận diện",
      modeLabel: "Chế độ xử lý",
      modeAuto: "Chuẩn SKILL.md",
      modeStrict: "Nghiêm ngặt (gồm lỗi nhẹ)",
      voiceAndAiBtn: "Giọng viết & AI",
      clearBtn: "Xóa",
      humanizeBtn: "Humanize",
      humanizingBtn: "Đang xử lý...",
      voiceTitle: "Mẫu giọng viết của bạn (tùy chọn)",
      voiceHint: "Dán 1–2 đoạn văn của riêng bạn để giữ nhịp câu & dấu câu.",
      voicePlaceholder: "Ví dụ: Mình viết ngắn gọn, thỉnh thoảng dùng dấu gạch ngang — nếu mẫu có dùng thì hệ thống sẽ giữ lại...",
      llmToggle: "Kết hợp LLM với prompt gốc SKILL.md (tự fallback nếu lỗi)",
      llmKeyPlaceholder: "API Key (tùy chọn, không lưu trên server)",
      opencodeModelLabel: "Model OpenCode",
      opencodeModelPlaceholder: "Tìm model…",
      opencodeModelTitle: "Chọn model",
      opencodeModelSearchLabel: "Tìm model",
      opencodeModelSearchPlaceholder: "Tên model, nhà cung cấp hoặc ID…",
      opencodeModelClose: "Đóng hộp chọn model",
      opencodeModelClear: "Xóa từ khóa",
      opencodeModelCount: "{count} model khả dụng",
      opencodeModelMatches: "{count} / {total} model",
      opencodeModelEmpty: "Không tìm thấy model",
      opencodeModelEmptyHint: "Thử một phần tên model hoặc tên nhà cung cấp.",
      opencodeModelSelected: "Đã chọn",
      opencodeModelNavigate: "Di chuyển",
      opencodeModelChoose: "Chọn",
      opencodeModelDismiss: "Đóng",
      opencodeRefresh: "Tải lại",
      opencodeLoading: "Đang tải model OpenCode…",
      opencodeReady: "Đã tải danh sách model chat khả dụng.",
      opencodeReadyLocal: "Bạn có thể chọn trước model. Bật LLM để dùng model đã chọn.",
      opencode_api_missing: "Server Humanizer chưa có API OpenCode. Hãy chạy lại python -m webapp.server.",
      opencode_setup_required: "Cần cài Node.js và helper OpenCode theo hướng dẫn trong README.",
      opencode_invalid_url: "OPENCODE_BASE_URL phải là auto hoặc URL HTTP(S) loopback.",
      opencode_unavailable: "Không kết nối được với service OpenCode V2. Hãy mở OpenCode và thử lại.",
      opencode_auth_required: "OpenCode từ chối xác thực. Kiểm tra mật khẩu service ở backend.",
      opencode_incompatible: "Service không trả về phiên bản OpenCode V2.",
      opencode_no_models: "Chưa có model chat khả dụng. Dùng /connect trong OpenCode rồi tải lại.",
      opencode_workspace_not_found: "OpenCode không tìm thấy workspace đã cấu hình.",
      opencode_timeout: "Kết nối OpenCode quá thời gian chờ. Hãy tải lại.",
      opencode_request_failed: "Không tải được danh sách model từ OpenCode.",
      opencode_invalid_response: "OpenCode trả về danh sách model sai định dạng.",
      engineOpenCode: "OpenCode · LLM",
      engineLocal: "Cục bộ · SKILL.md",
      beforeTag: "TRƯỚC",
      beforeTitle: "Văn bản gốc (AI-sounding)",
      highlightBtn: "Đánh dấu lỗi",
      editBtn: "Chỉnh sửa",
      pasteBtn: "Dán",
      inputPlaceholder: "Dán văn bản tiếng Việt hoặc tiếng Anh cần Humanize vào đây...",
      afterTag: "SAU",
      tabClean: "Kết quả sạch",
      tabDiff: "So sánh Diff",
      tabTrace: "Quy trình 4 bước",
      copyBtn: "Sao chép",
      copiedBtn: "Đã chép ✓",
      emptyLead: "Nhập văn bản bên trái hoặc chọn một ví dụ mẫu để xem sự thay đổi trước / sau.",
      emptySub: "Engine tái sử dụng trực tiếp 26 mẫu nhận diện từ SKILL.md (A–F), bảo toàn code, URL và số liệu.",
      metricTells: "Dấu hiệu đã xử lý",
      metricWords: "Thay đổi độ dài",
      metricFacts: "Bảo toàn số liệu",
      metricSpeed: "Thời gian xử lý",
      tellsHeading: "Chi tiết các mẫu AI được phát hiện (theo SKILL.md)",
      footerNote: "Tái sử dụng trực tiếp SKILL.md & README.md",
      patternsModalTitle: "26 Mẫu nhận diện AI trong SKILL.md",
      patternsModalSub: "Được đọc trực tiếp từ tệp SKILL.md của repository gốc theo thứ tự từ mạnh nhất đến yếu nhất.",
      errEmpty: "Vui lòng nhập hoặc chọn văn bản trước khi Humanize.",
      errNetwork: "Không kết nối được tới server localhost. Hãy kiểm tra server đang chạy.",
      informalNotice: "Văn bản mang tính hội thoại/cảm xúc tự nhiên của con người nên được giữ nguyên theo quy tắc SKILL.md.",
      noTellsFound: "Không phát hiện dấu hiệu AI nào — văn bản đã tự nhiên.",
      step1: "Bước 1 · Đánh dấu dấu hiệu AI",
      step2: "Bước 2 · Bản viết lại đầu tiên",
      step3: "Bước 3 · Dấu hiệu còn sót & Kiểm tra số liệu",
      step4: "Bước 4 · Bản hoàn chỉnh cuối cùng",
    },
    en: {
      subtitle: "Remove AI-writing tells while preserving meaning, facts, and natural voice.",
      patternsBtn: "26 Patterns",
      sampleLabel: "Load Sample",
      samplePlaceholder: "— Choose a sample text —",
      textLangLabel: "Text Language",
      langAuto: "Auto-detect",
      modeLabel: "Processing Mode",
      modeAuto: "SKILL.md Standard",
      modeStrict: "Strict (include weak tells)",
      voiceAndAiBtn: "Voice & AI",
      clearBtn: "Clear",
      humanizeBtn: "Humanize",
      humanizingBtn: "Humanizing...",
      voiceTitle: "Your Writing Sample (optional)",
      voiceHint: "Paste 1–2 paragraphs of your writing to match sentence rhythm and punctuation.",
      voicePlaceholder: "Example: I write short sentences and occasionally use em dashes — if your sample uses them, Humanizer keeps them...",
      llmToggle: "Use LLM with SKILL.md prompt (auto-fallback on error)",
      llmKeyPlaceholder: "API Key (optional, never stored on server)",
      opencodeModelLabel: "OpenCode model",
      opencodeModelPlaceholder: "Find a model…",
      opencodeModelTitle: "Choose a model",
      opencodeModelSearchLabel: "Find a model",
      opencodeModelSearchPlaceholder: "Model name, provider, or ID…",
      opencodeModelClose: "Close model picker",
      opencodeModelClear: "Clear search",
      opencodeModelCount: "Available models: {count}",
      opencodeModelMatches: "{count} / {total} models",
      opencodeModelEmpty: "No matching models",
      opencodeModelEmptyHint: "Try part of a model name or a provider name.",
      opencodeModelSelected: "Selected",
      opencodeModelNavigate: "Move",
      opencodeModelChoose: "Select",
      opencodeModelDismiss: "Close",
      opencodeRefresh: "Refresh",
      opencodeLoading: "Loading OpenCode models…",
      opencodeReady: "Available chat models loaded.",
      opencodeReadyLocal: "You can choose a model now. Enable LLM to use it.",
      opencode_api_missing: "The Humanizer server has no OpenCode API. Restart it with python -m webapp.server.",
      opencode_setup_required: "Install Node.js and the OpenCode helper as described in the README.",
      opencode_invalid_url: "OPENCODE_BASE_URL must be auto or a loopback HTTP(S) URL.",
      opencode_unavailable: "Cannot reach the OpenCode V2 service. Open OpenCode and try again.",
      opencode_auth_required: "OpenCode rejected authentication. Check the service password on the backend.",
      opencode_incompatible: "The service did not report an OpenCode V2 version.",
      opencode_no_models: "No chat models are available. Run /connect in OpenCode, then refresh.",
      opencode_workspace_not_found: "OpenCode could not find the configured workspace.",
      opencode_timeout: "The OpenCode connection timed out. Try refreshing.",
      opencode_request_failed: "Could not load the model list from OpenCode.",
      opencode_invalid_response: "OpenCode returned a model list in an unexpected format.",
      engineOpenCode: "OpenCode · LLM",
      engineLocal: "Local · SKILL.md",
      beforeTag: "BEFORE",
      beforeTitle: "Original Input (AI-sounding)",
      highlightBtn: "Highlight Tells",
      editBtn: "Edit Text",
      pasteBtn: "Paste",
      inputPlaceholder: "Paste English or Vietnamese text to humanize here...",
      afterTag: "AFTER",
      tabClean: "Clean Result",
      tabDiff: "Before / After Diff",
      tabTrace: "4-Step Process",
      copyBtn: "Copy",
      copiedBtn: "Copied ✓",
      emptyLead: "Enter text on the left or pick a sample to see the Before & After transformation.",
      emptySub: "Reuses all 26 patterns directly from SKILL.md (A–F) while protecting code, URLs, and numbers.",
      metricTells: "Tells Handled",
      metricWords: "Length Delta",
      metricFacts: "Facts Preserved",
      metricSpeed: "Latency",
      tellsHeading: "Detected AI Writing Patterns (from SKILL.md)",
      footerNote: "Powered directly by upstream SKILL.md & README.md",
      patternsModalTitle: "All 26 AI Patterns in SKILL.md",
      patternsModalSub: "Parsed directly from the cloned repository's SKILL.md, ordered strongest to weakest.",
      errEmpty: "Please enter or select some text before clicking Humanize.",
      errNetwork: "Cannot reach localhost server. Please ensure the backend is running.",
      informalNotice: "Informal human register detected; text was kept intact per SKILL.md rules.",
      noTellsFound: "No AI writing tells detected — text already reads naturally.",
      step1: "Step 1 · Marked Tells",
      step2: "Step 2 · First Rewrite Draft",
      step3: "Step 3 · Surviving Tells & Fact Check",
      step4: "Step 4 · Final Humanized Prose",
    },
  };

  const state = {
    uiLang: localStorage.getItem("humanizer_ui_lang") || "vi",
    theme: localStorage.getItem("humanizer_theme") || "light",
    activeView: "clean",
    highlightMode: false,
    samples: [],
    patternsMeta: null,
    lastResult: null,
    opencodeRequest: null,
    opencodeStatus: "opencodeLoading",
    opencodeModels: [],
    opencodeModel: null,
  };

  const el = {
    versionBadge: document.getElementById("versionBadge"),
    uiLangVi: document.getElementById("uiLangVi"),
    uiLangEn: document.getElementById("uiLangEn"),
    themeToggleBtn: document.getElementById("themeToggleBtn"),
    sampleSelect: document.getElementById("sampleSelect"),
    textLangSelect: document.getElementById("textLangSelect"),
    modeSelect: document.getElementById("modeSelect"),
    toggleAdvancedBtn: document.getElementById("toggleAdvancedBtn"),
    advancedDrawer: document.getElementById("advancedDrawer"),
    voiceSampleInput: document.getElementById("voiceSampleInput"),
    llmEnabledCheck: document.getElementById("llmEnabledCheck"),
    llmProviderSelect: document.getElementById("llmProviderSelect"),
    llmModelInput: document.getElementById("llmModelInput"),
    llmKeyInput: document.getElementById("llmKeyInput"),
    opencodeModelTrigger: document.getElementById("opencodeModelTrigger"),
    opencodeModelName: document.getElementById("opencodeModelName"),
    opencodeModelId: document.getElementById("opencodeModelId"),
    opencodeModelDialog: document.getElementById("opencodeModelDialog"),
    opencodeModelClose: document.getElementById("opencodeModelClose"),
    opencodeModelSearch: document.getElementById("opencodeModelSearch"),
    opencodeModelClear: document.getElementById("opencodeModelClear"),
    opencodeModelCount: document.getElementById("opencodeModelCount"),
    opencodeModelResults: document.getElementById("opencodeModelResults"),
    opencodeModelEmpty: document.getElementById("opencodeModelEmpty"),
    opencodeControls: document.getElementById("opencodeControls"),
    opencodeStatus: document.getElementById("opencodeStatus"),
    opencodeRefreshBtn: document.getElementById("opencodeRefreshBtn"),
    clearBtn: document.getElementById("clearBtn"),
    humanizeBtn: document.getElementById("humanizeBtn"),
    statusBanner: document.getElementById("statusBanner"),
    statusBannerText: document.getElementById("statusBannerText"),
    statusBannerClose: document.getElementById("statusBannerClose"),
    beforeInput: document.getElementById("beforeInput"),
    annotatedBeforeView: document.getElementById("annotatedBeforeView"),
    highlightToggleBtn: document.getElementById("highlightToggleBtn"),
    pasteBtn: document.getElementById("pasteBtn"),
    beforeStats: document.getElementById("beforeStats"),
    detectedLangPill: document.getElementById("detectedLangPill"),
    copyAfterBtn: document.getElementById("copyAfterBtn"),
    afterEmptyState: document.getElementById("afterEmptyState"),
    cleanOutputView: document.getElementById("cleanOutputView"),
    diffOutputView: document.getElementById("diffOutputView"),
    traceOutputView: document.getElementById("traceOutputView"),
    afterStats: document.getElementById("afterStats"),
    engineBadge: document.getElementById("engineBadge"),
    analysisSection: document.getElementById("analysisSection"),
    metricTellsVal: document.getElementById("metricTellsVal"),
    metricWordsVal: document.getElementById("metricWordsVal"),
    metricFactsVal: document.getElementById("metricFactsVal"),
    metricSpeedVal: document.getElementById("metricSpeedVal"),
    tellsCountLabel: document.getElementById("tellsCountLabel"),
    tellsList: document.getElementById("tellsList"),
    openPatternsBtn: document.getElementById("openPatternsBtn"),
    patternsModal: document.getElementById("patternsModal"),
    closePatternsBtn: document.getElementById("closePatternsBtn"),
    patternsModalBody: document.getElementById("patternsModalBody"),
  };

  function t(key) {
    return (I18N[state.uiLang] && I18N[state.uiLang][key]) || I18N.en[key] || key;
  }

  function applyTheme(theme) {
    state.theme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("humanizer_theme", theme);
  }

  function applyUiLanguage(lang) {
    state.uiLang = lang;
    localStorage.setItem("humanizer_ui_lang", lang);
    document.documentElement.lang = lang;
    el.uiLangVi.classList.toggle("active", lang === "vi");
    el.uiLangEn.classList.toggle("active", lang === "en");

    document.querySelectorAll("[data-i18n]").forEach((node) => {
      const key = node.getAttribute("data-i18n");
      if (key) node.textContent = t(key);
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach((node) => {
      const key = node.getAttribute("data-i18n-placeholder");
      if (key) node.setAttribute("placeholder", t(key));
    });
    document.querySelectorAll("[data-i18n-aria-label]").forEach((node) => {
      node.setAttribute("aria-label", t(node.dataset.i18nAriaLabel));
    });

    renderOpenCodeModel();
    renderOpenCodeStatus();
    populateSampleOptions();
    if (state.lastResult) {
      renderResult(state.lastResult);
    }
    if (state.patternsMeta) {
      renderPatternsModal(state.patternsMeta);
    }
  }

  function showBanner(message, variant = "warning") {
    el.statusBanner.className = `status-banner ${variant}`;
    el.statusBannerText.textContent = message;
    el.statusBanner.classList.remove("hidden");
  }

  function hideBanner() {
    el.statusBanner.classList.add("hidden");
  }

  function renderOpenCodeStatus() {
    const key = state.opencodeStatus === "opencodeReady" && !el.llmEnabledCheck.checked
      ? "opencodeReadyLocal"
      : state.opencodeStatus;
    el.opencodeStatus.textContent = t(key);
  }

  function setOpenCodeStatus(key) {
    state.opencodeStatus = key;
    renderOpenCodeStatus();
  }

  function normalizeModelSearch(text) {
    return text.normalize("NFD")
      .replace(/\p{M}/gu, "")
      .toLowerCase()
      .replace(/đ/g, "d")
      .replace(/[^\p{L}\p{N}]+/gu, " ")
      .trim();
  }

  function renderOpenCodeModel() {
    const model = state.opencodeModel;
    el.opencodeModelName.textContent = model?.name || t("opencodeModelPlaceholder");
    el.opencodeModelId.textContent = model?.id || "";
    el.opencodeModelId.classList.toggle("hidden", !model);
    el.opencodeModelTrigger.title = model ? `${model.name} · ${model.id}` : "";
  }

  function setOpenCodeModels(models) {
    state.opencodeModels = models.map((model) => ({
      ...model,
      searchText: normalizeModelSearch(`${model.name} ${model.id}`),
    }));
    state.opencodeModel = state.opencodeModels.find((model) => model.id === state.opencodeModel?.id) || null;
    el.opencodeModelTrigger.disabled = !models.length;
    renderOpenCodeModel();
  }

  function setActiveOpenCodeOption(option) {
    el.opencodeModelResults.querySelector('[aria-selected="true"]')?.setAttribute("aria-selected", "false");
    if (option) {
      option.setAttribute("aria-selected", "true");
      el.opencodeModelSearch.setAttribute("aria-activedescendant", option.id);
    } else {
      el.opencodeModelSearch.removeAttribute("aria-activedescendant");
    }
  }

  function renderOpenCodeModelResults() {
    const query = el.opencodeModelSearch.value.trim().toLowerCase();
    const terms = normalizeModelSearch(query).split(" ").filter(Boolean);
    const matches = state.opencodeModels.filter((model) => terms.every((term) => model.searchText.includes(term)));
    const preferredIndex = terms.length
      ? matches.findIndex((model) => model.id.toLowerCase() === query)
      : matches.indexOf(state.opencodeModel);
    if (preferredIndex > 0) {
      const [preferred] = matches.splice(preferredIndex, 1);
      matches.unshift(preferred);
    }

    el.opencodeModelResults.innerHTML = matches.map((model, index) => `
      <li id="opencodeModelOption-${index}" class="model-option" role="option"
          aria-selected="false" data-model-id="${escapeHtml(model.id)}">
        <span>
          <span class="model-option-name">${escapeHtml(model.name)}</span>
          <span class="model-id">${escapeHtml(model.id)}</span>
        </span>
        ${model === state.opencodeModel ? `<span class="model-option-current">${t("opencodeModelSelected")}</span>` : ""}
      </li>
    `).join("");

    const hasMatches = matches.length > 0;
    el.opencodeModelCount.textContent = t(terms.length ? "opencodeModelMatches" : "opencodeModelCount")
      .replace("{count}", matches.length)
      .replace("{total}", state.opencodeModels.length);
    el.opencodeModelSearch.setAttribute("aria-expanded", String(hasMatches));
    el.opencodeModelResults.classList.toggle("hidden", !hasMatches);
    el.opencodeModelEmpty.classList.toggle("hidden", hasMatches);
    el.opencodeModelClear.classList.toggle("hidden", !el.opencodeModelSearch.value);
    el.opencodeModelResults.scrollTop = 0;
    setActiveOpenCodeOption(el.opencodeModelResults.firstElementChild);
  }

  function chooseOpenCodeModel(id) {
    const model = state.opencodeModels.find((item) => item.id === id);
    if (!model) return;
    state.opencodeModel = model;
    renderOpenCodeModel();
    el.opencodeModelDialog.close();
  }

  async function loadOpenCodeModels() {
    state.opencodeRequest?.abort();
    const request = new AbortController();
    state.opencodeRequest = request;
    el.opencodeModelTrigger.disabled = true;
    el.opencodeRefreshBtn.disabled = true;
    setOpenCodeStatus("opencodeLoading");

    try {
      const response = await fetch("/api/opencode/models", { signal: request.signal });
      const data = response.status === 404 ? null : await response.json();
      if (request.signal.aborted) return;
      if (!response.ok || !data?.ok) {
        setOpenCodeModels([]);
        const code = response.status === 404 ? "opencode_api_missing" : data?.error?.code;
        setOpenCodeStatus(Object.hasOwn(I18N.en, code) ? code : "opencode_request_failed");
        return;
      }
      if (!Array.isArray(data.models)) {
        setOpenCodeModels([]);
        setOpenCodeStatus("opencode_invalid_response");
        return;
      }
      setOpenCodeModels(data.models);
      setOpenCodeStatus(data.models.length ? "opencodeReady" : "opencode_no_models");
    } catch {
      if (request.signal.aborted) return;
      setOpenCodeModels([]);
      setOpenCodeStatus("errNetwork");
    } finally {
      if (state.opencodeRequest === request) {
        state.opencodeRequest = null;
        el.opencodeRefreshBtn.disabled = false;
      }
    }
  }

  function updateLlmFields() {
    const opencode = el.llmProviderSelect.value === "opencode";
    el.llmModelInput.classList.toggle("hidden", opencode);
    el.llmKeyInput.classList.toggle("hidden", opencode);
    el.opencodeModelTrigger.classList.toggle("hidden", !opencode);
    el.opencodeControls.classList.toggle("hidden", !opencode);
    if (opencode) {
      loadOpenCodeModels();
    } else {
      state.opencodeRequest?.abort();
      state.opencodeRequest = null;
    }
  }

  function countStats(text) {
    const trimmed = text.trim();
    const words = trimmed ? trimmed.split(/\s+/).length : 0;
    return { words, chars: text.length };
  }

  function updateBeforeStats() {
    const { words, chars } = countStats(el.beforeInput.value);
    el.beforeStats.textContent = `${words} words · ${chars} chars`;
  }

  function escapeHtml(str) {
    return str
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderAnnotatedBefore(text, tells) {
    const spans = tells
      .filter((item) => item.start >= 0 && item.end > item.start && item.end <= text.length)
      .sort((a, b) => a.start - b.start);

    if (!spans.length) {
      el.annotatedBeforeView.textContent = text;
      return;
    }

    let html = "";
    let cursor = 0;
    for (const sp of spans) {
      if (sp.start < cursor) continue;
      html += escapeHtml(text.slice(cursor, sp.start));
      html += `<span class="tell-mark" title="§${sp.pattern_id} ${escapeHtml(sp.pattern_name)}: ${escapeHtml(sp.reason)}">`;
      html += escapeHtml(text.slice(sp.start, sp.end));
      html += `<span class="tell-badge">§${sp.pattern_id}</span></span>`;
      cursor = sp.end;
    }
    html += escapeHtml(text.slice(cursor));
    el.annotatedBeforeView.innerHTML = html;
  }

  function setActiveView(view) {
    state.activeView = view;
    document.querySelectorAll(".tab-btn").forEach((btn) => {
      const isActive = btn.getAttribute("data-view") === view;
      btn.classList.toggle("active", isActive);
      btn.setAttribute("aria-selected", String(isActive));
    });
    if (!state.lastResult) return;

    el.cleanOutputView.classList.toggle("hidden", view !== "clean");
    el.diffOutputView.classList.toggle("hidden", view !== "diff");
    el.traceOutputView.classList.toggle("hidden", view !== "trace");
  }

  function renderDiff(chunks) {
    let html = "";
    for (const chunk of chunks) {
      const txt = escapeHtml(chunk.text);
      if (chunk.type === "delete") {
        html += `<del class="diff-del">${txt}</del>`;
      } else if (chunk.type === "insert") {
        html += `<ins class="diff-ins">${txt}</ins>`;
      } else {
        html += txt;
      }
    }
    el.diffOutputView.innerHTML = html;
  }

  function renderTrace(result) {
    const tellsText = result.tells.length
      ? result.tells.map((item) => `• §${item.pattern_id} (${item.pattern_name}) [${item.action}]: "${item.excerpt}"`).join("\n")
      : t("noTellsFound");
    const survivingText = result.surviving_tells.length
      ? result.surviving_tells.map((item) => `• §${item.pattern_id} (${item.pattern_name}): "${item.excerpt}"`).join("\n")
      : (state.uiLang === "vi" ? "Không còn dấu hiệu sót lại sau bản nháp." : "No tells survived the first draft.");

    const factsText = result.facts_preserved.ok
      ? (state.uiLang === "vi"
          ? `Bảo toàn toàn bộ số liệu (${result.facts_preserved.before_numbers.length} mục).`
          : `All numeric facts preserved (${result.facts_preserved.before_numbers.length} items).`)
      : `Missing numbers: ${result.facts_preserved.missing_numbers.join(", ")}`;

    const steps = [
      { title: t("step1"), body: tellsText },
      { title: t("step2"), body: result.first_draft },
      { title: t("step3"), body: `${factsText}\n\n${survivingText}` },
      { title: t("step4"), body: result.after },
    ];

    el.traceOutputView.innerHTML = steps
      .map(
        (s) => `
        <div class="trace-step">
          <div class="trace-step-head"><span>${escapeHtml(s.title)}</span></div>
          <div class="trace-step-body">${escapeHtml(s.body)}</div>
        </div>`
      )
      .join("");
  }

  function renderResult(result) {
    state.lastResult = result;
    el.afterEmptyState.classList.add("hidden");
    el.copyAfterBtn.disabled = false;
    el.highlightToggleBtn.disabled = false;

    el.cleanOutputView.textContent = result.after;
    renderDiff(result.diff);
    renderTrace(result);
    renderAnnotatedBefore(result.before, result.tells);
    setActiveView(state.activeView);

    const m = result.metrics;
    el.afterStats.textContent = `${m.after_words} words · ${m.after_chars} chars`;
    if (result.engine.toLowerCase().startsWith("llm+opencode+")) {
      el.engineBadge.textContent = t("engineOpenCode");
    } else if (result.engine.startsWith("local-")) {
      el.engineBadge.textContent = t("engineLocal");
    } else {
      el.engineBadge.textContent = result.engine;
    }
    el.detectedLangPill.textContent = result.language === "vi" ? "Tiếng Việt" : "English";
    el.detectedLangPill.classList.remove("hidden");

    if (result.fallback_notice) {
      showBanner(result.fallback_notice, "warning");
    } else if (result.informal_preserved) {
      showBanner(t("informalNotice"), "info");
    }

    el.analysisSection.classList.remove("hidden");
    el.metricTellsVal.textContent = `${m.tells_rewritten} / ${m.tells_found}`;
    const sign = m.word_delta_pct > 0 ? "+" : "";
    el.metricWordsVal.textContent = `${sign}${m.word_delta_pct}%`;
    el.metricFactsVal.textContent = result.facts_preserved.ok
      ? `OK (${result.facts_preserved.before_numbers.length})`
      : `! ${result.facts_preserved.missing_numbers.length}`;
    el.metricSpeedVal.textContent = `${m.elapsed_ms} ms`;

    el.tellsCountLabel.textContent = `${result.tells.length} matches`;
    if (!result.tells.length) {
      el.tellsList.innerHTML = `<p class="mono-stat">${escapeHtml(t("noTellsFound"))}</p>`;
    } else {
      el.tellsList.innerHTML = result.tells
        .map(
          (item) => `
          <article class="tell-card">
            <div class="tell-card-top">
              <span class="tell-id-name"><span class="tell-code">§${item.pattern_id}</span>${escapeHtml(item.pattern_name)}</span>
              <span class="strength-pill strength-${escapeHtml(item.strength)}">${escapeHtml(item.strength.replace("_", " "))}</span>
            </div>
            <div class="tell-excerpt">${escapeHtml(item.excerpt)}</div>
            <div class="tell-reason">${escapeHtml(item.reason)} · <strong>${escapeHtml(item.action)}</strong></div>
          </article>`
        )
        .join("");
    }
  }

  function populateSampleOptions() {
    const currentVal = el.sampleSelect.value;
    el.sampleSelect.innerHTML = `<option value="">${escapeHtml(t("samplePlaceholder"))}</option>`;
    for (const s of state.samples) {
      const opt = document.createElement("option");
      opt.value = s.id;
      opt.textContent = state.uiLang === "vi" ? s.title_vi : s.title_en;
      el.sampleSelect.appendChild(opt);
    }
    el.sampleSelect.value = currentVal;
  }

  function renderPatternsModal(meta) {
    if (!meta) return;
    const byCat = {};
    for (const c of meta.categories) {
      byCat[c.code] = { title: `${c.code}. ${c.title}`, items: [] };
    }
    for (const p of meta.patterns) {
      if (byCat[p.category_code]) {
        byCat[p.category_code].items.push(p);
      }
    }
    el.patternsModalBody.innerHTML = Object.values(byCat)
      .map(
        (cat) => `
        <section>
          <h3 class="pattern-cat-title">${escapeHtml(cat.title)}</h3>
          <div class="pattern-grid">
            ${cat.items
              .map(
                (p) => `
                <article class="pattern-ref-card">
                  <h4><span class="tell-code">§${p.id}</span>${escapeHtml(p.name)}</h4>
                  <p>${escapeHtml(p.problem || "")}</p>
                </article>`
              )
              .join("")}
          </div>
        </section>`
      )
      .join("");
  }

  async function runHumanize() {
    if (el.humanizeBtn.disabled) return;
    const text = el.beforeInput.value;
    if (!text.trim()) {
      showBanner(t("errEmpty"), "error");
      el.beforeInput.focus();
      return;
    }

    hideBanner();
    el.humanizeBtn.disabled = true;
    const labelSpan = el.humanizeBtn.querySelector(".btn-label");
    if (labelSpan) labelSpan.textContent = t("humanizingBtn");

    try {
      const provider = el.llmProviderSelect.value;
      const llm = {
        enabled: el.llmEnabledCheck.checked,
        provider,
        model: el.llmModelInput.value.trim(),
      };
      if (provider === "opencode") {
        llm.model = state.opencodeModel?.id || "";
      } else {
        llm.api_key = el.llmKeyInput.value.trim();
      }
      const payload = {
        text,
        language: el.textLangSelect.value,
        mode: el.modeSelect.value,
        voice_sample: el.voiceSampleInput.value,
        llm,
      };

      const resp = await fetch("/api/humanize", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await resp.json();
      if (!resp.ok || !data.ok) {
        const msg = (data.error && data.error.message) || `HTTP ${resp.status}`;
        showBanner(msg, "error");
        return;
      }
      renderResult(data.result);
    } catch (err) {
      showBanner(`${t("errNetwork")} (${err.message || err})`, "error");
    } finally {
      el.humanizeBtn.disabled = false;
      if (labelSpan) labelSpan.textContent = t("humanizeBtn");
    }
  }

  async function bootstrap() {
    applyTheme(state.theme);
    applyUiLanguage(state.uiLang);
    updateLlmFields();

    try {
      const [patResp, sampResp] = await Promise.all([
        fetch("/api/patterns"),
        fetch("/api/samples"),
      ]);
      if (patResp.ok) {
        const patData = await patResp.json();
        state.patternsMeta = patData;
        el.versionBadge.textContent = `v${patData.version} · ${patData.pattern_count} patterns`;
        renderPatternsModal(patData);
      }
      if (sampResp.ok) {
        const sampData = await sampResp.json();
        state.samples = sampData.samples || [];
        populateSampleOptions();
      }
    } catch (err) {
      showBanner(`${t("errNetwork")} (${err.message || err})`, "error");
    }
  }

  // Event listeners
  el.uiLangVi.addEventListener("click", () => applyUiLanguage("vi"));
  el.uiLangEn.addEventListener("click", () => applyUiLanguage("en"));
  el.themeToggleBtn.addEventListener("click", () => {
    applyTheme(state.theme === "light" ? "dark" : "light");
  });

  el.statusBannerClose.addEventListener("click", hideBanner);
  el.llmEnabledCheck.addEventListener("change", renderOpenCodeStatus);
  el.llmProviderSelect.addEventListener("change", updateLlmFields);
  el.opencodeRefreshBtn.addEventListener("click", loadOpenCodeModels);
  el.opencodeModelTrigger.addEventListener("click", () => {
    el.opencodeModelSearch.value = "";
    el.opencodeModelDialog.showModal();
    renderOpenCodeModelResults();
  });
  el.opencodeModelClose.addEventListener("click", () => el.opencodeModelDialog.close());
  el.opencodeModelDialog.addEventListener("close", () => el.opencodeModelTrigger.focus({ preventScroll: true }));
  el.opencodeModelSearch.addEventListener("input", renderOpenCodeModelResults);
  el.opencodeModelClear.addEventListener("click", () => {
    el.opencodeModelSearch.value = "";
    renderOpenCodeModelResults();
    el.opencodeModelSearch.focus();
  });
  el.opencodeModelResults.addEventListener("click", (ev) => {
    const option = ev.target.closest("[data-model-id]");
    if (option) chooseOpenCodeModel(option.dataset.modelId);
  });
  el.opencodeModelSearch.addEventListener("keydown", (ev) => {
    if (ev.isComposing || ev.altKey || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    if (!["Enter", "ArrowDown", "ArrowUp"].includes(ev.key)) return;

    const active = el.opencodeModelResults.querySelector('[aria-selected="true"]');
    if (!active) return;
    ev.preventDefault();
    if (ev.key === "Enter") {
      chooseOpenCodeModel(active.dataset.modelId);
      return;
    }

    const next = ev.key === "ArrowDown" ? active.nextElementSibling : active.previousElementSibling;
    if (next) {
      setActiveOpenCodeOption(next);
      next.scrollIntoView({ block: "nearest" });
    }
  });

  el.toggleAdvancedBtn.addEventListener("click", () => {
    const isHidden = el.advancedDrawer.classList.toggle("hidden");
    el.advancedDrawer.setAttribute("aria-hidden", String(isHidden));
    el.toggleAdvancedBtn.setAttribute("aria-expanded", String(!isHidden));
  });

  el.sampleSelect.addEventListener("change", () => {
    const chosen = state.samples.find((s) => s.id === el.sampleSelect.value);
    if (!chosen) return;
    el.beforeInput.value = chosen.before;
    if (chosen.language === "en" || chosen.language === "vi") {
      el.textLangSelect.value = chosen.language;
    }
    state.highlightMode = false;
    el.beforeInput.classList.remove("hidden");
    el.annotatedBeforeView.classList.add("hidden");
    el.highlightToggleBtn.classList.remove("active");
    el.highlightToggleBtn.textContent = t("highlightBtn");
    updateBeforeStats();
    runHumanize();
  });

  el.beforeInput.addEventListener("input", () => {
    updateBeforeStats();
  });

  el.beforeInput.addEventListener("keydown", (ev) => {
    if ((ev.ctrlKey || ev.metaKey) && ev.key === "Enter") {
      ev.preventDefault();
      runHumanize();
    }
  });

  el.humanizeBtn.addEventListener("click", runHumanize);

  el.clearBtn.addEventListener("click", () => {
    el.beforeInput.value = "";
    el.sampleSelect.value = "";
    state.lastResult = null;
    state.highlightMode = false;
    el.beforeInput.classList.remove("hidden");
    el.annotatedBeforeView.classList.add("hidden");
    el.highlightToggleBtn.disabled = true;
    el.highlightToggleBtn.classList.remove("active");
    el.highlightToggleBtn.textContent = t("highlightBtn");
    el.copyAfterBtn.disabled = true;
    el.afterEmptyState.classList.remove("hidden");
    el.cleanOutputView.classList.add("hidden");
    el.diffOutputView.classList.add("hidden");
    el.traceOutputView.classList.add("hidden");
    el.analysisSection.classList.add("hidden");
    el.detectedLangPill.classList.add("hidden");
    el.afterStats.textContent = "—";
    el.engineBadge.textContent = "";
    hideBanner();
    updateBeforeStats();
  });

  el.highlightToggleBtn.addEventListener("click", () => {
    if (!state.lastResult) return;
    state.highlightMode = !state.highlightMode;
    el.beforeInput.classList.toggle("hidden", state.highlightMode);
    el.annotatedBeforeView.classList.toggle("hidden", !state.highlightMode);
    el.highlightToggleBtn.classList.toggle("active", state.highlightMode);
    el.highlightToggleBtn.textContent = state.highlightMode ? t("editBtn") : t("highlightBtn");
  });

  el.pasteBtn.addEventListener("click", async () => {
    try {
      const clip = await navigator.clipboard.readText();
      if (clip) {
        el.beforeInput.value = clip;
        updateBeforeStats();
      }
    } catch {
      el.beforeInput.focus();
    }
  });

  el.copyAfterBtn.addEventListener("click", async () => {
    if (!state.lastResult) return;
    try {
      await navigator.clipboard.writeText(state.lastResult.after);
      el.copyAfterBtn.textContent = t("copiedBtn");
      setTimeout(() => {
        el.copyAfterBtn.textContent = t("copyBtn");
      }, 1500);
    } catch {
      showBanner("Clipboard access blocked by browser.", "warning");
    }
  });

  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      setActiveView(btn.getAttribute("data-view") || "clean");
    });
  });

  el.openPatternsBtn.addEventListener("click", () => {
    el.patternsModal.classList.remove("hidden");
  });
  el.closePatternsBtn.addEventListener("click", () => {
    el.patternsModal.classList.add("hidden");
  });
  el.patternsModal.addEventListener("click", (ev) => {
    if (ev.target === el.patternsModal) {
      el.patternsModal.classList.add("hidden");
    }
  });

  bootstrap();
})();
