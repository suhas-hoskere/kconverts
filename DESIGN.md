# FileHub PDF Studio — Design System (DESIGN.md)

> **Design Philosophy:** Premium Desktop Productivity Suite.  
> **Visual Identity:** Precision, privacy-first offline engineering, restrained elegance, zero visual clutter.  
> **Inspired by:** Google Stitch, Linear, Raycast, and Apple macOS native ergonomics.

---

## 1. Atmosphere & Visual Tone
- **Density:** 6/10 (Daily App Balanced — spacious, comfortable cards with ample breathing room).
- **Variance:** 6/10 (Asymmetric hierarchy, clear visual focus on workflow and document drop zones).
- **Motion:** 5/10 (Snappy, tactile 150ms transitions, subtle scale and depth feedback, no jarring animations).
- **Anti-Slop Directives:** 
  - Zero generic AI purple glows, neon gradients, or violet tints.
  - Zero cartoonish emojis in primary UI elements — replaced by clean, crisp geometric glyphs & SVG vectors.
  - No pure `#000000` pitch black; use calibrated Slate-950 and Zinc-900.
  - Zero dotted focus rectangles on clicked buttons.
  - Zero white-box contrast bugs on list items or dropdowns.

---

## 2. Color Palette & Calibration

### Dark Theme (Default)
- **Canvas Base:** `#0A0E17` (Deep Obsidian Slate)
- **Surface Layer 1 (Header):** `#0F172A` (Slate 900)
- **Surface Layer 2 (Cards & Panels):** `#162032` (Slate 850)
- **Surface Layer 3 (Hover & Active Surfaces):** `#1E293B` (Slate 800)
- **Subtle Borders:** `#1E293B` and `#334155` (1px clean micro-borders)
- **Primary Accent:** `#0284C7` / `#38BDF8` (Crisp Sky Blue — high clarity, zero purple tint)
- **Success / Status Badge:** `#059669` / `#34D399` (Emerald 500)
- **Text Primary (Headings & Values):** `#F8FAFC` (Slate 50)
- **Text Secondary (Subtitles & Descriptions):** `#94A3B8` (Slate 400)
- **Text Muted (Hints & Placeholders):** `#64748B` (Slate 500)

### Light Theme
- **Canvas Base:** `#F8FAFC` (Slate 50)
- **Surface Layer 1 (Header):** `#FFFFFF` (Pure Crisp White)
- **Surface Layer 2 (Cards & Panels):** `#FFFFFF` (Elevated White)
- **Surface Layer 3 (Hover & Active Surfaces):** `#F1F5F9` (Slate 100)
- **Subtle Borders:** `#E2E8F0` / `#CBD5E1` (1px clean micro-borders)
- **Primary Accent:** `#0284C7` (Sky 600)
- **Text Primary:** `#0F172A` (Slate 900)
- **Text Secondary:** `#64748B` (Slate 500)
- **Text Muted:** `#94A3B8` (Slate 400)

---

## 3. Typography Architecture
- **Font Stack:** `'Segoe UI', 'SF Pro Text', -apple-system, BlinkMacSystemFont, Roboto, sans-serif`
- **Monospace Stack (Counts, sizes, coordinates):** `'Cascadia Code', 'JetBrains Mono', 'Consolas', monospace`
- **Hierarchy:**
  - **Hero Title:** 24px, Font Weight 800, Letter Spacing -0.5px
  - **Section Headings / Tool Titles:** 17px, Font Weight 700, Letter Spacing -0.3px
  - **Card Headers:** 14px, Font Weight 700
  - **Body / Subtitles:** 13px, Font Weight 400
  - **Micro-labels / Status Chips:** 11px, Font Weight 700, Letter Spacing 0.5px, Uppercase

---

## 4. Component Behaviors & Styling

### Full-Width Layout & Horizontal Filter Chips
- **No Sidebar:** The app uses the full window canvas for tools and operations.
- **Top Filter Pills:** Horizontal pill chips (`All Tools (32)`, `Organize (8)`, `Convert (10)`, `Optimize (6)`, `Edit (6)`, `Security (2)`).
- Pill styling: `border-radius: 18px`, smooth hover states, zero left border arcs.

### Tool Cards (Grid)
- 4-column responsive grid layout.
- 12px border radius with 1px border.
- Hover lift and border illumination to Sky-600.
- Category pills: small 10px uppercase badge with muted accent colors.

### Drop Zone
- Border: 2px dashed `#334155` (illuminates to `#0284C7` on hover, `#38BDF8` on drag-over).
- Border radius: 14px.
- Minimum height: 150px, ensuring all text labels render clearly without clipping.

### Lists & File Queues (FileListWidget)
- Background: `#0F172A` with `#1E293B` border and rounded items.
- Item hover: `#1E293B` with `#0284C7` border.
- Item selected: `#0284C7` active blue fill with white text.
- Fully resolved contrast in dark and light modes.

### Action Buttons
- **Primary CTA:** Sky-600 base (`#0284C7`), 42px height, 8px border radius, bold typography, tactile `:pressed` inset depression.
- **Secondary / Ghost:** 1px border, slate surface, smooth hover background fill.
- **Focus Hygiene:** `setFocusPolicy(Qt.FocusPolicy.NoFocus)` and `outline: none;` across all interactive buttons.
