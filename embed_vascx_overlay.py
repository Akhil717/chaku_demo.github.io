"""
embed_vascx_overlay.py — patches index-standalone.html with real VascX AV overlay.

Changes made (CHaksu_Presentation folder only):
  1. HITL canvas: remove fake SVG polygons/paths → real RGBA AV overlay PNG
                  wire "AV Overlay ON/OFF" toggle button to JS function
  2. Annotator canvas: hexagonal polygons → anatomically-correct ellipses
     (both admin-view and annotator-view instances)
  3. Adjudicator canvas: 4 hexagonal polygons → 4 overlapping ellipses
     (OD positions derived from VascX landmarks, slight per-annotator jitter)
  4. Sidebar region type labels: "polygon" → "ellipse" in annotator+adjudicator

Landmark source: /tmp/landmarks.json  (od_center, od_radius, fovea_center)
Overlay source:  /tmp/av_overlay_512.png (512×512 RGBA, arteries red, veins blue)
"""

import base64, re, json
from pathlib import Path

# ── paths ─────────────────────────────────────────────────────────────────────
ROOT   = Path(__file__).parent
HTML   = ROOT / "index-standalone.html"

OVERLAY_PNG  = Path("/tmp/av_overlay_512.png")
LANDMARKS    = Path("/tmp/landmarks.json")

# ── load overlay as base64 data URI ──────────────────────────────────────────
overlay_b64 = base64.b64encode(OVERLAY_PNG.read_bytes()).decode()
overlay_uri = f"data:image/png;base64,{overlay_b64}"
print(f"Overlay b64 length: {len(overlay_b64):,}")

# ── load landmarks → SVG coords (viewBox 0 0 440 440) ────────────────────────
lm = json.loads(LANDMARKS.read_text())
SVG = 440

od_cx   = lm["od_center"][0]   * SVG
od_cy   = lm["od_center"][1]   * SVG
od_r    = lm["od_radius"]      * SVG

fov_cx  = lm["fovea_center"][0] * SVG
fov_cy  = lm["fovea_center"][1] * SVG

od_rx, od_ry     = od_r * 1.15, od_r           # OD slightly wider
mac_rx, mac_ry   = od_r * 0.95, od_r * 0.82   # macula

def fmtf(v): return f"{v:.1f}"

print(f"OD  : cx={fmtf(od_cx)} cy={fmtf(od_cy)} rx={fmtf(od_rx)} ry={fmtf(od_ry)}")
print(f"Mac : cx={fmtf(fov_cx)} cy={fmtf(fov_cy)} rx={fmtf(mac_rx)} ry={fmtf(mac_ry)}")

# ── per-annotator jitter (fixed seed = reproducible) ─────────────────────────
jitters = [
    (+1.1,  -2.9,  -0.9),   # Annotator 1
    (-2.2,  +1.4,  +1.3),   # Annotator 2
    (+3.2,  -2.5,  -0.3),   # Annotator 3
    ( 0.0,   0.0,   0.0),   # STAPLE consensus (no jitter)
]
annotators = [
    ("Annotator 1", "#FF6B6B", "rgba(255,107,107,.15)", "5,3"),
    ("Annotator 2", "#4ECDC4", "rgba(78,205,196,.15)",  "5,3"),
    ("Annotator 3", "#FFE66D", "rgba(255,230,109,.12)", "5,3"),
    ("STAPLE",      "white",   "rgba(255,255,255,.08)", ""),
]

adj_ellipses = []
for (jx, jy, jr), (label, stroke, fill, dash) in zip(jitters, annotators):
    cx = od_cx + jx
    cy = od_cy + jy
    rx = od_rx + jr
    ry = od_ry + jr
    sw = "2.5" if label == "STAPLE" else "2"
    da = f' stroke-dasharray="{dash}"' if dash else ""
    adj_ellipses.append(
        f'            <ellipse cx="{fmtf(cx)}" cy="{fmtf(cy)}" rx="{fmtf(rx)}" ry="{fmtf(ry)}"'
        f' fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'
    )
adj_svg_block = "\n".join(adj_ellipses)

# ── read HTML ─────────────────────────────────────────────────────────────────
html = HTML.read_text(encoding="utf-8")
original_len = len(html)
print(f"HTML size: {original_len:,} chars")

# ═══════════════════════════════════════════════════════════════════════════════
# PATCH 1 — HITL canvas: remove fake SVG overlays, inject real AV overlay img
# ═══════════════════════════════════════════════════════════════════════════════
OLD_HITL_SVG = (
    '<svg viewBox="0 0 440 440" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none">\n'
    '          <polygon points="272,198 308,198 314,215 308,232 272,232 266,215" fill="rgba(255,255,255,.12)" stroke="white" stroke-width="2"/>\n'
    '          <polygon points="175,213 187,225 175,237 163,225" fill="rgba(255,220,0,.15)" stroke="#FFDC00" stroke-width="2"/>\n'
    '          <g stroke="#D44000" stroke-width="2.5" fill="none" opacity=".8">\n'
    '            <path d="M290,215 Q250,200 200,180 Q160,165 120,155"/>\n'
    '            <path d="M290,215 Q255,230 210,250 Q170,268 130,280"/>\n'
    '          </g>\n'
    '          <g stroke="#4FC3F7" stroke-width="1.5" fill="none" opacity=".5">\n'
    '            <path d="M290,215 Q260,222 235,240 Q210,258 185,270"/>\n'
    '            <path d="M290,215 Q265,205 240,198 Q215,190 190,185"/>\n'
    '          </g>\n'
    '        </svg>'
)

NEW_HITL_SVG = (
    f'<img id="av-overlay-img" src="{overlay_uri}"'
    ' style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;mix-blend-mode:screen;opacity:1;transition:opacity .35s"/>\n'
    '        <svg viewBox="0 0 440 440" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none">\n'
    # Optic disc ring (white dashed) from VascX landmarks
    f'          <ellipse cx="{fmtf(od_cx)}" cy="{fmtf(od_cy)}" rx="{fmtf(od_rx)}" ry="{fmtf(od_ry)}"'
    ' fill="none" stroke="rgba(255,255,255,.5)" stroke-width="1.5" stroke-dasharray="4,3"/>\n'
    # Fovea cross-hair
    f'          <circle cx="{fmtf(fov_cx)}" cy="{fmtf(fov_cy)}" r="3.5"'
    ' fill="rgba(255,220,0,.6)" stroke="#FFDC00" stroke-width="1.5"/>\n'
    '        </svg>'
)

if OLD_HITL_SVG in html:
    html = html.replace(OLD_HITL_SVG, NEW_HITL_SVG, 1)
    print("✓ HITL SVG overlay replaced")
else:
    print("✗ ERROR: HITL SVG block not found — check whitespace/content")

# ── wire the "AV Overlay ON" toggle button ───────────────────────────────────
OLD_AV_BTN = (
    '<div style="background:rgba(14,165,233,.15);border:1px solid rgba(14,165,233,.4);'
    'border-radius:8px;padding:5px 10px;font-size:10.5px;color:var(--primary);cursor:pointer;'
    'font-family:\'JetBrains Mono\',monospace">AV Overlay ON</div>'
)
NEW_AV_BTN = (
    '<div id="av-toggle-btn" onclick="toggleAVOverlay()" '
    'style="background:rgba(14,165,233,.15);border:1px solid rgba(14,165,233,.4);'
    'border-radius:8px;padding:5px 10px;font-size:10.5px;color:var(--primary);cursor:pointer;'
    'font-family:\'JetBrains Mono\',monospace;user-select:none">AV Overlay ON</div>'
)
if OLD_AV_BTN in html:
    html = html.replace(OLD_AV_BTN, NEW_AV_BTN, 1)
    print("✓ AV toggle button wired")
else:
    print("✗ ERROR: AV toggle button not found")

# ═══════════════════════════════════════════════════════════════════════════════
# PATCH 2 — Annotator canvas (both occurrences): hexagons → ellipses
# ═══════════════════════════════════════════════════════════════════════════════
OLD_AN_SVG = (
    '<polygon points="150,190 185,175 210,195 200,230 165,240 140,218" fill="rgba(16,185,129,.20)" stroke="#10B981" stroke-width="2"/>\n'
    '            <polygon points="250,240 278,228 295,248 280,268 255,265" fill="rgba(99,102,241,.20)" stroke="#6366F1" stroke-width="2"/>'
)
NEW_AN_SVG = (
    f'<ellipse cx="{fmtf(od_cx)}" cy="{fmtf(od_cy)}" rx="{fmtf(od_rx)}" ry="{fmtf(od_ry)}"'
    ' fill="rgba(16,185,129,.18)" stroke="#10B981" stroke-width="2"/>\n'
    f'            <ellipse cx="{fmtf(fov_cx)}" cy="{fmtf(fov_cy)}" rx="{fmtf(mac_rx)}" ry="{fmtf(mac_ry)}"'
    ' fill="rgba(99,102,241,.18)" stroke="#6366F1" stroke-width="2"/>'
)

count_an = html.count(OLD_AN_SVG)
if count_an > 0:
    html = html.replace(OLD_AN_SVG, NEW_AN_SVG)
    print(f"✓ Annotator polygons → ellipses  ({count_an} instances)")
else:
    print("✗ ERROR: Annotator polygon block not found")

# ═══════════════════════════════════════════════════════════════════════════════
# PATCH 3 — Adjudicator canvas: 4 hexagons → 4 anatomical ellipses
# ═══════════════════════════════════════════════════════════════════════════════
OLD_ADJ_SVG = (
    '<polygon points="150,188 186,173 212,194 202,231 165,241 138,217" fill="rgba(255,107,107,.12)" stroke="#FF6B6B" stroke-width="2" stroke-dasharray="5,3"/>\n'
    '            <polygon points="147,192 182,177 208,198 198,235 161,245 135,219" fill="rgba(78,205,196,.12)" stroke="#4ECDC4" stroke-width="2" stroke-dasharray="5,3"/>\n'
    '            <polygon points="153,185 188,170 215,192 204,228 167,238 141,215" fill="rgba(255,230,109,.10)" stroke="#FFE66D" stroke-width="2" stroke-dasharray="5,3"/>\n'
    '            <polygon points="150,190 186,175 211,195 201,230 165,240 139,217" fill="rgba(255,255,255,.08)" stroke="white" stroke-width="2.5"/>'
)
NEW_ADJ_SVG = adj_svg_block

if OLD_ADJ_SVG in html:
    html = html.replace(OLD_ADJ_SVG, NEW_ADJ_SVG, 1)
    print("✓ Adjudicator polygons → ellipses")
else:
    print("✗ ERROR: Adjudicator polygon block not found")

# ═══════════════════════════════════════════════════════════════════════════════
# PATCH 4 — region type labels: "polygon" → "ellipse" in annotator + adjudicator
#   (only for Optic Disc and Macula items — leave pathology items unchanged)
# ═══════════════════════════════════════════════════════════════════════════════
# Target: ri-tp cells next to Optic Disc / Macula in annotator panels
for region in ["Optic Disc", "Macula"]:
    old = f'<div class="ri-nm">{region}</div><div class="ri-tp">polygon</div>'
    new = f'<div class="ri-nm">{region}</div><div class="ri-tp">ellipse</div>'
    cnt = html.count(old)
    html = html.replace(old, new)
    print(f"✓ '{region}' type label: polygon → ellipse  ({cnt}×)")

# Adjudicator STAPLE region labels
for region in ["Optic Disc", "Vessel Region"]:
    old = f'<div class="ri-nm">{region}</div><div class="ri-tp">staple</div>'
    # These stay as 'staple' — no change needed
    pass

# ═══════════════════════════════════════════════════════════════════════════════
# PATCH 5 — inject toggleAVOverlay() JS before closing </script>
# ═══════════════════════════════════════════════════════════════════════════════
AV_JS = """
function toggleAVOverlay() {
  const img = document.getElementById('av-overlay-img');
  const btn = document.getElementById('av-toggle-btn');
  if (!img) return;
  const on = img.style.opacity !== '0';
  img.style.opacity = on ? '0' : '1';
  btn.textContent = on ? 'AV Overlay OFF' : 'AV Overlay ON';
  btn.style.background = on ? 'rgba(255,255,255,.05)' : 'rgba(14,165,233,.15)';
  btn.style.borderColor = on ? 'rgba(255,255,255,.2)' : 'rgba(14,165,233,.4)';
  btn.style.color = on ? 'var(--t3)' : 'var(--primary)';
}
"""

# Find last </script> before </body>
insert_point = html.rfind("</script>")
if insert_point != -1:
    html = html[:insert_point] + AV_JS + html[insert_point:]
    print("✓ toggleAVOverlay() JS injected")
else:
    print("✗ ERROR: </script> closing tag not found")

# ═══════════════════════════════════════════════════════════════════════════════
# Write output
# ═══════════════════════════════════════════════════════════════════════════════
HTML.write_text(html, encoding="utf-8")
print(f"\nDone — {HTML.name}  {original_len:,} → {len(html):,} chars (+{len(html)-original_len:,})")
