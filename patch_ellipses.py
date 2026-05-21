"""
patch_ellipses.py — applies three canvas updates to index-standalone.html.

1. HITL      : single "Segmentation Overlay" button toggles AV PNG + OD ellipse + fovea dot
2. Annotator : human-looking rotated ellipses for OD and Fovea (both canvas instances)
3. Adjudicator: OD ellipses get distinct rotations; Fovea gets its own 4-layer overlay too
"""

from pathlib import Path

HTML = Path(__file__).parent / "index-standalone.html"
html = HTML.read_text(encoding="utf-8")
before = len(html)

ok = []
fail = []

def replace(label, old, new, count=1):
    global html
    found = html.count(old)
    if found == 0:
        fail.append(label)
        return
    html = html.replace(old, new, count)
    ok.append(f"{label}  ({found} instance{'s' if found>1 else ''})")

# ═══════════════════════════════════════════════════════════════════════════════
# 1 — HITL: add ids to OD ellipse + fovea circle
# ═══════════════════════════════════════════════════════════════════════════════
replace(
    "HITL OD ellipse id",
    '<ellipse cx="108.3" cy="233.7" rx="35.3" ry="30.7" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="1.5" stroke-dasharray="4,3"/>',
    '<ellipse id="hitl-od" cx="108.3" cy="233.7" rx="35.3" ry="30.7" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="1.5" stroke-dasharray="4,3"/>',
)
replace(
    "HITL fovea circle id",
    '<circle cx="267.5" cy="233.5" r="3.5" fill="rgba(255,220,0,.6)" stroke="#FFDC00" stroke-width="1.5"/>',
    '<circle id="hitl-fovea" cx="267.5" cy="233.5" r="3.5" fill="rgba(255,220,0,.6)" stroke="#FFDC00" stroke-width="1.5"/>',
)

# ═══════════════════════════════════════════════════════════════════════════════
# 2 — HITL: rename button → "Segmentation Overlay", wire to new JS fn
# ═══════════════════════════════════════════════════════════════════════════════
replace(
    "HITL toggle button rename",
    'id="av-toggle-btn" onclick="toggleAVOverlay()" style="background:rgba(14,165,233,.15);border:1px solid rgba(14,165,233,.4);border-radius:8px;padding:5px 10px;font-size:10.5px;color:var(--primary);cursor:pointer;font-family:\'JetBrains Mono\',monospace;user-select:none">AV Overlay ON</div>',
    'id="seg-overlay-btn" onclick="toggleSegOverlay()" style="background:rgba(14,165,233,.15);border:1px solid rgba(14,165,233,.4);border-radius:8px;padding:5px 10px;font-size:10.5px;color:var(--primary);cursor:pointer;font-family:\'JetBrains Mono\',monospace;user-select:none">Segmentation Overlay ON</div>',
)

# ═══════════════════════════════════════════════════════════════════════════════
# 3 — Replace old JS fn with new one that controls all three elements
# ═══════════════════════════════════════════════════════════════════════════════
OLD_JS = """function toggleAVOverlay() {
  const img = document.getElementById('av-overlay-img');
  const btn = document.getElementById('av-toggle-btn');
  if (!img) return;
  const on = img.style.opacity !== '0';
  img.style.opacity = on ? '0' : '1';
  btn.textContent = on ? 'AV Overlay OFF' : 'AV Overlay ON';
  btn.style.background = on ? 'rgba(255,255,255,.05)' : 'rgba(14,165,233,.15)';
  btn.style.borderColor = on ? 'rgba(255,255,255,.2)' : 'rgba(14,165,233,.4)';
  btn.style.color = on ? 'var(--t3)' : 'var(--primary)';
}"""

NEW_JS = """function toggleSegOverlay() {
  const img  = document.getElementById('av-overlay-img');
  const od   = document.getElementById('hitl-od');
  const fov  = document.getElementById('hitl-fovea');
  const btn  = document.getElementById('seg-overlay-btn');
  if (!img) return;
  const on = img.style.opacity !== '0';
  const next = on ? '0' : '1';
  img.style.opacity  = next;
  if (od)  od.style.opacity  = next;
  if (fov) fov.style.opacity = next;
  btn.textContent    = on ? 'Segmentation Overlay OFF' : 'Segmentation Overlay ON';
  btn.style.background  = on ? 'rgba(255,255,255,.05)' : 'rgba(14,165,233,.15)';
  btn.style.borderColor = on ? 'rgba(255,255,255,.2)'  : 'rgba(14,165,233,.4)';
  btn.style.color        = on ? 'var(--t3)'             : 'var(--primary)';
}"""

replace("HITL JS fn rename + extend", OLD_JS, NEW_JS)

# ═══════════════════════════════════════════════════════════════════════════════
# 4 — Annotator canvas: replace both instances of the plain OD+Macula ellipses
#     with human-looking rotated ellipses for OD and Fovea.
#     Using "Annotator 2" style consistently (same in admin view + annotator workspace).
#
#     OD  : wider horizontally, 5° CW tilt  — green (#10B981)
#     Fovea: taller than wide,  8° CCW tilt — indigo (#6366F1)
# ═══════════════════════════════════════════════════════════════════════════════

# ── admin view (12-space indent) ─────────────────────────────────────────────
replace(
    "Annotator admin-view ellipses → human-drawn",
    '            <ellipse cx="108.3" cy="233.7" rx="35.3" ry="30.7" fill="rgba(16,185,129,.18)" stroke="#10B981" stroke-width="2"/>\n'
    '            <ellipse cx="267.5" cy="233.5" rx="29.1" ry="25.1" fill="rgba(99,102,241,.18)" stroke="#6366F1" stroke-width="2"/>',
    # Optic Disc — Annotator 2 style: slightly wide + 5° tilt
    '            <ellipse cx="106.0" cy="236.0" rx="38.0" ry="28.5" fill="rgba(16,185,129,.18)" stroke="#10B981" stroke-width="2" transform="rotate(5,106,236)"/>\n'
    # Fovea — Annotator 2 style: taller than wide + 8° CCW tilt
    '            <ellipse cx="270.0" cy="235.0" rx="17.0" ry="24.0" fill="rgba(99,102,241,.18)" stroke="#6366F1" stroke-width="2" transform="rotate(-8,270,235)"/>',
)

# ── annotator workspace (10-space indent) ────────────────────────────────────
replace(
    "Annotator workspace ellipses → human-drawn",
    '          <ellipse cx="108.3" cy="233.7" rx="35.3" ry="30.7" fill="rgba(16,185,129,.18)" stroke="#10B981" stroke-width="2"/>\n'
    '          <ellipse cx="267.5" cy="233.5" rx="29.1" ry="25.1" fill="rgba(99,102,241,.18)" stroke="#6366F1" stroke-width="2"/>',
    '          <ellipse cx="106.0" cy="236.0" rx="38.0" ry="28.5" fill="rgba(16,185,129,.18)" stroke="#10B981" stroke-width="2" transform="rotate(5,106,236)"/>\n'
    '          <ellipse cx="270.0" cy="235.0" rx="17.0" ry="24.0" fill="rgba(99,102,241,.18)" stroke="#6366F1" stroke-width="2" transform="rotate(-8,270,235)"/>',
)

# ═══════════════════════════════════════════════════════════════════════════════
# 5 — Adjudicator canvas: replace OD block (add rotations) + append Fovea block
#
#   OD per annotator:
#     Ann1 (#FF6B6B): wider, 8° CCW
#     Ann2 (#4ECDC4): wide+flat, 5° CW    ← matches annotator view
#     Ann3 (#FFE66D): taller than wide, 3° CW
#     STAPLE (white): VascX consensus, no rotation
#
#   Fovea per annotator (new):
#     Ann1 (#FF6B6B): wide+short, 5° CCW
#     Ann2 (#4ECDC4): taller, 8° CCW      ← matches annotator view
#     Ann3 (#FFE66D): very wide+flat, 6° CW
#     STAPLE (white): consensus, no rotation
# ═══════════════════════════════════════════════════════════════════════════════
OLD_ADJ = (
    '            <ellipse cx="109.4" cy="230.8" rx="34.4" ry="29.8" fill="rgba(255,107,107,.15)" stroke="#FF6B6B" stroke-width="2" stroke-dasharray="5,3"/>\n'
    '            <ellipse cx="106.1" cy="235.1" rx="36.6" ry="32.0" fill="rgba(78,205,196,.15)" stroke="#4ECDC4" stroke-width="2" stroke-dasharray="5,3"/>\n'
    '            <ellipse cx="111.5" cy="231.2" rx="35.0" ry="30.4" fill="rgba(255,230,109,.12)" stroke="#FFE66D" stroke-width="2" stroke-dasharray="5,3"/>\n'
    '            <ellipse cx="108.3" cy="233.7" rx="35.3" ry="30.7" fill="rgba(255,255,255,.08)" stroke="white" stroke-width="2.5"/>'
)

NEW_ADJ = (
    # ── Optic Disc ────────────────────────────────────────────────────────────
    # Ann1: slightly off-center right, wider, 8° CCW
    '            <ellipse cx="109.4" cy="230.8" rx="34.4" ry="26.5" fill="rgba(255,107,107,.15)" stroke="#FF6B6B" stroke-width="2" stroke-dasharray="5,3" transform="rotate(-8,109.4,230.8)"/>\n'
    # Ann2: off-center left, extra wide, 5° CW — matches annotator view
    '            <ellipse cx="106.0" cy="236.0" rx="38.0" ry="28.5" fill="rgba(78,205,196,.15)" stroke="#4ECDC4" stroke-width="2" stroke-dasharray="5,3" transform="rotate(5,106,236)"/>\n'
    # Ann3: off-center right, taller than wide, 3° CW
    '            <ellipse cx="111.5" cy="231.2" rx="30.5" ry="36.0" fill="rgba(255,230,109,.12)" stroke="#FFE66D" stroke-width="2" stroke-dasharray="5,3" transform="rotate(3,111.5,231.2)"/>\n'
    # STAPLE: VascX consensus, no rotation, solid
    '            <ellipse cx="108.3" cy="233.7" rx="35.3" ry="30.7" fill="rgba(255,255,255,.08)" stroke="white" stroke-width="2.5"/>\n'
    # ── Fovea ─────────────────────────────────────────────────────────────────
    # Ann1: wide, short, 5° CCW
    '            <ellipse cx="265.0" cy="231.0" rx="23.0" ry="16.5" fill="rgba(255,107,107,.15)" stroke="#FF6B6B" stroke-width="2" stroke-dasharray="5,3" transform="rotate(-5,265,231)"/>\n'
    # Ann2: taller than wide, 8° CCW — matches annotator view
    '            <ellipse cx="270.0" cy="235.0" rx="17.0" ry="24.0" fill="rgba(78,205,196,.15)" stroke="#4ECDC4" stroke-width="2" stroke-dasharray="5,3" transform="rotate(-8,270,235)"/>\n'
    # Ann3: very wide, flat, 6° CW
    '            <ellipse cx="268.0" cy="232.0" rx="25.5" ry="15.0" fill="rgba(255,230,109,.12)" stroke="#FFE66D" stroke-width="2" stroke-dasharray="5,3" transform="rotate(6,268,232)"/>\n'
    # STAPLE: consensus, no rotation, solid
    '            <ellipse cx="267.5" cy="233.5" rx="21.0" ry="19.0" fill="rgba(255,255,255,.08)" stroke="white" stroke-width="2.5"/>'
)

replace("Adjudicator OD rotations + Fovea 4-layer", OLD_ADJ, NEW_ADJ)

# ═══════════════════════════════════════════════════════════════════════════════
# Write
# ═══════════════════════════════════════════════════════════════════════════════
HTML.write_text(html, encoding="utf-8")

print("✓ Patched:")
for m in ok:   print(f"    ✓  {m}")
if fail:
    print("✗ Failed:")
    for m in fail: print(f"    ✗  {m}")
print(f"\nHTML: {before:,} → {len(html):,} chars  (Δ{len(html)-before:+,})")
