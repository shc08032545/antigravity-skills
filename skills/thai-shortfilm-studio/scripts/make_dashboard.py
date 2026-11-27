"""Single-file offline Production Dashboard generator (<prefix>_dashboard.html)."""
import json
from lib_drama import render, master, file_mode, char_file, asset_file, end_file, REF, COLS
import make_extras as X

FIX_PROMPTS = [
    ("หน้าไม่ตรงกับ sheet", "Keep the face, hairstyle and wardrobe identical to the reference image. Do not change the identity."),
    ("มีตัวหนังสือโผล่", "Remove every letter, number, sign and logo. Replace any text area with plain blank surface."),
    ("ภาพถูกตัด", "Full body from head to feet, with space above the head and below the feet."),
    ("นิ้วหรือแขนผิดปกติ", "Natural hands with five fingers each, relaxed arms at the sides."),
    ("ฉากมีคนโผล่", "Empty location, no people, no figures, no reflections of people."),
    ("มุมกล้อง variant เปลี่ยน", "Same camera position, same lens and same layout as the reference image; only the light and the stated details change."),
    ("สไตล์เหมือนภาพวาด/3D", "Photorealistic photograph, natural skin texture, no illustration, no 3D-render look."),
]


def build_dashboard_data(P, prefix, assets_text, thumb_text):
    fm = file_mode(P)
    hook = X.hook_check(P)

    assets = []
    k = 1
    for c in P["cast"]:
        assets.append(dict(
            name=f"{k:02d}_{c['id']}_sheet",
            group="Turnaround / Lineup (QA เท่านั้น)",
            use_in_video=False,
            detail=f"4 มุม + 3 สีหน้า ({c['expr']})",
            role=c["id"],
        ))
        assets.append(dict(
            name=f"{k+1:02d}_{c['id']}_ref",
            group="ตัวละคร (ใช้แนบในวิดีโอ)",
            use_in_video=True,
            detail=f"{c['role']} ({c['age']}) — เต็มตัวหน้าตรงตรงกับ sheet",
            role=c["id"],
        ))
        k += 2
    assets.append(dict(
        name=f"{k:02d}_LINEUP_height",
        group="Turnaround / Lineup (QA เท่านั้น)",
        use_in_video=False,
        detail=P["lineup_heights"],
        role="LINEUP",
    ))
    k += 1
    for suf, text in P["asset_images"]:
        is_prop = suf.startswith("PROP")
        is_extra = suf.endswith("_ref")
        grp = "Prop Sheets" if is_prop else ("ตัวละคร (ลุคเสริม)" if is_extra else "สถานที่ (Locations)")
        short = ("; ".join(text.split("scale):")[-1].split(";")[:3]).strip()[:160]
                 if is_prop else text.split(".")[0][:160])
        assets.append(dict(
            name=f"{k:02d}_{suf}",
            group=grp,
            use_in_video=True,
            detail=short,
            role="PROPS" if is_prop else ("EXTRA" if is_extra else "LOC"),
        ))
        k += 1

    scenes = []
    dialogues = []
    for sc in P["scenes"]:
        n = sc["num"]
        refs = []
        for ch in sc["chars"]:
            refs.append(dict(kind="char", label=ch, name=char_file(P, ch) if fm else REF[ch]))
        refs.append(dict(kind="loc", label="LOC", name=P["scene_loc_file"][n]))
        for suf in P.get("prop_slots", {}):
            if suf in P["scene_props"].get(n, ""):
                refs.append(dict(kind="prop", label="PROP", name=asset_file(P, suf)))
        if n > 1:
            refs.append(dict(kind="prev", label="PREV", name=end_file(n - 1) if fm else "@Image4"))

        shots_out = []
        for idx, (a, b, cam, act, spk, line) in enumerate(sc["shots"], 1):
            dur = round(b - a, 2)
            rate = round(len(COLS.findall(line)) / dur, 1) if line and dur > 0 else 0.0
            shots_out.append(dict(i=idx, a=a, b=b, dur=dur, cam=cam, act=act, spk=spk, line=line, rate=rate))
            if spk and line:
                dialogues.append(dict(scene=n, spk=spk, window=f"{a:.2f}-{b:.2f}s", line=line, rate=rate))

        scenes.append(dict(
            num=n,
            title=sc["title"],
            loc=sc["loc"],
            time=P["times"][n],
            beat=sc["beat"],
            chars=sc["chars"],
            refs=refs,
            end_name=end_file(n) if n < len(P["scenes"]) else None,
            shots=shots_out,
            prompt=render(sc, P),
            sfx=sc["sfx"],
            note=sc["note"],
        ))

    return dict(
        prefix=prefix,
        title_th=P["title_th"],
        title_en=P["title_en"],
        genre=P["genre"],
        logline=P["logline"],
        arc=P["arc"],
        grade_name=P["grade_name"],
        ref_mode=P.get("ref_mode", "file"),
        cast=[dict(id=c["id"], role=c["role"], age=c["age"], height=c["height"], file=char_file(P, c["id"])) for c in P["cast"]],
        master_lock=master(P),
        assets_prompt=assets_text,
        thumb_prompt=thumb_text or "",
        post=P.get("post"),
        assets=assets,
        fix_prompts=FIX_PROMPTS,
        scenes=scenes,
        dialogues=dialogues,
        hook=hook,
        checklist=P["checklist"],
    )


def build_dashboard(P, prefix, assets_text, thumb_text=""):
    data = build_dashboard_data(P, prefix, assets_text, thumb_text)
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return _TEMPLATE.replace("__TITLE__", f"{P['title_th']} — Production Dashboard").replace("__DATA__", payload)


_TEMPLATE = r"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>__TITLE__</title>
<style>
:root{
  --bg:#0c1118;--panel:#131a24;--panel2:#192230;--border:#253143;
  --text:#e8eef6;--muted:#93a4b8;--accent:#f59e0b;--accent2:#38bdf8;
  --ok:#22c55e;--warn:#f59e0b;--bad:#ef4444;--pill:#1e293b;
  --code:#0a0f16;
}
body.light{
  --bg:#f4f6f9;--panel:#ffffff;--panel2:#eef2f7;--border:#d8e0eb;
  --text:#0f172a;--muted:#526277;--accent:#d97706;--accent2:#0284c7;
  --ok:#16a34a;--warn:#d97706;--bad:#dc2626;--pill:#e2e8f0;
  --code:#f8fafc;
}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans Thai",sans-serif;background:var(--bg);color:var(--text);line-height:1.5;font-size:14px}
.wrap{max-width:1180px;margin:0 auto;padding:18px 16px 64px}
header{background:var(--panel);border:1px solid var(--border);border-radius:14px;padding:18px 20px;margin-bottom:14px}
.top-row{display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;align-items:flex-start}
h1{margin:0;font-size:22px;letter-spacing:-.2px}
.sub{color:var(--muted);font-size:13px;margin-top:4px}
.badges{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.badge{display:inline-flex;align-items:center;gap:5px;padding:3px 9px;border-radius:999px;font-size:12px;background:var(--pill);border:1px solid var(--border);color:var(--text)}
.badge.accent{border-color:rgba(245,158,11,.45);color:var(--accent)}
.badge.ok{border-color:rgba(34,197,94,.45);color:var(--ok)}
.badge.warn{border-color:rgba(245,158,11,.45);color:var(--warn)}
.badge.bad{border-color:rgba(239,68,68,.45);color:var(--bad)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(175px,1fr));gap:10px;margin-top:14px}
.stat{background:var(--panel2);border:1px solid var(--border);border-radius:10px;padding:10px 12px}
.stat .k{font-size:12px;color:var(--muted)}
.stat .v{font-size:18px;font-weight:700;margin-top:2px;font-variant-numeric:tabular-nums}
.pbar{height:6px;background:var(--border);border-radius:99px;overflow:hidden;margin-top:6px}
.pbar>span{display:block;height:100%;background:linear-gradient(90deg,var(--accent2),var(--ok));transition:width .25s}
.btn{cursor:pointer;border:1px solid var(--border);background:var(--panel2);color:var(--text);padding:7px 12px;border-radius:8px;font-size:13px;font-weight:600;display:inline-flex;align-items:center;gap:6px;transition:all .15s}
.btn:hover{border-color:var(--accent2)}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#111827}
.btn.primary:hover{filter:brightness(1.08)}
.btn.copied{background:var(--ok)!important;border-color:var(--ok)!important;color:#052e16!important}
.btn.sm{padding:5px 9px;font-size:12px}
.tabs{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px;position:sticky;top:0;z-index:10;background:var(--bg);padding:8px 0;border-bottom:1px solid var(--border)}
.tab{cursor:pointer;padding:8px 14px;border-radius:9px;border:1px solid var(--border);background:var(--panel);color:var(--muted);font-weight:600;font-size:13px}
.tab.active{background:var(--accent2);border-color:var(--accent2);color:#082f49}
.panel{display:none}
.panel.active{display:block}
.toolbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px}
.toolbar input,.toolbar select{background:var(--panel);border:1px solid var(--border);color:var(--text);padding:7px 10px;border-radius:8px;font-size:13px}
.card{background:var(--panel);border:1px solid var(--border);border-radius:12px;padding:15px 16px;margin-bottom:12px}
.card.done{border-color:rgba(34,197,94,.45)}
.card-head{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;align-items:flex-start}
.scene-num{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:8px;background:var(--panel2);border:1px solid var(--border);font-weight:800;font-size:14px;color:var(--accent)}
.title-wrap{display:flex;gap:10px;align-items:center}
.scene-title{font-size:16px;font-weight:700}
.scene-meta{font-size:12px;color:var(--muted)}
.actions{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.chk{display:inline-flex;align-items:center;gap:6px;font-size:12px;color:var(--muted);cursor:pointer;padding:4px 8px;border-radius:7px;background:var(--panel2);border:1px solid var(--border)}
.chk input{accent-color:var(--ok);cursor:pointer}
.refs{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.ref{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11.5px;padding:3px 8px;border-radius:6px;border:1px solid var(--border);background:var(--panel2)}
.ref.char{border-color:rgba(56,189,248,.45);color:var(--accent2)}
.ref.loc{border-color:rgba(245,158,11,.45);color:var(--accent)}
.ref.prop{border-color:rgba(168,85,247,.45);color:#c084fc}
.ref.prev{border-color:rgba(34,197,94,.4);color:var(--ok)}
.tbar{display:flex;gap:3px;height:28px;border-radius:8px;overflow:hidden;margin:10px 0 8px;background:var(--code);padding:3px;border:1px solid var(--border)}
.seg{display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;border-radius:5px;white-space:nowrap;overflow:hidden;padding:0 4px;cursor:default}
.seg.silent{background:rgba(148,163,184,.18);color:var(--muted)}
.seg.talk{background:rgba(56,189,248,.28);color:var(--text);border:1px solid rgba(56,189,248,.5)}
.dlgs{display:flex;flex-direction:column;gap:4px;margin:6px 0}
.dlg-row{display:flex;flex-wrap:wrap;gap:8px;align-items:baseline;font-size:13px;background:var(--panel2);padding:5px 9px;border-radius:7px}
.dlg-t{font-family:monospace;font-size:11.5px;color:var(--muted);min-width:80px}
.dlg-s{font-weight:700;color:var(--accent2);min-width:58px}
.dlg-r{margin-left:auto;font-family:monospace;font-size:11.5px;color:var(--muted)}
.dlg-r.tight{color:var(--warn);font-weight:700}
details{margin-top:8px}
summary{cursor:pointer;color:var(--muted);font-size:12.5px;font-weight:600;user-select:none}
pre{background:var(--code);border:1px solid var(--border);border-radius:9px;padding:12px;overflow:auto;font-size:12px;line-height:1.5;white-space:pre-wrap;word-break:break-word;max-height:420px;margin:8px 0 0}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{padding:8px 10px;border-bottom:1px solid var(--border);text-align:left;vertical-align:top}
th{color:var(--muted);font-size:12px;font-weight:700;background:var(--panel2)}
.hook-bar{position:relative;height:44px;background:var(--code);border:1px solid var(--border);border-radius:10px;display:flex;gap:3px;padding:4px;margin:14px 0 26px}
.marker{position:absolute;top:-6px;bottom:-22px;width:2px;pointer-events:none}
.marker span{position:absolute;bottom:0;left:4px;font-size:11px;font-weight:700;white-space:nowrap}
.warn-item{padding:9px 12px;border-radius:9px;margin-bottom:7px;border:1px solid var(--border);background:var(--panel2);display:flex;gap:8px;align-items:flex-start}
.warn-item.high{border-color:rgba(239,68,68,.55)}
.warn-item.medium{border-color:rgba(245,158,11,.55)}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px}
.asset-row{display:flex;gap:10px;align-items:flex-start;padding:8px 10px;border-bottom:1px solid var(--border)}
.asset-row:last-child{border-bottom:none}
.toast{position:fixed;bottom:18px;right:18px;background:var(--ok);color:#052e16;padding:9px 14px;border-radius:10px;font-weight:700;font-size:13px;opacity:0;transform:translateY(8px);transition:all .2s;pointer-events:none;z-index:99}
.toast.show{opacity:1;transform:translateY(0)}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="top-row">
      <div>
        <h1 id="h-title"></h1>
        <div class="sub" id="h-sub"></div>
        <div class="badges" id="h-badges"></div>
      </div>
      <div class="actions">
        <button class="btn sm" id="btn-theme">🌓 สลับธีม</button>
        <button class="btn sm" id="btn-reset">↺ รีเซ็ตติ๊ก</button>
      </div>
    </div>
    <div class="stats" id="h-stats"></div>
  </header>

  <nav class="tabs" id="tabs">
    <button class="tab active" data-tab="scenes">🎬 Scenes (15)</button>
    <button class="tab" data-tab="assets">🎨 Assets & QA</button>
    <button class="tab" data-tab="hook">⚡ Hook 3 วิแรก</button>
    <button class="tab" data-tab="bible">🔐 Master Lock & บทพูด</button>
    <button class="tab" data-tab="post">📣 ปก & โพสต์</button>
  </nav>

  <section id="tab-scenes" class="panel active"></section>
  <section id="tab-assets" class="panel"></section>
  <section id="tab-hook" class="panel"></section>
  <section id="tab-bible" class="panel"></section>
  <section id="tab-post" class="panel"></section>
</div>
<div class="toast" id="toast">คัดลอกแล้ว</div>

<script>
const D = __DATA__;
const KEY = "tss_dash_v1_" + D.prefix;
const loadState = () => { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch { return {}; } };
let S = loadState();
if (!S.scenes) S.scenes = {};
if (!S.ends) S.ends = {};
if (!S.assets) S.assets = {};
const saveState = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch {} };

const esc = s => String(s ?? "").replace(/[&<>"]/g, m => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[m]));
function toast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(el._t);
  el._t = setTimeout(() => el.classList.remove("show"), 1600);
}
async function copyText(text, btn, label="คัดลอกแล้ว") {
  try {
    await navigator.clipboard.writeText(text);
  } catch {
    const ta = document.createElement("textarea");
    ta.value = text; document.body.appendChild(ta); ta.select(); document.execCommand("copy"); ta.remove();
  }
  toast(label);
  if (btn) {
    const old = btn.textContent;
    btn.classList.add("copied"); btn.textContent = "✓ คัดลอกแล้ว";
    setTimeout(() => { btn.classList.remove("copied"); btn.textContent = old; }, 1300);
  }
}

function renderHeader() {
  document.getElementById("h-title").textContent = `${D.title_th} (${D.title_en})`;
  document.getElementById("h-sub").textContent = `${D.genre} • ${D.logline}`;
  const hg = D.hook.grade === "A" ? "ok" : (D.hook.grade === "B" ? "warn" : "bad");
  document.getElementById("h-badges").innerHTML = `
    <span class="badge accent">🎨 ${esc(D.grade_name)}</span>
    <span class="badge">⏱ ${D.scenes.length} ฉาก × 10.00s = ${D.scenes.length*10}s</span>
    <span class="badge">📁 โหมดอ้างอิง: ${esc(D.ref_mode)}</span>
    <span class="badge ${hg}">⚡ Hook Score: ${D.hook.score}/100 (Grade ${D.hook.grade})</span>
  `;
  const aDone = D.assets.filter(a => S.assets[a.name]).length;
  const sDone = D.scenes.filter(sc => S.scenes[sc.num]).length;
  const eDone = D.scenes.filter(sc => sc.end_name && S.ends[sc.num]).length;
  const eTot = D.scenes.filter(sc => sc.end_name).length;
  document.getElementById("h-stats").innerHTML = `
    <div class="stat"><div class="k">Assets QA ผ่านแล้ว</div><div class="v">${aDone} / ${D.assets.length}</div><div class="pbar"><span style="width:${(aDone/D.assets.length*100).toFixed(0)}%"></span></div></div>
    <div class="stat"><div class="k">Scenes เจนผ่านแล้ว</div><div class="v">${sDone} / ${D.scenes.length}</div><div class="pbar"><span style="width:${(sDone/D.scenes.length*100).toFixed(0)}%"></span></div></div>
    <div class="stat"><div class="k">เซฟเฟรมท้าย (SXX_END)</div><div class="v">${eDone} / ${eTot}</div><div class="pbar"><span style="width:${(eDone/Math.max(1,eTot)*100).toFixed(0)}%"></span></div></div>
    <div class="stat"><div class="k">Hook วิแรก (S01 พูดตอน)</div><div class="v">${D.hook.first_dlg_at !== null ? D.hook.first_dlg_at.toFixed(2)+'s' : 'ไม่มีบทพูด'}</div><div class="k" style="margin-top:4px">เป้า TikTok: ≤ 1.50s</div></div>
  `;
}

let fStatus = "all", fChar = "all", fQuery = "";
function renderScenes() {
  const el = document.getElementById("tab-scenes");
  const chars = D.cast.map(c => c.id);
  const filtered = D.scenes.filter(sc => {
    if (fStatus === "todo" && S.scenes[sc.num]) return false;
    if (fStatus === "done" && !S.scenes[sc.num]) return false;
    if (fChar !== "all" && !sc.chars.includes(fChar)) return false;
    if (fQuery && !(sc.title + " " + sc.loc + " " + sc.prompt).toLowerCase().includes(fQuery.toLowerCase())) return false;
    return true;
  });

  el.innerHTML = `
    <div class="toolbar">
      <input id="q-search" type="search" placeholder="ค้นหาฉาก / บทพูด / สถานที่..." value="${esc(fQuery)}" style="flex:1;min-width:200px" />
      <select id="q-status">
        <option value="all" ${fStatus==="all"?"selected":""}>ทุกสถานะ (${D.scenes.length})</option>
        <option value="todo" ${fStatus==="todo"?"selected":""}>ยังไม่เสร็จ</option>
        <option value="done" ${fStatus==="done"?"selected":""}>เจนผ่านแล้ว</option>
      </select>
      <select id="q-char">
        <option value="all">ตัวละครทั้งหมด</option>
        ${chars.map(c => `<option value="${c}" ${fChar===c?"selected":""}>${c}</option>`).join("")}
      </select>
    </div>
    <div id="scene-list"></div>
  `;
  document.getElementById("q-search").oninput = e => { fQuery = e.target.value; renderScenes(); };
  document.getElementById("q-status").onchange = e => { fStatus = e.target.value; renderScenes(); };
  document.getElementById("q-char").onchange = e => { fChar = e.target.value; renderScenes(); };

  const list = document.getElementById("scene-list");
  filtered.forEach(sc => {
    const done = !!S.scenes[sc.num];
    const endDone = !!S.ends[sc.num];
    const card = document.createElement("div");
    card.className = "card" + (done ? " done" : "");
    const segs = sc.shots.map(sh => {
      const pct = (sh.dur / 10 * 100).toFixed(2);
      const cls = sh.spk ? "talk" : "silent";
      const lbl = sh.spk ? `${sh.spk} (${sh.dur}s)` : `เงียบ ${sh.dur}s`;
      return `<div class="seg ${cls}" style="width:${pct}%" title="Shot ${sh.i} (${sh.a.toFixed(2)}-${sh.b.toFixed(2)}s): ${esc(sh.line || sh.act)}">${lbl}</div>`;
    }).join("");
    const dlgs = sc.shots.filter(sh => sh.spk).map(sh => `
      <div class="dlg-row">
        <span class="dlg-t">${sh.a.toFixed(2)}-${sh.b.toFixed(2)}s</span>
        <span class="dlg-s">${esc(sh.spk)}</span>
        <span>“${esc(sh.line)}”</span>
        <span class="dlg-r ${sh.rate > 8.5 ? 'tight' : ''}">${sh.rate.toFixed(1)} ก-ฮ/วิ</span>
      </div>
    `).join("");

    card.innerHTML = `
      <div class="card-head">
        <div class="title-wrap">
          <div class="scene-num">${String(sc.num).padStart(2,"0")}</div>
          <div>
            <div class="scene-title">${esc(sc.title)}</div>
            <div class="scene-meta">${esc(sc.time)} • ${esc(sc.loc)} • อารมณ์: ${esc(sc.beat)} • แนบ ${sc.refs.length} รูป</div>
          </div>
        </div>
        <div class="actions">
          <label class="chk"><input type="checkbox" class="cb-done" ${done?"checked":""}/> เจนผ่าน</label>
          ${sc.end_name ? `<label class="chk"><input type="checkbox" class="cb-end" ${endDone?"checked":""}/> เซฟ ${sc.end_name}</label>` : ""}
          <button class="btn primary sm btn-copy">📋 Copy Scene ${String(sc.num).padStart(2,"0")}</button>
        </div>
      </div>
      <div class="refs">
        ${sc.refs.map(r => `<span class="ref ${r.kind}">${esc(r.label)}: ${esc(r.name)}</span>`).join("")}
      </div>
      <div class="tbar">${segs}</div>
      <div class="dlgs">${dlgs || '<div class="scene-meta">ฉากนี้ไม่มีบทพูด (ใช้ภาพและเสียงธรรมชาติ)</div>'}</div>
      <details>
        <summary>ดู Prompt เต็มของ Scene ${String(sc.num).padStart(2,"0")}</summary>
        <pre>${esc(sc.prompt)}</pre>
      </details>
    `;
    card.querySelector(".btn-copy").onclick = e => copyText(sc.prompt, e.currentTarget, `คัดลอก Scene ${String(sc.num).padStart(2,"0")} แล้ว`);
    card.querySelector(".cb-done").onchange = e => { S.scenes[sc.num] = e.target.checked; saveState(); renderHeader(); renderScenes(); };
    const cbEnd = card.querySelector(".cb-end");
    if (cbEnd) cbEnd.onchange = e => { S.ends[sc.num] = e.target.checked; saveState(); renderHeader(); };
    list.appendChild(card);
  });
}

function renderAssets() {
  const el = document.getElementById("tab-assets");
  const groups = [...new Set(D.assets.map(a => a.group))];
  el.innerHTML = `
    <div class="card">
      <div class="card-head">
        <div>
          <div class="scene-title">Master Assets Prompt (${D.assets.length} รูป)</div>
          <div class="scene-meta">ส่งให้ Google Flow Agent เจนและตั้งชื่อทุกใบเก็บไว้ในโปรเจกต์ก่อนเริ่ม Scene 01</div>
        </div>
        <button class="btn primary" id="copy-assets">📋 Copy Assets Master Prompt</button>
      </div>
      <details style="margin-top:10px"><summary>ดูข้อความ Master Assets Prompt เต็ม</summary><pre>${esc(D.assets_prompt)}</pre></details>
    </div>
    <div class="grid2">
      <div class="card">
        <div class="scene-title" style="margin-bottom:8px">รายการตรวจ Asset ทีละรูป (ติ๊กเก็บสถานะได้)</div>
        ${groups.map(g => `
          <div style="font-size:12px;font-weight:700;color:var(--accent);margin:10px 0 4px">${esc(g)}</div>
          ${D.assets.filter(a => a.group === g).map(a => `
            <div class="asset-row">
              <input type="checkbox" class="cb-asset" data-name="${esc(a.name)}" ${S.assets[a.name]?"checked":""} style="margin-top:4px;accent-color:var(--ok)" />
              <div style="flex:1">
                <div><code>${esc(a.name)}</code> <span class="badge ${a.use_in_video?'ok':'warn'}" style="font-size:11px;padding:1px 6px">${a.use_in_video?'ใช้แนบในวิดีโอ':'QA เท่านั้น ห้ามแนบ'}</span></div>
                <div class="scene-meta">${esc(a.detail)}</div>
              </div>
              <button class="btn sm btn-cname" data-name="${esc(a.name)}">Copy ชื่อ</button>
            </div>
          `).join("")}
        `).join("")}
      </div>
      <div class="card">
        <div class="scene-title" style="margin-bottom:8px">คำสั่งแก้ด่วนเมื่อรูปไม่ผ่าน QA</div>
        <div class="scene-meta" style="margin-bottom:10px">กด Copy แล้ววางต่อท้ายคำสั่งเจนซ้ำเฉพาะรูปที่เพี้ยน</div>
        ${D.fix_prompts.map(([k, v], i) => `
          <div class="asset-row" style="align-items:center">
            <div style="flex:1">
              <div style="font-weight:700;font-size:13px">${esc(k)}</div>
              <div class="scene-meta" style="font-family:monospace">${esc(v)}</div>
            </div>
            <button class="btn sm btn-fix" data-i="${i}">Copy</button>
          </div>
        `).join("")}
      </div>
    </div>
  `;
  document.getElementById("copy-assets").onclick = e => copyText(D.assets_prompt, e.currentTarget, "คัดลอก Assets Master Prompt แล้ว");
  el.querySelectorAll(".cb-asset").forEach(cb => cb.onchange = e => { S.assets[e.target.dataset.name] = e.target.checked; saveState(); renderHeader(); });
  el.querySelectorAll(".btn-cname").forEach(b => b.onclick = e => copyText(e.currentTarget.dataset.name, e.currentTarget, `คัดลอกชื่อ ${e.currentTarget.dataset.name} แล้ว`));
  el.querySelectorAll(".btn-fix").forEach(b => b.onclick = e => copyText(D.fix_prompts[+e.currentTarget.dataset.i][1], e.currentTarget));
}

function renderHook() {
  const el = document.getElementById("tab-hook");
  const H = D.hook;
  const s1 = D.scenes[0];
  const hg = H.grade === "A" ? "ok" : (H.grade === "B" ? "warn" : "bad");
  const segs = s1.shots.map(sh => {
    const pct = (sh.dur / 10 * 100).toFixed(2);
    const cls = sh.spk ? "talk" : "silent";
    return `<div class="seg ${cls}" style="width:${pct}%">S1.${sh.i} (${sh.a.toFixed(1)}-${sh.b.toFixed(1)}s)</div>`;
  }).join("");

  el.innerHTML = `
    <div class="card">
      <div class="card-head">
        <div>
          <div class="scene-title">⚡ ตัวตรวจ Hook 3 วินาทีแรก & จังหวะการดูจบ (TikTok / Reels / Shorts)</div>
          <div class="scene-meta">ตรวจเวลาเปิดบทพูดแรกของ Scene 01, จังหวะการตัดช็อต และความเร็วพูดตลอด 150 วินาที</div>
        </div>
        <span class="badge ${hg}" style="font-size:15px;padding:6px 14px">คะแนน ${H.score}/100 (Grade ${H.grade})</span>
      </div>
      <div class="stats" style="margin-top:12px">
        <div class="stat"><div class="k">ช็อตแรกตัดที่</div><div class="v">${H.first_cut.toFixed(2)}s</div><div class="k">แนะนำ ≤ 2.00s</div></div>
        <div class="stat"><div class="k">บทพูดแรกเริ่มที่</div><div class="v">${H.first_dlg_at !== null ? H.first_dlg_at.toFixed(2)+'s' : 'ไม่มี'}</div><div class="k">แนะนำ ≤ 1.50s</div></div>
        <div class="stat"><div class="k">ความยาวช็อตเฉลี่ยทั้งเรื่อง</div><div class="v">${H.avg_shot.toFixed(2)}s</div><div class="k">เป้าหนังสั้น: 1.6–2.4s</div></div>
        <div class="stat"><div class="k">ความเร็วพูดสูงสุด</div><div class="v">${H.max_rate.rate.toFixed(1)} ก-ฮ/วิ</div><div class="k">Scene ${String(H.max_rate.scene).padStart(2,'0')} (เพดาน 9.0)</div></div>
      </div>

      <div style="margin-top:16px;font-weight:700;font-size:13px">ไทม์ไลน์ Scene 01 (0.00s → 10.00s) เทียบเส้นตัดสินใจคนดู 1.5s และ 3.0s</div>
      <div class="hook-bar">
        ${segs}
        <div class="marker" style="left:15%;background:var(--warn)"><span style="color:var(--warn)">1.5s เป้าเปิดพูด</span></div>
        <div class="marker" style="left:30%;background:var(--bad)"><span style="color:var(--bad)">3.0s เส้นตัดฟีด</span></div>
      </div>
      ${H.first_dlg_line ? `<div class="dlg-row"><span class="dlg-t">${H.first_dlg_at.toFixed(2)}s</span><span class="dlg-s">${esc(H.first_dlg_spk)}</span><span>ประโยคเปิด: “${esc(H.first_dlg_line)}”</span></div>` : ""}

      <div style="margin-top:14px;font-weight:700;font-size:13px">ผลการตรวจ & คำแนะนำ</div>
      <div style="margin-top:6px">
        ${H.warnings.length ? H.warnings.map(([sev, msg]) => `
          <div class="warn-item ${sev}">
            <span>${sev==="high"?"🔴":sev==="medium"?"🟡":"🔵"}</span>
            <span>${esc(msg)}</span>
          </div>
        `).join("") : '<div class="warn-item" style="border-color:rgba(34,197,94,.5)">🟢 ผ่านเกณฑ์ Hook & Pacing ทุกข้อ</div>'}
        ${H.tips.length ? `<div style="margin-top:10px;padding:10px 12px;border-radius:9px;background:var(--panel2);border:1px solid var(--border)"><div style="font-weight:700;font-size:12.5px;color:var(--accent2);margin-bottom:4px">💡 แนวทางปรับให้ดึงคนดูอยู่หมัดขึ้น</div><ul style="margin:0;padding-left:18px">${H.tips.map(t=>`<li>${esc(t)}</li>`).join("")}</ul></div>` : ""}
      </div>
    </div>

    <div class="card">
      <div class="scene-title" style="margin-bottom:10px">ตารางจังหวะรายฉาก (15 Scenes)</div>
      <div style="overflow:auto">
        <table>
          <thead><tr><th>Scene</th><th>ชื่อฉาก</th><th>จำนวนช็อต</th><th>เปิดพูดที่</th><th>ช็อตยาวสุด</th><th>ความเร็วพูดสูงสุด</th><th>อารมณ์</th></tr></thead>
          <tbody>
            ${H.per_scene.map(r => `
              <tr>
                <td><strong>${String(r.num).padStart(2,"0")}</strong></td>
                <td>${esc(r.title)}</td>
                <td>${r.shots}</td>
                <td>${r.first_dlg !== null ? r.first_dlg.toFixed(2)+"s" : "เงียบทั้งฉาก"}</td>
                <td style="${r.longest_shot>3.8?'color:var(--warn);font-weight:700':''}">${r.longest_shot.toFixed(2)}s</td>
                <td style="${r.max_rate>8.5?'color:var(--warn);font-weight:700':''}">${r.max_rate>0?r.max_rate.toFixed(1)+' ก-ฮ/วิ':'—'}</td>
                <td>${esc(r.beat)}</td>
              </tr>
            `).join("")}
          </tbody>
        </table>
      </div>
    </div>
  `;
}

function renderBible() {
  const el = document.getElementById("tab-bible");
  const allDlgText = D.dialogues.map(d => `S${String(d.scene).padStart(2,"0")} [${d.window}] ${d.spk}: ${d.line}`).join("\n");
  el.innerHTML = `
    <div class="card">
      <div class="card-head">
        <div>
          <div class="scene-title">Master Lock (ใช้คุมทั้งโปรเจกต์)</div>
          <div class="scene-meta">วางใน Project Instructions หรือใช้เทียบความต่อเนื่องทั้ง 15 ฉาก</div>
        </div>
        <button class="btn primary" id="copy-master">📋 Copy Master Lock</button>
      </div>
      <pre>${esc(D.master_lock)}</pre>
    </div>
    <div class="card">
      <div class="card-head" style="margin-bottom:10px">
        <div>
          <div class="scene-title">Dialogue Sheet (${D.dialogues.length} บรรทัด)</div>
          <div class="scene-meta">ตรวจความต่อเนื่องน้ำเสียง คำลงท้าย และความเร็วพูดไทย</div>
        </div>
        <button class="btn" id="copy-dlgs">📋 Copy บทพูดทั้งหมด</button>
      </div>
      <div style="overflow:auto">
        <table>
          <thead><tr><th>Scene</th><th>ผู้พูด</th><th>เวลา</th><th>บทพูดไทย</th><th>อัตราพูด</th></tr></thead>
          <tbody>
            ${D.dialogues.map(d => `
              <tr>
                <td><strong>${String(d.scene).padStart(2,"0")}</strong></td>
                <td>${esc(d.spk)}</td>
                <td style="font-family:monospace">${esc(d.window)}</td>
                <td>${esc(d.line)}</td>
                <td style="font-family:monospace;${d.rate>8.5?'color:var(--warn);font-weight:700':''}">${d.rate.toFixed(1)}/วิ</td>
              </tr>
            `).join("")}
          </tbody>
        </table>
      </div>
    </div>
  `;
  document.getElementById("copy-master").onclick = e => copyText(D.master_lock, e.currentTarget, "คัดลอก Master Lock แล้ว");
  document.getElementById("copy-dlgs").onclick = e => copyText(allDlgText, e.currentTarget, "คัดลอกบทพูดทั้งหมดแล้ว");
}

function renderPost() {
  const el = document.getElementById("tab-post");
  const P = D.post || {};
  const cap = (P.caption || []).join("\n");
  el.innerHTML = `
    <div class="card">
      <div class="card-head">
        <div>
          <div class="scene-title">ภาพปก T2 Thumbnail Prompt (9:16)</div>
          <div class="scene-meta">ดึง asset ตามชื่อที่ตั้งไว้ในโปรเจกต์เหมือนกล่อง scene</div>
        </div>
        <button class="btn primary" id="copy-thumb">📋 Copy Thumbnail Prompt</button>
      </div>
      <pre>${esc(D.thumb_prompt || "ไม่มีข้อมูลภาพปก")}</pre>
    </div>
    ${D.post ? `
    <div class="grid2">
      <div class="card">
        <div class="scene-title" style="margin-bottom:8px">ชื่อคลิป (เลือก 1)</div>
        ${P.titles.map((t,i) => `
          <div class="asset-row" style="align-items:center">
            <div style="flex:1">${i+1}. ${esc(t)}</div>
            <button class="btn sm btn-title" data-i="${i}">Copy</button>
          </div>
        `).join("")}
        <div class="scene-title" style="margin:14px 0 6px">แคปชั่น</div>
        <pre style="max-height:200px">${esc(cap)}</pre>
        <div style="margin-top:8px"><button class="btn sm primary" id="copy-cap">📋 Copy แคปชั่น</button></div>
      </div>
      <div class="card">
        <div class="scene-title" style="margin-bottom:6px">แฮชแท็ก (ชุดเต็ม)</div>
        <pre>${esc(P.hashtags_full)}</pre>
        <div style="margin:8px 0 14px"><button class="btn sm" id="copy-hfull">📋 Copy ชุดเต็ม</button></div>
        <div class="scene-title" style="margin-bottom:6px">ชุดสั้นสำหรับ TikTok (5 ตัว)</div>
        <pre>${esc(P.hashtags_short)}</pre>
        <div style="margin:8px 0 14px"><button class="btn sm" id="copy-hshort">📋 Copy ชุดสั้น</button></div>
        <div class="scene-title" style="margin-bottom:6px">ข้อควรระวังตอนโพสต์</div>
        <ul style="margin:0;padding-left:18px;color:var(--muted)">
          ${(P.cautions||[]).map(c => `<li>${esc(c)}</li>`).join("")}
          <li><strong>กดติดป้ายเนื้อหาที่สร้างด้วย AI ในหน้าอัปโหลดของแพลตฟอร์ม</strong></li>
        </ul>
      </div>
    </div>` : ""}
  `;
  document.getElementById("copy-thumb").onclick = e => copyText(D.thumb_prompt, e.currentTarget, "คัดลอก Thumbnail Prompt แล้ว");
  if (D.post) {
    el.querySelectorAll(".btn-title").forEach(b => b.onclick = e => copyText(P.titles[+e.currentTarget.dataset.i], e.currentTarget));
    document.getElementById("copy-cap").onclick = e => copyText(cap, e.currentTarget, "คัดลอกแคปชั่นแล้ว");
    document.getElementById("copy-hfull").onclick = e => copyText(P.hashtags_full, e.currentTarget);
    document.getElementById("copy-hshort").onclick = e => copyText(P.hashtags_short, e.currentTarget);
  }
}

document.querySelectorAll(".tab").forEach(t => t.onclick = () => {
  document.querySelectorAll(".tab").forEach(x => x.classList.remove("active"));
  document.querySelectorAll(".panel").forEach(x => x.classList.remove("active"));
  t.classList.add("active");
  document.getElementById("tab-" + t.dataset.tab).classList.add("active");
});
document.getElementById("btn-theme").onclick = () => {
  document.body.classList.toggle("light");
  S.light = document.body.classList.contains("light");
  saveState();
};
document.getElementById("btn-reset").onclick = () => {
  if (!confirm("รีเซ็ตการติ๊กสถานะทั้งหมดของเรื่องนี้?")) return;
  S = { scenes: {}, ends: {}, assets: {}, light: S.light };
  saveState();
  renderHeader(); renderScenes(); renderAssets();
};
if (S.light) document.body.classList.add("light");
renderHeader(); renderScenes(); renderAssets(); renderHook(); renderBible(); renderPost();
</script>
</body>
</html>
"""
