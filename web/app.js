(function (root) {
  "use strict";

  var RELEASE_BASE = "https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0";

  // Precomputed IEEE 802.3 CRC-32 table
  var CRC_TABLE = (function () {
    var table = new Uint32Array(256);
    for (var i = 0; i < 256; i++) {
      var c = i;
      for (var k = 0; k < 8; k++) {
        c = (c & 1) ? (0xedb88320 ^ (c >>> 1)) : (c >>> 1);
      }
      table[i] = c >>> 0;
    }
    return table;
  })();

  function crc32(bytes) {
    var crc = 0xffffffff;
    for (var i = 0; i < bytes.length; i++) {
      crc = CRC_TABLE[(crc ^ bytes[i]) & 0xff] ^ (crc >>> 8);
    }
    return (crc ^ 0xffffffff) >>> 0;
  }

  function encodeUtf8(str) {
    if (typeof TextEncoder !== "undefined") {
      return new TextEncoder().encode(str);
    }
    var utf8 = unescape(encodeURIComponent(str));
    var out = new Uint8Array(utf8.length);
    for (var i = 0; i < utf8.length; i++) out[i] = utf8.charCodeAt(i);
    return out;
  }

  function dosTimestamp(date) {
    var d = date || new Date();
    var year = Math.max(1980, d.getUTCFullYear());
    var dosDate = ((year - 1980) << 9) | ((d.getUTCMonth() + 1) << 5) | d.getUTCDate();
    var dosTime = (d.getUTCHours() << 11) | (d.getUTCMinutes() << 5) | (d.getUTCSeconds() >> 1);
    return { date: dosDate & 0xffff, time: dosTime & 0xffff };
  }

  /**
   * Build a valid STORE ZIP archive (method 0) from [{ name, data: Uint8Array }].
   */
  function buildZip(entries) {
    var ts = dosTimestamp();
    var localParts = [];
    var centralParts = [];
    var offset = 0;
    var centralSize = 0;

    for (var i = 0; i < entries.length; i++) {
      var entry = entries[i];
      var nameBytes = encodeUtf8(entry.name);
      var data = entry.data instanceof Uint8Array ? entry.data : new Uint8Array(entry.data);
      var crc = crc32(data);

      // Local File Header (30 bytes + name)
      var lfh = new Uint8Array(30 + nameBytes.length);
      var lv = new DataView(lfh.buffer);
      lv.setUint32(0, 0x04034b50, true);
      lv.setUint16(4, 20, true);           // version needed
      lv.setUint16(6, 0x0800, true);       // UTF-8 flag
      lv.setUint16(8, 0, true);            // compression: STORE
      lv.setUint16(10, ts.time, true);
      lv.setUint16(12, ts.date, true);
      lv.setUint32(14, crc, true);
      lv.setUint32(18, data.length, true); // compressed size
      lv.setUint32(22, data.length, true); // uncompressed size
      lv.setUint16(26, nameBytes.length, true);
      lv.setUint16(28, 0, true);           // extra len
      lfh.set(nameBytes, 30);

      localParts.push(lfh, data);

      // Central Directory Header (46 bytes + name)
      var cdh = new Uint8Array(46 + nameBytes.length);
      var cv = new DataView(cdh.buffer);
      cv.setUint32(0, 0x02014b50, true);
      cv.setUint16(4, 20, true);           // version made by
      cv.setUint16(6, 20, true);           // version needed
      cv.setUint16(8, 0x0800, true);       // UTF-8 flag
      cv.setUint16(10, 0, true);           // STORE
      cv.setUint16(12, ts.time, true);
      cv.setUint16(14, ts.date, true);
      cv.setUint32(16, crc, true);
      cv.setUint32(20, data.length, true);
      cv.setUint32(24, data.length, true);
      cv.setUint16(28, nameBytes.length, true);
      cv.setUint16(30, 0, true);
      cv.setUint16(32, 0, true);
      cv.setUint16(34, 0, true);
      cv.setUint16(36, 0, true);
      cv.setUint32(38, 0, true);
      cv.setUint32(42, offset, true);      // relative offset of local header
      cdh.set(nameBytes, 46);

      centralParts.push(cdh);
      offset += lfh.length + data.length;
      centralSize += cdh.length;
    }

    // End of Central Directory Record (22 bytes)
    var eocd = new Uint8Array(22);
    var ev = new DataView(eocd.buffer);
    ev.setUint32(0, 0x06054b50, true);
    ev.setUint16(4, 0, true);
    ev.setUint16(6, 0, true);
    ev.setUint16(8, entries.length, true);
    ev.setUint16(10, entries.length, true);
    ev.setUint32(12, centralSize, true);
    ev.setUint32(16, offset, true);
    ev.setUint16(20, 0, true);

    var totalLen = offset + centralSize + eocd.length;
    var result = new Uint8Array(totalLen);
    var pos = 0;
    for (var j = 0; j < localParts.length; j++) {
      result.set(localParts[j], pos);
      pos += localParts[j].length;
    }
    for (var k = 0; k < centralParts.length; k++) {
      result.set(centralParts[k], pos);
      pos += centralParts[k].length;
    }
    result.set(eocd, pos);
    return result;
  }

  function generateAutoloadTxt(payloadById, selectedIds, autoloadQueue, packTitle) {
    var lines = [
      "# PS5 Nexus " + (packTitle || "Custom Pack") + " - autoload.txt",
      "# Place nexus_autoloader/ on USB root (/mnt/usb0/) or /data/nexus_autoloader/",
      ""
    ];
    var activeSet = {};
    for (var i = 0; i < autoloadQueue.length; i++) {
      var item = autoloadQueue[i];
      var entry = payloadById[item.id];
      if (!entry) continue;
      activeSet[item.id] = true;
      lines.push(entry.filename);
      if (item.delay_ms > 0) lines.push("!" + item.delay_ms);
    }

    var manuals = [];
    for (var j = 0; j < selectedIds.length; j++) {
      var pid = selectedIds[j];
      if (!activeSet[pid] && payloadById[pid]) {
        manuals.push(payloadById[pid].filename);
      }
    }
    if (manuals.length) {
      lines.push("");
      lines.push("# Manual / alternate payloads (launch from PS5 Nexus Manager):");
      for (var m = 0; m < manuals.length; m++) lines.push("# " + manuals[m]);
    }
    return lines.join("\n") + "\n";
  }

  function findAutoloadConflicts(conflictGroups, autoloadQueue) {
    var active = {};
    for (var i = 0; i < autoloadQueue.length; i++) active[autoloadQueue[i].id] = true;
    var warnings = [];
    for (var g = 0; g < conflictGroups.length; g++) {
      var group = conflictGroups[g];
      var hit = [];
      for (var k = 0; k < group.ids.length; k++) {
        if (active[group.ids[k]]) hit.push(group.ids[k]);
      }
      if (hit.length > 1) {
        warnings.push({
          label: group.label,
          description: group.description,
          ids: hit
        });
      }
    }
    return warnings;
  }

  root.NexusZipBuilder = {
    crc32: crc32,
    buildZip: buildZip,
    generateAutoloadTxt: generateAutoloadTxt,
    findAutoloadConflicts: findAutoloadConflicts
  };

  if (typeof document === "undefined") return;

  // Browser application controller
  var state = {
    payloads: [],
    byId: {},
    icons: {},
    packs: [],
    conflictGroups: [],
    activePresetId: "base",
    category: "All",
    query: "",
    selected: {},       // id -> true
    autoloadQueue: [],  // [{ id, delay_ms }]
    busy: false
  };

  var CATEGORY_ORDER = [
    "System & Jailbreak",
    "Games",
    "Files & Saves",
    "Networking & Servers",
    "Monitoring & Debugging",
    "Loaders",
    "Utilities & Tools"
  ];

  function $(id) { return document.getElementById(id); }

  function sanitizeSlug(raw) {
    var cleaned = String(raw || "ps5-nexus-custom").toLowerCase().replace(/[^a-z0-9._-]+/g, "-").replace(/^-+|-+$/g, "");
    return cleaned || "ps5-nexus-custom";
  }

  function selectedList() {
    var out = [];
    for (var i = 0; i < state.payloads.length; i++) {
      if (state.selected[state.payloads[i].id]) out.push(state.payloads[i].id);
    }
    return out;
  }

  function applyPreset(presetId) {
    var found = null;
    for (var i = 0; i < state.packs.length; i++) {
      if (state.packs[i].id === presetId) { found = state.packs[i]; break; }
    }
    if (!found) return;
    state.activePresetId = presetId;
    state.selected = {};
    for (var j = 0; j < found.payload_ids.length; j++) {
      state.selected[found.payload_ids[j]] = true;
    }
    state.autoloadQueue = found.autoload.map(function (a) {
      return { id: a.id, delay_ms: Number(a.delay_ms || 0) };
    });
    $("packSlugInput").value = "ps5-nexus-" + presetId;
    renderAll();
  }

  function clearAll() {
    state.activePresetId = null;
    state.selected = {};
    state.autoloadQueue = [];
    $("packSlugInput").value = "ps5-nexus-custom";
    renderAll();
  }

  function toggleSelected(id) {
    state.activePresetId = null;
    if (state.selected[id]) {
      delete state.selected[id];
      state.autoloadQueue = state.autoloadQueue.filter(function (item) { return item.id !== id; });
    } else {
      state.selected[id] = true;
    }
    renderCatalog();
    renderBuilder();
    renderPresets();
  }

  function toggleAutoload(id) {
    if (!state.selected[id]) state.selected[id] = true;
    state.activePresetId = null;
    var idx = -1;
    for (var i = 0; i < state.autoloadQueue.length; i++) {
      if (state.autoloadQueue[i].id === id) { idx = i; break; }
    }
    if (idx >= 0) {
      state.autoloadQueue.splice(idx, 1);
    } else {
      var defDelay = (id === "kstuff-ng" || id === "etahen" || id === "onionhen") ? 2000 : 1000;
      state.autoloadQueue.push({ id: id, delay_ms: defDelay });
    }
    renderCatalog();
    renderBuilder();
    renderPresets();
  }

  function moveQueue(idx, delta) {
    var target = idx + delta;
    if (target < 0 || target >= state.autoloadQueue.length) return;
    var tmp = state.autoloadQueue[idx];
    state.autoloadQueue[idx] = state.autoloadQueue[target];
    state.autoloadQueue[target] = tmp;
    state.activePresetId = null;
    renderBuilder();
    renderPresets();
  }

  function renderPresets() {
    var rootEl = $("presetsGrid");
    rootEl.innerHTML = "";
    state.packs.forEach(function (pk) {
      var btn = document.createElement("div");
      btn.className = "preset-btn" + (state.activePresetId === pk.id ? " active" : "");
      btn.setAttribute("role", "button");
      btn.setAttribute("tabindex", "0");
      btn.onclick = function (e) {
        if (e.target.tagName === "A") return;
        applyPreset(pk.id);
      };
      btn.onkeydown = function (e) {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); applyPreset(pk.id); }
      };

      var linksHtml = "";
      if (pk.standalone_zip) {
        linksHtml += '<a href="' + RELEASE_BASE + "/" + pk.standalone_zip + '" target="_blank" rel="noopener">Standalone</a>';
      }
      if (pk.autoloader_zip) {
        linksHtml += '<a href="' + RELEASE_BASE + "/" + pk.autoloader_zip + '" target="_blank" rel="noopener">Autoloader</a>';
      }

      btn.innerHTML =
        '<div class="preset-top"><span class="preset-tier">' + escapeHtml(pk.tier) + '</span>' +
        '<span class="preset-count">' + pk.payload_ids.length + ' payloads</span></div>' +
        '<div class="preset-title">' + escapeHtml(pk.name) + "</div>" +
        '<div class="preset-desc">' + escapeHtml(pk.tagline) + "</div>" +
        (linksHtml ? '<div class="preset-links">Direct release: ' + linksHtml + "</div>" : "");

      rootEl.appendChild(btn);
    });
  }

  function renderCategories() {
    var bar = $("categoryFilters");
    bar.innerHTML = "";
    var cats = ["All"].concat(CATEGORY_ORDER);
    cats.forEach(function (cat) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "filter-pill" + (state.category === cat ? " active" : "");
      b.textContent = cat;
      b.onclick = function () {
        state.category = cat;
        renderCategories();
        renderCatalog();
      };
      bar.appendChild(b);
    });
  }

  function renderCatalog() {
    var rootEl = $("payloadSections");
    rootEl.innerHTML = "";
    var q = state.query.trim().toLowerCase();
    var autoMap = {};
    for (var i = 0; i < state.autoloadQueue.length; i++) autoMap[state.autoloadQueue[i].id] = true;

    var grouped = {};
    var shownCount = 0;
    state.payloads.forEach(function (p) {
      var cat = p.category || "Other";
      if (state.category !== "All" && cat !== state.category) return;
      if (q) {
        var hay = (p.name + " " + (p.description || "") + " " + p.id).toLowerCase();
        if (hay.indexOf(q) === -1) return;
      }
      if (!grouped[cat]) grouped[cat] = [];
      grouped[cat].push(p);
      shownCount++;
    });

    $("catalogCount").textContent = String(shownCount);

    var order = CATEGORY_ORDER.concat(Object.keys(grouped).filter(function (c) {
      return CATEGORY_ORDER.indexOf(c) === -1;
    }));

    order.forEach(function (cat) {
      var list = grouped[cat];
      if (!list || !list.length) return;
      var sec = document.createElement("div");
      sec.className = "category-group";
      var h = document.createElement("h3");
      h.textContent = cat + " (" + list.length + ")";
      sec.appendChild(h);

      var grid = document.createElement("div");
      grid.className = "category-grid";

      list.forEach(function (p) {
        var isSelected = !!state.selected[p.id];
        var isAuto = !!autoMap[p.id];
        var card = document.createElement("div");
        card.className = "payload-card" + (isSelected ? " selected" : "");

        var iconHtml = "";
        var iconSrc = p.icon_key && state.icons[p.icon_key];
        if (iconSrc) {
          iconHtml = '<img class="payload-icon" src="' + escapeAttr(iconSrc) + '" alt="" />';
        } else {
          iconHtml = '<div class="payload-icon">' + escapeHtml((p.name || "P").slice(0, 2).toUpperCase()) + "</div>";
        }

        card.innerHTML =
          '<div class="payload-head">' +
            iconHtml +
            '<div class="payload-meta">' +
              '<div class="payload-title-row">' +
                '<span class="payload-name" title="' + escapeAttr(p.name) + '">' + escapeHtml(p.name) + "</span>" +
                '<span class="payload-ver">' + escapeHtml(p.version || "") + "</span>" +
              "</div>" +
              '<p class="payload-desc" title="' + escapeAttr(p.description || "") + '">' + escapeHtml(p.description || "") + "</p>" +
            "</div>" +
          "</div>";

        var controls = document.createElement("div");
        controls.className = "payload-controls";

        var label = document.createElement("label");
        label.className = "check-label";
        var cb = document.createElement("input");
        cb.type = "checkbox";
        cb.checked = isSelected;
        cb.onchange = function () { toggleSelected(p.id); };
        label.appendChild(cb);
        label.appendChild(document.createTextNode(isSelected ? "Included" : "Include"));

        var autoBtn = document.createElement("button");
        autoBtn.type = "button";
        autoBtn.className = "autoload-toggle" + (isAuto ? " on" : "");
        autoBtn.textContent = isAuto ? "Autoload: ON" : "Autoload: OFF";
        autoBtn.onclick = function () { toggleAutoload(p.id); };

        controls.appendChild(label);
        controls.appendChild(autoBtn);
        card.appendChild(controls);
        grid.appendChild(card);
      });

      sec.appendChild(grid);
      rootEl.appendChild(sec);
    });
  }

  function renderBuilder() {
    var selIds = selectedList();
    $("selectedCount").textContent = String(selIds.length);
    $("autoloadCount").textContent = String(state.autoloadQueue.length);

    var conflicts = findAutoloadConflicts(state.conflictGroups, state.autoloadQueue);
    var cBox = $("conflictBox");
    if (conflicts.length) {
      cBox.hidden = false;
      cBox.innerHTML = conflicts.map(function (c) {
        var names = c.ids.map(function (id) { return (state.byId[id] && state.byId[id].name) || id; }).join(", ");
        return "<strong>Autoload conflict (" + escapeHtml(c.label) + "): " + escapeHtml(names) + "</strong>" + escapeHtml(c.description);
      }).join("<br>");
    } else {
      cBox.hidden = true;
      cBox.innerHTML = "";
    }

    var queueEl = $("autoloadQueue");
    queueEl.innerHTML = "";
    if (!state.autoloadQueue.length) {
      queueEl.innerHTML = '<div class="queue-empty">No payloads set to autoload on boot. Selected files will still be included for manual launch in PS5 Nexus Manager.</div>';
    } else {
      state.autoloadQueue.forEach(function (item, idx) {
        var entry = state.byId[item.id];
        var row = document.createElement("div");
        row.className = "queue-row";

        var nameSpan = document.createElement("span");
        nameSpan.className = "queue-name";
        nameSpan.textContent = (idx + 1) + ". " + ((entry && entry.name) || item.id);

        var delaySel = document.createElement("select");
        [0, 500, 1000, 2000].forEach(function (ms) {
          var opt = document.createElement("option");
          opt.value = String(ms);
          opt.textContent = ms === 0 ? "0ms" : "!" + ms;
          if (item.delay_ms === ms) opt.selected = true;
          delaySel.appendChild(opt);
        });
        delaySel.onchange = function () {
          item.delay_ms = Number(delaySel.value);
          updatePreview();
        };

        var upBtn = document.createElement("button");
        upBtn.type = "button";
        upBtn.className = "icon-btn";
        upBtn.textContent = "\u2191";
        upBtn.disabled = idx === 0;
        upBtn.onclick = function () { moveQueue(idx, -1); };

        var dnBtn = document.createElement("button");
        dnBtn.type = "button";
        dnBtn.className = "icon-btn";
        dnBtn.textContent = "\u2193";
        dnBtn.disabled = idx === state.autoloadQueue.length - 1;
        dnBtn.onclick = function () { moveQueue(idx, 1); };

        var rmBtn = document.createElement("button");
        rmBtn.type = "button";
        rmBtn.className = "icon-btn";
        rmBtn.textContent = "\u00d7";
        rmBtn.onclick = function () { toggleAutoload(item.id); };

        row.appendChild(nameSpan);
        row.appendChild(delaySel);
        row.appendChild(upBtn);
        row.appendChild(dnBtn);
        row.appendChild(rmBtn);
        queueEl.appendChild(row);
      });
    }

    updatePreview();

    var hasAny = selIds.length > 0 && !state.busy;
    $("dlStandaloneBtn").disabled = !hasAny;
    $("dlAutoloaderBtn").disabled = !hasAny;
    $("dlTxtBtn").disabled = !selIds.length || state.busy;
  }

  function updatePreview() {
    var selIds = selectedList();
    $("autoloadPreview").textContent = generateAutoloadTxt(state.byId, selIds, state.autoloadQueue, sanitizeSlug($("packSlugInput").value));
  }

  function renderAll() {
    renderPresets();
    renderCategories();
    renderCatalog();
    renderBuilder();
  }

  function setStatus(text, isError) {
    var toast = $("statusToast");
    if (!text) { toast.hidden = true; return; }
    toast.hidden = false;
    toast.className = "status-toast" + (isError ? " error" : "");
    toast.textContent = text;
  }

  function triggerDownload(blob, filename) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    setTimeout(function () {
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }, 1000);
  }

  async function buildAndDownloadZip(withAutoloader) {
    var selIds = selectedList();
    if (!selIds.length || state.busy) return;
    state.busy = true;
    setStatus("");
    $("progressWrap").hidden = false;
    renderBuilder();

    try {
      var files = [];
      var done = 0;
      var total = selIds.length;

      async function fetchOne(pid) {
        var entry = state.byId[pid];
        var resp = await fetch("./payloads/" + entry.filename);
        if (!resp.ok) throw new Error("Failed to fetch " + entry.filename + " (HTTP " + resp.status + ")");
        var buf = new Uint8Array(await resp.arrayBuffer());
        done++;
        var pct = Math.round((done * 100) / total);
        $("progressText").textContent = "Fetched " + done + " / " + total + " (" + entry.filename + ")";
        $("progressPct").textContent = pct + "%";
        $("progressFill").style.width = pct + "%";
        return { entry: entry, data: buf };
      }

      var fetched = await Promise.all(selIds.map(fetchOne));
      var prefix = withAutoloader ? "nexus_autoloader/" : "";
      for (var i = 0; i < fetched.length; i++) {
        files.push({ name: prefix + fetched[i].entry.filename, data: fetched[i].data });
      }

      var slug = sanitizeSlug($("packSlugInput").value);
      if (withAutoloader) {
        var txt = generateAutoloadTxt(state.byId, selIds, state.autoloadQueue, slug);
        files.push({ name: "nexus_autoloader/autoload.txt", data: encodeUtf8(txt) });
      }

      $("progressText").textContent = "Building ZIP archive...";
      var zipBytes = buildZip(files);
      var outName = withAutoloader ? (slug + "-autoloader.zip") : (slug + ".zip");
      triggerDownload(new Blob([zipBytes], { type: "application/zip" }), outName);
      setStatus("Ready: downloaded " + outName + " (" + (zipBytes.length / (1024 * 1024)).toFixed(2) + " MB).", false);
    } catch (err) {
      setStatus(err && err.message ? err.message : String(err), true);
    } finally {
      state.busy = false;
      $("progressWrap").hidden = true;
      renderBuilder();
    }
  }

  function escapeHtml(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function escapeAttr(s) { return escapeHtml(s); }

  async function init() {
    $("searchInput").oninput = function (e) {
      state.query = e.target.value || "";
      renderCatalog();
    };
    $("clearAllBtn").onclick = clearAll;
    $("dlStandaloneBtn").onclick = function () { buildAndDownloadZip(false); };
    $("dlAutoloaderBtn").onclick = function () { buildAndDownloadZip(true); };
    $("dlTxtBtn").onclick = function () {
      var selIds = selectedList();
      var txt = generateAutoloadTxt(state.byId, selIds, state.autoloadQueue, sanitizeSlug($("packSlugInput").value));
      triggerDownload(new Blob([txt], { type: "text/plain;charset=utf-8" }), "autoload.txt");
    };
    $("packSlugInput").oninput = updatePreview;

    try {
      var results = await Promise.all([
        fetch("./payloads_v2.json", { cache: "no-store" }).then(function (r) { return r.json(); }),
        fetch("./packs.json", { cache: "no-store" }).then(function (r) { return r.json(); }),
        fetch("./icons.json", { cache: "no-store" }).then(function (r) { return r.json(); }).catch(function () { return { icons: {} }; })
      ]);
      state.payloads = (results[0] && results[0].payloads) || [];
      state.payloads.forEach(function (p) { state.byId[p.id] = p; });
      state.packs = (results[1] && results[1].packs) || [];
      state.conflictGroups = (results[1] && results[1].conflict_groups) || [];
      state.icons = (results[2] && results[2].icons) || {};
      applyPreset("base");
    } catch (err) {
      setStatus("Failed to load mirror catalog: " + (err && err.message ? err.message : String(err)), true);
    }
  }

  init();
})(typeof globalThis !== "undefined" ? globalThis : this);
