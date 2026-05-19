# CHaksuAI Presentation — Full Build Prompt

## Task

Create a single HTML file at:
```
/Users/ak_yaduvanshi/Desktop/chaksu-workspace/CHaksu_Presentation/index.html
```

This is a **3-screen sequential presentation** for CHaksuAI — a clinical-grade retinal AI annotation platform. Use the reference file `/Users/ak_yaduvanshi/Desktop/chaksu-workspace/chaksu-dashboards.html` for the dashboard content (Screen 3), but **do NOT modify that file**.

Assets already in the `CHaksu_Presentation/` folder:
- `./chaksu-logo.jpeg` — eye icon logo (dark navy circle, cyan eye)
- `./real.png` — real retinal fundus photograph

---

## Design System Tokens (Variant A — Clinical Premium)

```css
:root {
  --base:#07090F; --card:#0D1525; --elev:#132035;
  --overlay:#1A2D45; --modal:#223655; --sidebar:#0B1E38;
  --primary:#0EA5E9; --ph:#38BDF8; --pm:rgba(14,165,233,.10);
  --grad:linear-gradient(90deg,#0EA5E9,#38BDF8);
  --success:#10B981; --warning:#F59E0B; --error:#F43F5E; --info:#6366F1;
  --t1:#F0F4F8; --t2:#94A3B8; --t3:#64748B; --t4:#475569;
  --border:rgba(255,255,255,.07);
  --r-up:#0EA5E9; --r-an:#10B981; --r-ht:#F59E0B;
  --r-ad:#8B5CF6; --r-ai:#EC4899; --r-adm:#64748B;
}
```

Fonts: `Plus Jakarta Sans` (headings, weights 300–800), `DM Sans` (body), `JetBrains Mono` (labels/mono)

Glassmorphism: `backdrop-filter:blur(12px)`, `border:1px solid rgba(255,255,255,.07)`, `border-radius:18px`

Ambient background:
- Grid overlay: `rgba(14,165,233,.04)` at 48px
- Blob 1: 500×500px, `radial-gradient(circle,rgba(14,165,233,.18),transparent 70%)`, top-right
- Blob 2: 440×440px, `radial-gradient(circle,rgba(167,139,250,.12),transparent 70%)`, bottom-left
- Both blobs: `filter:blur(88px)`, `animation:drift 22s ease-in-out infinite alternate`

---

## Screen Architecture

```
html, body { height:100%; overflow:hidden; background:#07090F; }

.screen {
  position: fixed;
  inset: 0;
  display: none;
  z-index: 1;
}
.screen.active { display: flex; }

#screen-1 { flex-direction: column; align-items: center; justify-content: center; overflow-y: auto; }
#screen-2 { flex-direction: column; align-items: center; justify-content: center; overflow: hidden; }
#screen-3 { flex-direction: column; overflow: hidden; }
```

### Global Navigation (visible on screens 1 and 2 only)

```html
<div id="global-nav">
  <button class="gnav-btn" id="btn-back" onclick="goToScreen(currentScreen-1)">← Back</button>
  <div class="gnav-dots">
    <div class="gdot active" onclick="goToScreen(1)"></div>
    <div class="gdot" onclick="goToScreen(2)"></div>
    <div class="gdot" onclick="goToScreen(3)"></div>
  </div>
  <button class="gnav-btn" id="btn-next" onclick="goToScreen(currentScreen+1)">Next →</button>
</div>
```

Nav CSS:
```css
#global-nav {
  position:fixed; bottom:28px; left:50%; transform:translateX(-50%);
  z-index:200; display:flex; align-items:center; gap:16px;
  background:rgba(13,21,37,.85); backdrop-filter:blur(20px);
  border:1px solid rgba(255,255,255,.10); border-radius:50px; padding:10px 24px;
}
.gnav-btn {
  background:transparent; border:1px solid rgba(255,255,255,.15); border-radius:24px;
  color:var(--t2); padding:7px 18px; cursor:pointer;
  font-family:'DM Sans',sans-serif; font-size:12.5px; font-weight:500; transition:all .2s;
}
.gnav-btn:hover { background:rgba(255,255,255,.07); color:var(--t1); }
.gnav-dots { display:flex; align-items:center; gap:8px; }
.gdot {
  width:8px; height:8px; border-radius:50%; background:rgba(255,255,255,.2);
  cursor:pointer; transition:all .25s;
}
.gdot.active { background:var(--primary); box-shadow:0 0 8px rgba(14,165,233,.5); width:22px; border-radius:4px; }
```

### Screen 3 Navigation

- **Hide** `#global-nav` on screen 3 (`display:none`)
- Add a `← Back` chip inside the role header (`<button class="back-chip" onclick="goToScreen(2)">← Back</button>`)

```css
.back-chip {
  background:rgba(14,165,233,.1); border:1px solid rgba(14,165,233,.25);
  border-radius:20px; padding:5px 14px;
  font-size:11.5px; font-weight:600; color:var(--primary);
  cursor:pointer; transition:all .2s; margin-right:8px;
}
.back-chip:hover { background:rgba(14,165,233,.2); }
```

### goToScreen JavaScript

```js
let currentScreen = 1;
function goToScreen(n) {
  if (n < 1 || n > 3) return;
  document.querySelectorAll('.screen').forEach((s,i) => s.classList.toggle('active', i+1===n));
  currentScreen = n;
  const nav = document.getElementById('global-nav');
  nav.style.display = n < 3 ? 'flex' : 'none';
  document.querySelectorAll('.gdot').forEach((d,i) => d.classList.toggle('active', i+1===n));
  document.getElementById('btn-back').style.visibility = n > 1 ? 'visible' : 'hidden';
  if (n === 1) setTimeout(runVisionCountUps, 300);
  if (n === 3) setTimeout(runCountUps, 400);
}
// Keyboard navigation
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight' || e.key === 'ArrowDown') goToScreen(currentScreen + 1);
  if (e.key === 'ArrowLeft'  || e.key === 'ArrowUp')   goToScreen(currentScreen - 1);
});
// Init
setTimeout(runVisionCountUps, 400);
```

---

## Screen 1 — CHaksuAI Vision

Full viewport, centered column, `max-width:900px`, `padding:60px 40px 100px` (extra bottom for nav bar).

### Layout (top to bottom)

#### 1. Logo Row
```html
<div class="s1-logo-row">
  <img src="./chaksu-logo.jpeg" class="s1-logo" alt="CHaksuAI logo">
  <div>
    <div class="s1-brand">CHaksuAI</div>
    <div class="s1-tagline">Clinical Retinal AI Platform</div>
  </div>
</div>
```
Logo CSS: `width:52px; height:52px; border-radius:50%; object-fit:cover; box-shadow:0 0 24px rgba(14,165,233,.4);`

#### 2. Hero Block
```
EYEBROW (JetBrains Mono, 10px, --primary, letter-spacing 3px, UPPERCASE):
  "CLINICAL AI · ANNOTATION PIPELINE · GROUND TRUTH"

H1 (Plus Jakarta Sans, 42px, weight 800, line-height 1.15):
  "Building India's Most Comprehensive
   Retinal <span gradient>AI Dataset</span>"

Subheading (DM Sans, 15px, --t2, max-width 580px):
  "CHaksuAI unifies AI inference, blind expert annotation, and
   human-in-the-loop verification into a single clinical pipeline —
   producing ground-truth retinal data at scale."
```

#### 3. Two-Column Cards (Problem / Solution)

**Left card — "The Problem" (border-left: 3px solid #F43F5E)**

Card title: `⚠ The Problem` with red dot

Three problem items (icon background: `rgba(244,63,94,.1)`, border: `rgba(244,63,94,.2)`):
1. 🔬 **Fragmented Workflows** — AI models trained on unvalidated data produce unreliable clinical results
2. 👁 **Annotation Bottleneck** — Expert retinal annotation is slow, expensive, and hard to scale across institutions
3. 📉 **No Ground Truth** — Without adjudicated consensus labels, AI validation is impossible

**Right card — "The Solution" (border-left: 3px solid #10B981)**

Card title: `✓ The Solution` with green dot

Three solution items (icon background: `rgba(16,185,129,.1)`, border: `rgba(16,185,129,.2)`):
1. 🤖 **AI-Accelerated Pipeline** — RetiZero + VascX run inference in parallel; HITL experts verify in seconds
2. 🏥 **Multi-Institution Scale** — Blind annotation batches distributed across hospitals automatically
3. ⚖ **STAPLE Consensus** — Adjudicator merges N expert annotations into certified ground truth

#### 4. Three Stat Cards

Display as `grid-template-columns: repeat(3,1fr); gap:16px`

```
Stat 1:
  value: "3"          (count-up from 0, 1200ms)
  label: "AI MODELS"
  sub:   "QuickQual · RetiZero · VascX"

Stat 2:
  value: "14"         (count-up from 0, 1400ms)
  label: "DISEASES DETECTED"
  sub:   "RetiZero classification output"

Stat 3:
  value: "100+"       (count-up to 100, then append "+", 1600ms)
  label: "VASCULAR BIOMARKERS"
  sub:   "VascX artery/vein/OD/fovea"
```

Each stat: `background:rgba(13,21,37,.7); backdrop-filter:blur(12px); border:1px solid rgba(255,255,255,.07); border-radius:16px; padding:24px 20px; text-align:center`
Value: `Plus Jakarta Sans, 44px, weight 800, gradient text`
Label: `JetBrains Mono, 11px, --t3, letter-spacing .5px, uppercase`
Sub: `DM Sans, 10.5px, --t4, margin-top 4px`

Count-up JS for Screen 1:
```js
function runVisionCountUps() {
  document.querySelectorAll('[data-s1-count]').forEach(el => {
    const raw = el.dataset.s1Count;
    const suffix = raw.replace(/[0-9]/g,'');
    const target = parseInt(raw);
    const dur = parseInt(el.dataset.dur) || 1200;
    countUp(el, target, dur, suffix);
  });
}
function countUp(el, target, duration, suffix='') {
  const start = performance.now();
  function step(now) {
    const p = Math.min((now-start)/duration, 1);
    const ease = 1 - Math.pow(1-p, 3);
    el.textContent = Math.round(ease*target) + (p>=1 ? suffix : '');
    if (p < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}
```

Use `data-s1-count="3" data-dur="1200"`, `data-s1-count="14" data-dur="1400"`, `data-s1-count="100+" data-dur="1600"`.

#### 5. Role Strip

Seven role badges in a `display:flex; gap:10px; flex-wrap:wrap` row:

```
● Admin        (color: #64748B)
● Uploader     (color: #0EA5E9)
● Annotator    (color: #10B981)
● HITL         (color: #F59E0B)
● Adjudicator  (color: #8B5CF6)
● AI Team      (color: #EC4899)
● SuperAdmin   (color: #64748B)
```

Each badge: `background:rgba(13,21,37,.7); backdrop-filter:blur(12px); border:1px solid rgba(255,255,255,.07); border-radius:50px; padding:8px 16px; font-size:12px; font-weight:600; color:var(--t2)`

---

## Screen 2 — Animated Workflow Diagram

Full viewport, centered. SVG `viewBox="0 0 900 680"`, `width:100%; max-width:900px; height:auto`.

### Title Block
```
Title (Plus Jakarta Sans, 22px, weight 700): "Platform Workflow"
Sub   (JetBrains Mono, 11px, --t3, letter-spacing 1px):
  "TWO PARALLEL PIPELINES · AI-FIRST + HUMAN-FIRST · CONVERGENT GROUND TRUTH"
```

### SVG Defs
```xml
<defs>
  <!-- Arrow markers -->
  <marker id="arr-sky"    markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
    <path d="M0,0 L8,3 L0,6 Z" fill="#0EA5E9"/>
  </marker>
  <marker id="arr-red"    markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
    <path d="M0,0 L8,3 L0,6 Z" fill="#F43F5E"/>
  </marker>
  <marker id="arr-amber"  markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
    <path d="M0,0 L8,3 L0,6 Z" fill="#F59E0B"/>
  </marker>
  <marker id="arr-emerald" markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
    <path d="M0,0 L8,3 L0,6 Z" fill="#10B981"/>
  </marker>
  <marker id="arr-violet" markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
    <path d="M0,0 L8,3 L0,6 Z" fill="#8B5CF6"/>
  </marker>
  <marker id="arr-green"  markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
    <path d="M0,0 L8,3 L0,6 Z" fill="#10B981"/>
  </marker>
  <!-- Glow filter for traveling dots -->
  <filter id="dot-glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="2.5" result="blur"/>
    <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>
```

CSS for animated arrows:
```css
@keyframes dashFlow { to { stroke-dashoffset: -30; } }
.flow-line {
  stroke-dasharray: 7 5;
  animation: dashFlow 1s linear infinite;
}
```

### Node Definitions

All node rects: `fill="rgba(13,21,37,.9)" rx="10"`, stroke color per role, `stroke-width="1.5"`

| Node | cx | cy | rect x | rect y | rect w | rect h | Stroke Color | Label |
|---|---|---|---|---|---|---|---|---|
| Upload | 450 | 50 | 360 | 27 | 180 | 46 | `#0EA5E9` | ⬆ Upload |
| QuickQual | 450 | 145 | 362 | 122 | 175 | 46 | `#64748B` | 🔬 QuickQual |
| Rejected | 690 | 145 | 630 | 127 | 120 | 36 | `#F43F5E` | ✗ Rejected |
| Batch | 450 | 240 | 355 | 217 | 190 | 46 | `#64748B` | 📦 Batch Queue |
| AI Inference | 185 | 350 | 80 | 322 | 210 | 56 | `#0EA5E9` | 🤖 AI Inference |
| HITL Review | 185 | 455 | 97 | 432 | 175 | 46 | `#F59E0B` | 👁 HITL Review |
| Annotators×N | 715 | 338 | 627 | 313 | 175 | 50 | `#10B981` | ✏ Annotators ×N |
| STAPLE | 715 | 420 | 632 | 398 | 165 | 44 | `#6366F1` | ⚖ STAPLE |
| Adjudicator | 715 | 500 | 625 | 477 | 180 | 46 | `#8B5CF6` | ⚖ Adjudicator |
| Ground Truth | 450 | 572 | 350 | 548 | 200 | 48 | `#10B981` | ✓ Ground Truth |
| AI Team | 450 | 645 | 357 | 623 | 185 | 44 | `#EC4899` | 🧬 AI Team / DVC |

Node label: centered in rect, `font-family='Plus Jakarta Sans'`, `font-size='12'`, `font-weight='600'`, `fill='#F0F4F8'`

Secondary label (below main): `font-size='9.5'`, `fill='#64748B'`, `font-family='JetBrains Mono'`

**Node secondary labels:**
- Upload: `"DICOM · JPG · PNG"`
- QuickQual: `"Quality screen · 8s"`
- QuickQual: add `PASS ↓` sub-arrow label in green, `FAIL →` in red
- AI Inference: `"RetiZero + VascX · 70s"`
- HITL Review: `"Human-in-the-loop"`
- Annotators×N: `"Blind · N=3 experts"`
- STAPLE: `"Auto-consensus"`
- Adjudicator: `"Edit + approve GT"`
- Ground Truth: `"is_ground_truth=true"`
- AI Team: `"MLFlow · DVC · retrain"`

### Pipeline Labels (background rectangles)

**Pipeline A — left column (x=50 to x=310, y=310 to y=490):**
```xml
<rect x="55" y="308" width="245" height="200" rx="12"
  fill="rgba(14,165,233,.04)" stroke="rgba(14,165,233,.15)" stroke-width="1" stroke-dasharray="4,3"/>
<text x="65" y="326" font-family="'JetBrains Mono'" font-size="9" fill="#0EA5E9" opacity=".7"
  letter-spacing="1.5">PIPELINE A — AI-FIRST</text>
```

**Pipeline B — right column (x=610 to x=815, y=298 to y=530):**
```xml
<rect x="610" y="298" width="215" height="240" rx="12"
  fill="rgba(16,185,129,.03)" stroke="rgba(16,185,129,.15)" stroke-width="1" stroke-dasharray="4,3"/>
<text x="620" y="316" font-family="'JetBrains Mono'" font-size="9" fill="#10B981" opacity=".7"
  letter-spacing="1.5">PIPELINE B — HUMAN-FIRST</text>
```

### Arrow Paths and Flow Lines

Draw each as two elements: (1) the static dashed `.flow-line` path, (2) a traveling `<circle>` with `<animateMotion>`.

| Arrow | From | To | Path | Stroke | Marker |
|---|---|---|---|---|---|
| A1 | Upload bottom | QuickQual top | `M 450,73 L 450,122` | `#0EA5E9` | `arr-sky` |
| A2 | QuickQual right | Rejected left | `M 537,145 L 630,145` | `#F43F5E` | `arr-red` |
| A3 | QuickQual bottom | Batch top | `M 450,168 L 450,217` | `#0EA5E9` | `arr-sky` |
| A4 | Batch left | AI Inference top | `M 400,263 C 240,263 185,295 185,322` | `#0EA5E9` | `arr-sky` |
| A5 | Batch right | Annotators top | `M 500,263 C 660,263 715,290 715,313` | `#10B981` | `arr-emerald` |
| A6 | AI Inference bottom | HITL top | `M 185,378 L 185,432` | `#F59E0B` | `arr-amber` |
| A7 | Annotators bottom | STAPLE top | `M 715,363 L 715,398` | `#6366F1` | `arr-sky` |
| A8 | STAPLE bottom | Adjudicator top | `M 715,442 L 715,477` | `#8B5CF6` | `arr-violet` |
| A9 | HITL bottom | Ground Truth left | `M 185,478 C 185,548 290,548 350,548` | `#10B981` | `arr-green` |
| A10 | Adjudicator bottom | Ground Truth right | `M 715,523 C 715,548 610,548 550,548` | `#10B981` | `arr-green` |
| A11 | Ground Truth bottom | AI Team top | `M 450,596 L 450,623` | `#EC4899` | none |

Arrow line CSS: `stroke-width:1.5; fill:none`

**FAIL label on A2:**
```xml
<text x="578" y="140" font-size="9" fill="#F43F5E" font-family="'JetBrains Mono'" font-weight="600">FAIL</text>
```

**PASS label on A3:**
```xml
<text x="455" y="196" font-size="9" fill="#10B981" font-family="'JetBrains Mono'" font-weight="600">PASS</text>
```

### Traveling Dot Pattern

For each arrow, add a glowing circle with `<animateMotion>`. Use staggered `begin` times so dots are spread out across the diagram. Dot radius: `r="4.5"`, `filter="url(#dot-glow)"`, `opacity=".9"`.

```xml
<!-- Example: dot on A1 (sky) -->
<circle r="4.5" fill="#0EA5E9" opacity=".9" filter="url(#dot-glow)">
  <animateMotion dur="1.4s" repeatCount="indefinite" begin="0s"
    path="M 450,73 L 450,122"/>
</circle>

<!-- Example: dot on A4 (sky, curve) -->
<circle r="4.5" fill="#0EA5E9" opacity=".9" filter="url(#dot-glow)">
  <animateMotion dur="2.2s" repeatCount="indefinite" begin="0.3s"
    path="M 400,263 C 240,263 185,295 185,322"/>
</circle>
```

**Full timing table for traveling dots:**

| Arrow | Color | `dur` | `begin` |
|---|---|---|---|
| A1 | `#0EA5E9` | `1.4s` | `0s` |
| A2 | `#F43F5E` | `1.2s` | `0.2s` |
| A3 | `#0EA5E9` | `1.5s` | `0.5s` |
| A4 | `#0EA5E9` | `2.2s` | `0.3s` |
| A5 | `#10B981` | `2.2s` | `0.7s` |
| A6 | `#F59E0B` | `1.4s` | `0.4s` |
| A7 | `#6366F1` | `1.2s` | `0.1s` |
| A8 | `#8B5CF6` | `1.3s` | `0.6s` |
| A9 | `#10B981` | `2.0s` | `0.9s` |
| A10 | `#10B981` | `2.0s` | `0.5s` |
| A11 | `#EC4899` | `1.4s` | `0.8s` |

---

## Screen 3 — Role Workspaces

This is the full dashboard content from `chaksu-dashboards.html`, with these key differences:

### 1. Role Header — add back chip

Add `<button class="back-chip" onclick="goToScreen(2)">← Back</button>` as the FIRST element inside `.rh`, before the logo.

### 2. Canvas areas — replace SVG fundus with real.png

In the original file, the canvas areas have inline SVG fundus drawings. Replace those with real.png using this pattern:

```html
<div class="fundus-wrap" style="position:relative;WIDTH;HEIGHT;border-radius:50%;overflow:hidden;flex-shrink:0">
  <img src="./real.png" style="width:100%;height:100%;object-fit:cover;display:block" alt="Fundus">
  <svg class="fundus-overlay" viewBox="0 0 440 440"
       style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none">
    <!-- role-specific overlays below -->
  </svg>
</div>
```

**Annotator canvas** (`width:440px; height:440px`):
```xml
<!-- Emerald polygon: Optic Disc -->
<polygon points="150,190 185,175 210,195 200,230 165,240 140,218"
  fill="rgba(16,185,129,.20)" stroke="#10B981" stroke-width="2"/>
<!-- Indigo polygon: Macula -->
<polygon points="250,240 278,228 295,248 280,268 255,265"
  fill="rgba(99,102,241,.20)" stroke="#6366F1" stroke-width="2"/>
```

**HITL canvas** (`width:420px; height:420px`):
```xml
<!-- Optic disc hexagon (white) -->
<polygon points="272,198 308,198 314,215 308,232 272,232 266,215"
  fill="rgba(255,255,255,.12)" stroke="white" stroke-width="2"/>
<!-- Fovea diamond (yellow) -->
<polygon points="175,213 187,225 175,237 163,225"
  fill="rgba(255,220,0,.15)" stroke="#FFDC00" stroke-width="2"/>
<!-- Red artery vessel lines -->
<g stroke="#D44000" stroke-width="2.5" fill="none" opacity=".8">
  <path d="M290,215 Q250,200 200,180 Q160,165 120,155"/>
  <path d="M290,215 Q255,230 210,250 Q170,268 130,280"/>
</g>
<!-- Blue vein overlay -->
<g stroke="#4FC3F7" stroke-width="1.5" fill="none" opacity=".5">
  <path d="M290,215 Q260,222 235,240 Q210,258 185,270"/>
  <path d="M290,215 Q265,205 240,198 Q215,190 190,185"/>
</g>
```

**Adjudicator canvas** (`width:400px; height:400px`):
```xml
<!-- Annotator 1 (red, dashed) -->
<polygon points="150,188 186,173 212,194 202,231 165,241 138,217"
  fill="rgba(255,107,107,.12)" stroke="#FF6B6B" stroke-width="2" stroke-dasharray="5,3"/>
<!-- Annotator 2 (teal, dashed) -->
<polygon points="147,192 182,177 208,198 198,235 161,245 135,219"
  fill="rgba(78,205,196,.12)" stroke="#4ECDC4" stroke-width="2" stroke-dasharray="5,3"/>
<!-- Annotator 3 (yellow, dashed) -->
<polygon points="153,185 188,170 215,192 204,228 167,238 141,215"
  fill="rgba(255,230,109,.10)" stroke="#FFE66D" stroke-width="2" stroke-dasharray="5,3"/>
<!-- STAPLE consensus (white, solid, editable) -->
<polygon points="150,190 186,175 211,195 201,230 165,240 139,217"
  fill="rgba(255,255,255,.08)" stroke="white" stroke-width="2.5"/>
```

**Admin canvas (pane-6)** — also use real.png with same annotator overlay as Annotator canvas.

### 3. All other content in Screen 3

Copy exactly from `chaksu-dashboards.html`. Retain all:
- CSS classes exactly as-is (copy the full `<style>` block from dashboards.html into this file under the screen 3 section)
- All 6 role panels: admin, uploader, annotator, hitl, adjudicator, aiteam
- All JavaScript: `setRole()`, `setScreen()`, `adminTab()`, `setPTab()`, `stepAdj()`, `selectVerdict()`, `countUp()`, `runCountUps()`

**Important:** The `#app` in Screen 3 must NOT use `height:100vh`. Instead it needs `height:100%;overflow:hidden` since it sits inside the fixed-position `#screen-3`.

```css
#screen-3 #app {
  height: 100%;
  overflow: hidden;
}
```

### 4. Eye logo in .eye-sm

Replace the CSS-gradient eye disc with the real logo image:
```html
<div class="eye-sm">
  <img src="./chaksu-logo.jpeg" style="width:100%;height:100%;object-fit:cover;border-radius:50%">
</div>
```

---

## Complete JavaScript

Include ALL of the following in one `<script>` block:

```js
// ── Screen navigation ─────────────────────────────────────────
let currentScreen = 1;
function goToScreen(n) {
  if (n < 1 || n > 3) return;
  document.querySelectorAll('.screen').forEach((s,i) => s.classList.toggle('active', i+1===n));
  currentScreen = n;
  const nav = document.getElementById('global-nav');
  nav.style.display = n < 3 ? 'flex' : 'none';
  document.querySelectorAll('.gdot').forEach((d,i) => d.classList.toggle('active', i+1===n));
  document.getElementById('btn-back').style.visibility = n > 1 ? 'visible' : 'hidden';
  if (n === 1) setTimeout(runVisionCountUps, 300);
  if (n === 3) setTimeout(runCountUps, 400);
}
document.addEventListener('keydown', e => {
  if (e.key==='ArrowRight'||e.key==='ArrowDown') goToScreen(currentScreen+1);
  if (e.key==='ArrowLeft' ||e.key==='ArrowUp')   goToScreen(currentScreen-1);
});

// ── Screen 1 count-ups ────────────────────────────────────────
function runVisionCountUps() {
  document.querySelectorAll('[data-s1-count]').forEach(el => {
    const raw = el.dataset.s1Count;
    const suffix = raw.replace(/[0-9]/g,'');
    const target = parseInt(raw);
    const dur = parseInt(el.dataset.dur) || 1200;
    const start = performance.now();
    (function step(now) {
      const p = Math.min((now-start)/dur, 1);
      const ease = 1 - Math.pow(1-p, 3);
      el.textContent = Math.round(ease*target) + (p>=1 ? suffix : '');
      if (p < 1) requestAnimationFrame(step);
    })(performance.now());
  });
}

// ── Dashboard functions (from chaksu-dashboards.html) ─────────
const roles=['admin','uploader','annotator','hitl','adjudicator','aiteam'];

function setRole(r){
  document.querySelectorAll('.rtab').forEach((t,i)=>t.classList.toggle('active',roles[i]===r));
  document.querySelectorAll('.rp').forEach(p=>p.classList.toggle('active',p.id==='p-'+r));
  runCountUps();
}

function setScreen(role,screen,el){
  const prefix=role+'-';
  document.querySelectorAll('[id^="'+prefix+'"]').forEach(s=>s.classList.toggle('active',s.id===prefix+screen));
  if(el){
    const bar=el.closest('.stabs');
    if(bar)bar.querySelectorAll('.stab').forEach(t=>t.classList.toggle('active',t===el));
  }
  runCountUps();
}

function adminTab(idx,el){
  for(let i=0;i<8;i++){
    const p=document.getElementById('admin-pane-'+i);
    if(p)p.style.display=i===idx?'block':'none';
  }
  document.querySelectorAll('.ni').forEach(n=>n.classList.remove('active'));
  el.classList.add('active');
  if(idx===0)runCountUps();
}

function setPTab(prefix,idx,el){
  const base=prefix+'-';
  document.querySelectorAll('[id^="'+base+'"]').forEach(p=>p.classList.toggle('active',p.id===base+idx));
  if(el){
    const bar=el.closest('.pt-tabs');
    if(bar)bar.querySelectorAll('.pt-tab').forEach(t=>t.classList.toggle('active',t===el));
    bar.querySelectorAll('.pt-tab').forEach(t=>{t.style.color='';t.style.borderBottomColor='';});
    el.style.color='var(--primary)';el.style.borderBottomColor='var(--primary)';
  }
}

function stepAdj(id,d){
  const el=document.getElementById(id);
  let v=parseInt(el.textContent)+d;
  const min=1, max=id==='ht-cnt'?50:id==='bs-ann'?10:50;
  v=Math.max(min,Math.min(max,v));
  el.textContent=v;
  if(id==='ht-cnt'){const b=document.getElementById('ht-cnt-btn');if(b)b.textContent=v;}
}

function selectVerdict(v){
  document.getElementById('vb-pass').classList.toggle('sel',v==='pass');
  document.getElementById('vb-fail').classList.toggle('sel',v==='fail');
}

function countUp(el,target,duration){
  const start=performance.now();
  function step(now){
    const p=Math.min((now-start)/duration,1);
    const ease=1-Math.pow(1-p,3);
    el.textContent=Math.round(ease*target);
    if(p<1)requestAnimationFrame(step);
    else el.textContent=target;
  }
  requestAnimationFrame(step);
}

let counted=false;
function runCountUps(){
  document.querySelectorAll('.count[data-target]').forEach(el=>{
    const target=parseInt(el.dataset.target)||0;
    countUp(el,target,1200);
  });
}

// Tool palette clicks
document.querySelectorAll('.tp').forEach(palette=>{
  palette.querySelectorAll('.tb').forEach(btn=>{
    btn.addEventListener('click',()=>{
      palette.querySelectorAll('.tb').forEach(b=>b.classList.remove('active'));
      btn.classList.add('active');
    });
  });
});

// Init
setTimeout(runVisionCountUps, 400);
setTimeout(runCountUps, 400);
```

---

## Final Checklist

- [ ] `html, body` overflow:hidden, height:100%
- [ ] Three `.screen` divs: `position:fixed; inset:0`
- [ ] `#global-nav` hidden on screen 3
- [ ] `← Back` chip inside `.rh` on screen 3
- [ ] `./chaksu-logo.jpeg` used in `.s1-logo` AND in `.eye-sm` in screen 3 header
- [ ] `./real.png` used in all three canvas areas (Annotator, HITL, Adjudicator) with SVG overlay
- [ ] Count-up for Screen 1 stats (3, 14, 100+)
- [ ] Count-up for Screen 3 dashboard stats (.count[data-target])
- [ ] Keyboard left/right arrow navigation between screens
- [ ] `#screen-3 #app` uses `height:100%` (not 100vh)
- [ ] All 6 dashboard roles (admin, uploader, annotator, hitl, adjudicator, aiteam) work
- [ ] SVG workflow: 11 nodes, 11 animated arrows, 11 traveling dots
- [ ] Pipeline A + B background rectangles with labels
- [ ] Ambient blobs on ALL three screens
- [ ] Google Fonts: Plus Jakarta Sans + DM Sans + JetBrains Mono
- [ ] File saved at: `CHaksu_Presentation/index.html`
- [ ] Open in browser to verify: `open CHaksu_Presentation/index.html`

---

## Reference File

Read `/Users/ak_yaduvanshi/Desktop/chaksu-workspace/chaksu-dashboards.html` for the exact HTML+CSS for Screen 3's dashboard content. Copy the entire `<style>` block and all 6 role panel HTML sections verbatim, then apply the modifications described above.

Do NOT modify `chaksu-dashboards.html`.
