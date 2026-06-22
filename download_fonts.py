"""
Generate pdf_styles.css using local file:// paths to downloaded .woff2 fonts.
No base64 encoding — just file paths. Much faster for Puppeteer to load.
"""
import os, re, urllib.request

FONTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "fonts"))
os.makedirs(FONTS_DIR, exist_ok=True)

GFONT_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Be+Vietnam+Pro:ital,wght@"
    "0,300;0,400;0,500;0,600;0,700;0,800;1,400;1,600"
    "&display=swap"
)
JETBRAINS_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=JetBrains+Mono:wght@400;500"
    "&display=swap"
)
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

def fetch(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def parse_font_faces(css_text):
    blocks = re.findall(r'@font-face\s*\{([^}]+)\}', css_text)
    faces = []
    for block in blocks:
        family = re.search(r"font-family:\s*'([^']+)'", block)
        style  = re.search(r"font-style:\s*(\w+)", block)
        weight = re.search(r"font-weight:\s*(\d+)", block)
        url    = re.search(r"url\(([^)]+)\)", block)
        if family and url:
            faces.append({
                "family": family.group(1),
                "style":  style.group(1) if style else "normal",
                "weight": weight.group(1) if weight else "400",
                "url":    url.group(1).strip("'\""),
            })
    return faces

def download_font(face):
    slug = f"{face['family'].replace(' ', '_')}_{face['style']}_{face['weight']}.woff2"
    path = os.path.join(FONTS_DIR, slug)
    if not os.path.exists(path):
        print(f"  Downloading {slug}...")
        data = fetch(face["url"], HEADERS)
        with open(path, "wb") as f:
            f.write(data)
    return path

def build_font_face_block(face, local_path):
    # Use file:/// URI — Puppeteer can load local files
    uri = "file:///" + local_path.replace("\\", "/")
    return (
        f"@font-face {{\n"
        f"  font-family: '{face['family']}';\n"
        f"  font-style: {face['style']};\n"
        f"  font-weight: {face['weight']};\n"
        f"  font-display: swap;\n"
        f"  src: url('{uri}') format('woff2');\n"
        f"}}\n\n"
    )

def main():
    print("Fetching font metadata...")
    css1 = fetch(GFONT_URL, HEADERS).decode("utf-8")
    css2 = fetch(JETBRAINS_URL, HEADERS).decode("utf-8")

    all_faces = parse_font_faces(css1) + parse_font_faces(css2)

    # Deduplicate by (family, style, weight)
    seen = set()
    faces = []
    for f in all_faces:
        key = (f["family"], f["style"], f["weight"])
        if key not in seen:
            seen.add(key)
            faces.append(f)

    print(f"Found {len(faces)} unique font faces.")

    font_face_css = ""
    for face in faces:
        path = download_font(face)
        font_face_css += build_font_face_block(face, path)

    body_css = """/* ─── Page Setup ─── */
@page {
  size: A4;
  margin: 22mm 22mm 24mm 22mm;
}

*, *::before, *::after { box-sizing: border-box; }

body {
  font-family: 'Be Vietnam Pro', sans-serif;
  font-size: 10.5pt;
  line-height: 1.75;
  color: #1a1a2e;
  background: #ffffff;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

h1 {
  font-size: 22pt;
  font-weight: 800;
  color: #0f172a;
  border-bottom: 3px solid #6366f1;
  padding-bottom: 8px;
  margin-top: 0;
  margin-bottom: 18px;
  letter-spacing: -0.5px;
  page-break-after: avoid;
}

h2 {
  font-size: 15pt;
  font-weight: 700;
  color: #1e293b;
  border-left: 4px solid #6366f1;
  padding-left: 10px;
  margin-top: 32px;
  margin-bottom: 12px;
  page-break-after: avoid;
}

h3 {
  font-size: 12pt;
  font-weight: 600;
  color: #334155;
  margin-top: 22px;
  margin-bottom: 8px;
  page-break-after: avoid;
}

h4 {
  font-size: 11pt;
  font-weight: 600;
  color: #475569;
  margin-top: 16px;
  margin-bottom: 6px;
  page-break-after: avoid;
}

p { margin: 0 0 10px 0; orphans: 3; widows: 3; }

a { color: #6366f1; text-decoration: none; }

strong { font-weight: 700; color: #0f172a; }

em { font-style: italic; color: #374151; }

ul, ol { margin: 6px 0 10px 0; padding-left: 22px; }
li { margin-bottom: 4px; line-height: 1.65; }
li > ul, li > ol { margin-top: 3px; margin-bottom: 3px; }

code {
  font-family: 'JetBrains Mono', 'Courier New', monospace;
  font-size: 9pt;
  background: #f1f5f9;
  color: #6366f1;
  padding: 1px 5px;
  border-radius: 4px;
  border: 1px solid #e2e8f0;
  white-space: nowrap;
}

pre {
  font-family: 'JetBrains Mono', 'Courier New', monospace;
  font-size: 8.5pt;
  background: #0f172a;
  color: #e2e8f0;
  padding: 14px 16px;
  border-radius: 8px;
  border-left: 4px solid #6366f1;
  line-height: 1.6;
  margin: 10px 0 14px 0;
  page-break-inside: avoid;
  white-space: pre-wrap;
  word-break: break-word;
}

pre code {
  background: none; color: inherit; padding: 0;
  border: none; border-radius: 0; font-size: inherit; white-space: inherit;
}

blockquote {
  margin: 12px 0; padding: 10px 16px;
  border-left: 4px solid #a5b4fc;
  background: #f8faff; color: #475569;
  border-radius: 0 6px 6px 0; font-style: italic;
}
blockquote p { margin: 0; }

table {
  width: 100%; border-collapse: collapse;
  margin: 12px 0 16px 0; font-size: 9.5pt;
  page-break-inside: avoid;
}
thead tr { background: #6366f1; color: #ffffff; }
thead th { padding: 8px 12px; font-weight: 600; text-align: left; letter-spacing: 0.3px; }
tbody tr:nth-child(even) { background: #f8faff; }
tbody tr:nth-child(odd)  { background: #ffffff; }
td { padding: 7px 12px; border-bottom: 1px solid #e2e8f0; vertical-align: top; line-height: 1.5; }
tbody tr:last-child td { border-bottom: none; }

hr {
  border: none; height: 1px;
  background: linear-gradient(to right, #6366f1, transparent);
  margin: 28px 0;
}

input[type="checkbox"] { margin-right: 6px; accent-color: #6366f1; }
"""

    full_css = font_face_css + body_css
    out = os.path.join(os.path.dirname(__file__), "pdf_styles.css")
    with open(out, "w", encoding="utf-8") as f:
        f.write(full_css)
    size_kb = os.path.getsize(out) // 1024
    print(f"Written: {out} ({size_kb} KB)")
    print("Done. Now run: md-to-pdf python_cp_mastery_plan.md --config-file pdf_config.json")

if __name__ == "__main__":
    main()
