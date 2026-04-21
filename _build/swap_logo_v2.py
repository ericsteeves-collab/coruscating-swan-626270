"""Replace sunrise logo with Palliser wordmark (three-slash) across all pages."""
import re
from pathlib import Path

ROOT = Path("/home/user/workspace/palliser-grid")

# ─── Nav wordmark lockup (replaces entire .nav-brand content) ──────────────
# Height 32px, preserves aspect via viewBox. Uses Inter Tight 800.
NAV_LOGO = '''<svg class="logo-mark" width="178" height="32" viewBox="0 0 400 72" fill="none" aria-label="Palliser Grid">
  <text x="8" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="currentColor" letter-spacing="-1">Pa</text>
  <g fill="#FEB101">
    <polygon points="70,62 82,62 98,4 86,4"/>
    <polygon points="100,62 112,62 128,4 116,4"/>
    <polygon points="130,62 142,62 158,4 146,4"/>
  </g>
  <text x="164" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="currentColor" letter-spacing="-1">ser Grid</text>
</svg>'''

# Footer logo — larger (42px tall)
FOOTER_LOGO = '''<svg width="234" height="42" viewBox="0 0 400 72" fill="none" aria-hidden="true">
  <text x="8" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#F5F4F0" letter-spacing="-1">Pa</text>
  <g fill="#FEB101">
    <polygon points="70,62 82,62 98,4 86,4"/>
    <polygon points="100,62 112,62 128,4 116,4"/>
    <polygon points="130,62 142,62 158,4 146,4"/>
  </g>
  <text x="164" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#F5F4F0" letter-spacing="-1">ser Grid</text>
</svg>'''

# ─── Patterns ──────────────────────────────────────────────────────────────
# Nav: replace the entire .nav-brand <a> inner content (logo svg + wordmark spans + wordmark-serif span)
NAV_PATTERN = re.compile(
    r'(<a href="index\.html" class="nav-brand"[^>]*>)\s*'
    r'<svg class="logo-mark"[^>]*>.*?</svg>\s*'
    r'<span class="wordmark">.*?</span>\s*'
    r'(?:<span class="wordmark-serif[^"]*"[^>]*>.*?</span>\s*)?'
    r'(</a>)',
    re.DOTALL,
)

# Footer: replace the sunrise SVG (40×40) with the new wordmark
FOOTER_PATTERN = re.compile(
    r'<svg width="40" height="40" viewBox="0 0 40 40" fill="none" aria-hidden="true">.*?</svg>',
    re.DOTALL,
)

html_files = sorted(ROOT.glob("*.html"))
nav_count = 0
footer_count = 0

for f in html_files:
    if f.name.startswith("_"):
        continue
    src = f.read_text()

    # Nav: insert new wordmark SVG inside the <a>, drop old spans
    new, n1 = NAV_PATTERN.subn(r'\1' + NAV_LOGO + r'\2', src, count=1)
    new, n2 = FOOTER_PATTERN.subn(FOOTER_LOGO, new, count=1)

    # Footer: also remove the old .footer-brand <span class="wordmark">Palliser Grid</span>
    # since the new logo already contains the wordmark.
    new = re.sub(
        r'\s*<span class="wordmark">Palliser Grid</span>',
        '',
        new,
        count=1,
    )

    if n1 or n2:
        f.write_text(new)
        print(f"  {f.name}: nav={n1} footer={n2}")
        nav_count += n1
        footer_count += n2

print(f"\nTotal: {nav_count} nav + {footer_count} footer replaced")

# Also update build partial
partial = ROOT / "_build" / "partials.py"
if partial.exists():
    src = partial.read_text()
    # Nav block in partials
    new = re.sub(
        r'(<a href="index\.html" class="nav-brand"[^>]*>)\s*'
        r'<svg class="logo-mark"[^>]*>.*?</svg>\s*'
        r'<span class="wordmark">.*?</span>\s*'
        r'(?:<span class="wordmark-serif[^"]*"[^>]*>.*?</span>\s*)?'
        r'(</a>)',
        r'\1' + NAV_LOGO + r'\2',
        src,
        count=1,
        flags=re.DOTALL,
    )
    new = re.sub(
        r'<svg width="40" height="40" viewBox="0 0 40 40" fill="none" aria-hidden="true">.*?</svg>',
        FOOTER_LOGO,
        new,
        count=1,
        flags=re.DOTALL,
    )
    new = re.sub(
        r'\s*<span class="wordmark">Palliser Grid</span>',
        '',
        new,
        count=1,
    )
    partial.write_text(new)
    print("  partials.py updated")
