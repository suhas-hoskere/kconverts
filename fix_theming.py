import re
import glob

print("Patching theme classes...")

with open("src/ui/theme.py", "r", encoding="utf-8") as f:
    t = f.read()

dark_cls = """
/* Typography & Container Classes */
QLabel.hero-title { font-size: 24px; font-weight: 800; color: #F8FAFC; background: transparent; }
QLabel.page-title { font-size: 20px; font-weight: 700; color: #F8FAFC; background: transparent; }
QLabel.section-header { font-size: 14px; font-weight: 700; color: #F8FAFC; background: transparent; }
QLabel.label-bold { font-weight: 700; color: #F8FAFC; background: transparent; }
QLabel.label-semibold { font-weight: 600; color: #F8FAFC; background: transparent; }
QLabel.text-muted { font-size: 12px; color: #94A3B8; background: transparent; }
QLabel.file-info { font-weight: 600; color: #38BDF8; padding: 3px 0; background: transparent; }
QFrame.options-panel, QFrame#OptionsPanel { background-color: #162032; border: 1px solid #1E293B; border-radius: 12px; padding: 16px; }
"""

light_cls = """
/* Typography & Container Classes */
QLabel.hero-title { font-size: 24px; font-weight: 800; color: #0F172A; background: transparent; }
QLabel.page-title { font-size: 20px; font-weight: 700; color: #0F172A; background: transparent; }
QLabel.section-header { font-size: 14px; font-weight: 700; color: #0F172A; background: transparent; }
QLabel.label-bold { font-weight: 700; color: #0F172A; background: transparent; }
QLabel.label-semibold { font-weight: 600; color: #0F172A; background: transparent; }
QLabel.text-muted { font-size: 12px; color: #64748B; background: transparent; }
QLabel.file-info { font-weight: 600; color: #0284C7; padding: 3px 0; background: transparent; }
QFrame.options-panel, QFrame#OptionsPanel { background-color: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 16px; }
"""

if "QLabel.hero-title" not in t:
    t = t.replace("/* Base Window & Global Reset */", "/* Base Window & Global Reset */\n" + dark_cls, 1)
    l_idx = t.find("MODERN_LIGHT_THEME = ")
    t = t[:l_idx] + t[l_idx:].replace("/* Base Window & Global Reset */", "/* Base Window & Global Reset */\n" + light_cls, 1)
    with open("src/ui/theme.py", "w", encoding="utf-8") as f:
        f.write(t)
    print("theme.py updated")

# Patch main_window.py
with open("src/ui/main_window.py", "r", encoding="utf-8") as f:
    mw = f.read()
mw = mw.replace('header.setStyleSheet("background-color: #0F172A; border-bottom: 1px solid #1E293B;")', 'header.setObjectName("Header")')
mw = mw.replace('title_lbl.setStyleSheet("font-size: 17px; font-weight: 800; color: #F8FAFC; background: transparent;")', 'title_lbl.setProperty("class", "page-title")')
mw = mw.replace('h1.setStyleSheet("font-size: 24px; font-weight: 800; color: #F8FAFC;")', 'h1.setProperty("class", "hero-title")')
mw = mw.replace('sub.setStyleSheet("font-size: 14px; color: #94A3B8;")', 'sub.setProperty("class", "text-muted")')
with open("src/ui/main_window.py", "w", encoding="utf-8") as f:
    f.write(mw)
print("main_window.py updated")

# Patch base_tool.py
with open("src/ui/tools/base_tool.py", "r", encoding="utf-8") as f:
    bt = f.read()
bt = bt.replace('title_lbl.setStyleSheet("font-size: 20px; font-weight: 700; color: #F8FAFC; background: transparent;")', 'title_lbl.setProperty("class", "page-title")')
bt = bt.replace('sub_lbl.setStyleSheet("font-size: 13px; color: #94A3B8; background: transparent;")', 'sub_lbl.setProperty("class", "text-muted")')
with open("src/ui/tools/base_tool.py", "w", encoding="utf-8") as f:
    f.write(bt)
print("base_tool.py updated")

# Patch all tool files
for fpath in glob.glob("src/ui/tools/*.py"):
    if fpath.endswith("base_tool.py"):
        continue
    with open(fpath, "r", encoding="utf-8") as f:
        code = f.read()
    
    code = re.sub(r'self\.(file_info|file_info_lbl|status_lbl)\.setStyleSheet\([^)]+\)', r'self.\1.setProperty("class", "file-info")', code)
    for p in ['opt_frame', 'opts_frame', 'form_frame', 'info_frame', 'margins_frame', 'toolbar']:
        code = re.sub(rf'{p}\.setStyleSheet\("""[\s\S]*?"""\)', f'{p}.setProperty("class", "options-panel")', code)
        code = re.sub(rf'{p}\.setStyleSheet\("[^"]+"\)', f'{p}.setProperty("class", "options-panel")', code)
    code = re.sub(r'(\w+)\.setStyleSheet\("color: #F8FAFC; font-weight: 700; font-size: 14px;"\)', r'\1.setProperty("class", "section-header")', code)
    code = re.sub(r'(\w+)\.setStyleSheet\("color: #F8FAFC; font-weight: 600; font-size: 13px;"\)', r'\1.setProperty("class", "label-semibold")', code)
    code = re.sub(r'(\w+)\.setStyleSheet\("color: #F8FAFC; font-weight: 600;"\)', r'\1.setProperty("class", "label-semibold")', code)
    code = re.sub(r'(\w+)\.setStyleSheet\("font-weight: 700; color: #F8FAFC;"\)', r'\1.setProperty("class", "label-bold")', code)
    
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(code)

print("All tool views patched with options-panel and semantic classes!")
