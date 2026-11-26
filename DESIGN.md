# FileHub PDF Studio — Design System (DESIGN.md)

> **Design Philosophy:** Pure Pitch Black & Authentic Liquid Glass Desktop Suite.  
> **Visual Identity:** Apple visionOS / macOS Sequoia / Linear style. Frosted glass diffusion, specular top meniscus highlights, pure `#000000` pitch black canvas, zero purple, zero navy, zero blue tints.  
> **Interaction Principle:** 100% offline desktop speed, keyboard-first ergonomics (`Ctrl+K`, `Esc`), in-studio non-blocking action feedback, zero dotted focus rect artifacts.

---

## 1. Atmosphere & Visual Tone
- **Canvas:** 100% Pure Pitch Black (`#000000`). No slate-blue, no navy-900, no purple hue.
- **Surface Materials:** Optical Liquid Glass using multi-layer alpha gradients over pure black:
  - Base Card Glass: `rgba(255, 255, 255, 0.08)` to `rgba(255, 255, 255, 0.01)`
  - Hover Elevation: `rgba(255, 255, 255, 0.15)` to `rgba(255, 255, 255, 0.02)`
  - Pressed State: `rgba(255, 255, 255, 0.05)` with inward physical compression
- **Meniscus Specular Bevel:** In physical optics, overhead light reflects off the top edge of rounded glass. Every card, button, and panel enforces:
  - Top edge: `border-top: 1px solid rgba(255, 255, 255, 0.35 - 0.60)`
  - Outer border: `1px solid rgba(255, 255, 255, 0.10 - 0.16)`
- **Ambient Depth:** Deep Gaussian drop shadows (`blur: 24px`, offset: `(0, 6)`, color: `rgba(0, 0, 0, 0.70)`).
- **Anti-Slop Directives:**
  - Zero purple glows, violet gradients, or navy blues.
  - Zero dotted focus rectangles on clicked buttons (enforced via `GlassButton` and `LiquidGlassProxyStyle`).
  - Zero modal `QMessageBox` popups interrupting productivity flows — replaced with in-studio Liquid Glass result cards.

---

## 2. Color Palette & Token System

### Dark Theme (Default)
| Token Name | Value | Purpose |
| :--- | :--- | :--- |
| `Canvas.Base` | `#000000` | Pure pitch black root window |
| `Header.Glass` | `rgba(20, 20, 22, 0.92)` to `rgba(8, 8, 10, 0.98)` | Frosted sticky header bar |
| `Card.Glass.Base` | `rgba(255, 255, 255, 0.08)` to `0.01` | Liquid glass tool cards |
| `Card.Glass.Hover` | `rgba(255, 255, 255, 0.15)` to `0.02` | Illuminated hovered card |
| `Meniscus.Highlight`| `rgba(255, 255, 255, 0.38 - 0.60)` | Top specular rim highlight |
| `Border.Subtle` | `rgba(255, 255, 255, 0.10 - 0.14)` | Perimeter glass boundary |
| `Button.Primary` | `#FFFFFF` to `#E4E4E7` (text: `#000000`) | Liquid Mercury primary action |
| `Button.Secondary` | `rgba(255, 255, 255, 0.07)` to `0.02` | Frosted secondary glass button |
| `Status.Emerald` | `#34D399` (`rgba(52, 211, 153, 0.14)`) | Offline ready / Success banner |
| `Status.Crimson` | `#F87171` (`rgba(239, 68, 68, 0.14)`) | Error banner / Danger action |
| `Text.Primary` | `#FFFFFF` | Headings, titles, active labels |
| `Text.Secondary` | `#E4E4E7` / `#D4D4D8` | High-readability body copy |
| `Text.Muted` | `#A1A1AA` | Subtitles, helper hints |
| `Text.Faint` | `#71717A` | Metadata badges, tags, shortcuts |

### Light Theme
| Token Name | Value | Purpose |
| :--- | :--- | :--- |
| `Canvas.Base` | `#FAFAFA` | Clean neutral light canvas |
| `Card.Surface` | `#FFFFFF` with `rgba(0, 0, 0, 0.08)` border | Elevated crisp white tiles |
| `Button.Primary` | `#09090B` (text: `#FFFFFF`) | High-contrast obsidian action |
| `Text.Primary` | `#09090B` | Pitch headings |
| `Text.Secondary` | `#52525B` | Subtitles & card descriptions |

---

## 3. Typography Architecture
- **Font Stack:** `'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif`
- **Monospace Stack:** `'Cascadia Code', 'JetBrains Mono', 'Consolas', monospace`
- **Scale:**
  - **Hero Title:** 24px, Font Weight 800
  - **Page / Studio Title:** 20px, Font Weight 800
  - **Section Headings:** 14px, Font Weight 700
  - **Card Title:** 15px, Font Weight 700
  - **Body / Descriptions:** 12px, Regular, Line-height 1.4
  - **Micro Badges / Chips:** 10px-11px, Bold, Uppercase, Letter-spacing 0.5px-1.5px

---

## 4. Components & Interactive Patterns

### 1. Sticky Navigation & Ergonomic Search
- **Pinned Category Bar:** Remains fixed under the header when scrolling through the 32 tools.
- **Scroll Step:** Single wheel step tuned to 40px with 240px page step for effortless browsing.
- **Keyboard Shortcuts:**
  - `Ctrl+K` or `Ctrl+F`: Instantly focuses search input and highlights text.
  - `Escape`: Returns from any tool view back to the dashboard, or clears active search.

### 2. Liquid Glass Tool Cards
- 4-column responsive grid with 16px gap.
- 44x44 frosted glass icon tile with specular top meniscus bevel.
- Uppercase category pill badge (`ORGANIZATION`, `CONVERT`, `OPTIMIZE`, `EDIT`, `SECURITY`).
- Smooth hover elevation with illuminated specular border.

### 3. Smart Document DropZone
- **Empty State:** Subtle dashed border (`2px dashed rgba(255, 255, 255, 0.18)`).
- **Loaded State:** Automatically inspects the document via PyMuPDF and transitions into a solid liquid glass card:
  - Displays file name, format, formatted size, and detected page count (e.g. `📄 report.pdf  •  12 Pages  •  2.4 MB  •  Ready to process`).
  - Swaps CTA to tactile `[ Change File ]` button.

### 4. In-Studio Non-Blocking Result Banners
- Replaces disruptive modal popups with an in-studio liquid glass banner.
- **Success Banner:** Emerald glass container with specular rim, displaying file location and instant actions:
  - `[ 📄 Open File ]`: Launches document in OS default viewer.
  - `[ 📁 Show in Folder ]`: Reveals document in Windows Explorer.
  - `[ ✕ ]`: Dismisses banner.
- **Error Banner:** Crimson glass container displaying exact diagnostic message with instant dismiss.

### 5. Focus Hygiene
- All interactive buttons inherit from `GlassButton` (`setFocusPolicy(Qt.FocusPolicy.NoFocus)` and `paintEvent` stripping `State_HasFocus`).
- Global `LiquidGlassProxyStyle` installed on `QApplication` to ensure no Windows default dotted focus boxes can appear.
