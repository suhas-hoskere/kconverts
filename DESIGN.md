# FileHub PDF Studio — Design System (DESIGN.md)

> **Design Philosophy:** Premium Desktop Productivity Suite.  
> **Visual Identity:** Precision, privacy-first offline engineering, restrained elegance, zero visual clutter.  
> **Inspired by:** Google Stitch, Linear, Raycast, and Apple macOS native ergonomics.

---

## 1. Atmosphere & Visual Tone
- **Density:** 6/10 (Daily App Balanced — information dense yet comfortable with ample breathing space)
- **Variance:** 6/10 (Asymmetric hierarchy, clear visual focus on workflow and document drop zones)
- **Motion:** 5/10 (Snappy, tactile 150ms transitions, subtle scale and depth feedback, no jarring animations)
- **Anti-Slop Directives:** 
  - Zero generic AI purple glows or neon gradients.
  - Zero cartoonish emojis in primary UI elements — replaced by clean, crisp geometric glyphs & SVG vectors.
  - No pure `#000000` pitch black; use calibrated Slate-950 and Zinc-900.

---

## 2. Color Palette & Calibration

### Dark Theme (Default)
- **Canvas Base:** `#090D16` (Deep Obsidian Slate)
- **Surface Layer 1 (Sidebar / Header):** `#0F172A` (Slate 900)
- **Surface Layer 2 (Cards & Panels):** `#1E293B` (Slate 800)
- **Surface Layer 3 (Hover & Active Surfaces):** `#334155` (Slate 700)
- **Subtle Borders:** `#1E293B` and `#334155` (1px clean micro-borders)
- **Primary Accent:** `#38BDF8` (Sky 400 — high clarity, 70% saturation)
- **Primary Accent Hover:** `#0284C7` (Sky 600)
- **Success / Status Badge:** `#059669` / `#10B981` (Emerald 500)
- **Text Primary (Headings & Values):** `#F8FAFC` (Slate 50)
- **Text Secondary (Subtitles & Descriptions):** `#94A3B8` (Slate 400)
- **Text Muted (Hints & Placeholders):** `#64748B` (Slate 500)

### Light Theme
- **Canvas Base:** `#F8FAFC` (Slate 50)
- **Surface Layer 1 (Sidebar / Header):** `#FFFFFF` (Pure Crisp White)
- **Surface Layer 2 (Cards & Panels):** `#F1F5F9` (Slate 100)
- **Surface Layer 3 (Hover & Active Surfaces):** `#E2E8F0` (Slate 200)
- **Subtle Borders:** `#E2E8F0` (1px clean micro-borders)
- **Primary Accent:** `#0284C7` (Sky 600)
- **Text Primary:** `#0F172A` (Slate 900)
- **Text Secondary:** `#475569` (Slate 600)
- **Text Muted:** `#94A3B8` (Slate 400)

---

## 3. Typography Architecture
- **Font Stack:** `'Segoe UI', 'SF Pro Text', -apple-system, BlinkMacSystemFont, Roboto, sans-serif`
- **Monospace Stack (Counts, sizes, coordinates):** `'Cascadia Code', 'JetBrains Mono', 'Consolas', monospace`
- **Hierarchy:**
  - **Hero Title:** 24px, Font Weight 800, Letter Spacing -0.5px
  - **Section Headings / Tool Titles:** 17px, Font Weight 700, Letter Spacing -0.3px
  - **Card Headers:** 14px, Font Weight 700
  - **Body / Subtitles:** 13px, Font Weight 400, Line Height 1.5
  - **Micro-labels / Status Chips:** 11px, Font Weight 700, Letter Spacing 0.5px, Uppercase

---

## 4. Component Behaviors & Styling

### Tool Cards (Grid)
- Minimum height 108px, border-radius 12px.
- Subtle 1px border (`#334155` on dark, `#E2E8F0` on light).
- Background: Surface 2 with soft hover lift and border illumination.
- Category pills: small 10px uppercase badge with muted accent colors.

### Drop Zone
- Border: 2px dashed `#38BDF8` with 20% opacity.
- Border radius: 14px.
- States:
  - Normal: Soft ambient surface.
  - Drag-over: Illuminates border to 100% Sky blue with subtle background tint.
  - File-loaded: Replaces dashed area with a solid file summary strip with file size and page badge.

### Action Buttons
- **Primary CTA:** Sky/Indigo base, 42px height, 12px border radius, bold typography, tactile `:pressed` inset depression.
- **Secondary / Ghost:** 1px border, transparent background, smooth hover background fill.

### Navigation Sidebar
- 220px fixed width, left-aligned, category chips with active pill indicators.
- Category icons: minimal, monochrome, modern layout.
