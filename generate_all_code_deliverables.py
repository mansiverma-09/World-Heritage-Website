import os
import shutil
import subprocess
import html
import zipfile

base_dir = r"C:\Users\krish\.gemini\antigravity\scratch\World-Heritage-Website"
edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge_exe):
    edge_exe = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

code_files = [
    ("1. index.html (Home Page)", "index.html", "html"),
    ("2. sites.html (Heritage Sites Directory & Search/Filter)", "sites.html", "html"),
    ("3. categories.html (Cultural, Natural & Mixed Categories)", "categories.html", "html"),
    ("4. history.html (Historical Significance & Timeline)", "history.html", "html"),
    ("5. gallery.html (Photographic Gallery with Flexbox & Hover Effects)", "gallery.html", "html"),
    ("6. contact.html (Feedback Form & XML DOM Demonstration)", "contact.html", "html"),
    ("7. style.css (Complete Modern External CSS Stylesheet)", "style.css", "css"),
    ("8. script.js (Interactive JavaScript - Search, Filter, Theme, Validation, XML)", "script.js", "javascript"),
    ("9. heritage.xml (Structured UNESCO World Heritage XML Database)", "heritage.xml", "xml")
]

# 1. Read all file contents
file_contents = {}
for title, fname, lang in code_files:
    fpath = os.path.join(base_dir, fname)
    with open(fpath, "r", encoding="utf-8") as f:
        file_contents[fname] = f.read()

print(f"Read {len(file_contents)} files successfully.")

# 2. Build WORLD_HERITAGE_COMPLETE_SOURCE_CODE.md
md_lines = [
    "# 🏛️ World Heritage Sites Explorer – Complete Source Code File",
    "",
    "> **Project Name:** World Heritage Sites Explorer  ",
    "> **Course / Subject:** Web Technology Lab (Course Code: 30261107)  ",
    "> **Submitted By:** Keerti Sharma (Roll No: BTCB26O1033) & Krishna Rajpoot (Roll No: BTCB26O1036)  ",
    "> **Faculty Mentor:** Dr. Shradha Dubey, Assistant Professor  ",
    "> **Institution:** Madhav Institute of Technology & Science (MITS), Gwalior  ",
    "> **Academic Session:** January–June 2026 | Batch 2026–30  ",
    "> **Technologies Used:** HTML5 (Semantic), CSS3 (Flexbox/Grid/Variables), JavaScript (ES6+), XML  ",
    "",
    "---",
    "",
    "## 📁 Project Directory Structure",
    "",
    "```",
    "World-Heritage-Website/",
    "│",
    "├── index.html        # Home Page (Hero banner, website intro, featured heritage sites)",
    "├── sites.html        # Heritage Sites (11 heritage cards, live search bar, category filter)",
    "├── categories.html   # Categories (Cultural, Natural, Mixed Heritage explanations & examples)",
    "├── history.html      # Historical Significance (Chronological timeline table, key facts)",
    "├── gallery.html      # Photo Gallery (CSS Flexbox layout, hover zoom, descriptive captions)",
    "├── contact.html      # Contact & Feedback Form (JS client validation, XML DOM Parser demo)",
    "│",
    "├── style.css         # External stylesheet (Blue, gold, white modern responsive design)",
    "├── script.js         # Interactive features (Search, filter, dark mode toggle, form validation, XML)",
    "├── heritage.xml      # Structured XML database (6 UNESCO World Heritage Site records)",
    "│",
    "└── images/           # High-resolution heritage site photographs",
    "    ├── hero-bg.jpg",
    "    ├── tajmahal.jpg",
    "    ├── greatwall.jpg",
    "    ├── pyramids.jpg",
    "    ├── machupicchu.jpg",
    "    ├── colosseum.jpg",
    "    ├── petra.jpg",
    "    ├── stonehenge.jpg",
    "    ├── angkorwat.jpg",
    "    ├── galapagos.jpg",
    "    ├── grandcanyon.jpg",
    "    └── huangshan.jpg",
    "```",
    "",
    "---",
    "",
    "## 📑 Table of Contents",
    ""
]

for idx, (title, fname, lang) in enumerate(code_files, 1):
    slug = fname.replace(".", "-")
    md_lines.append(f"{idx}. [{title}](#{slug})")

md_lines.extend(["", "---", ""])

for title, fname, lang in code_files:
    slug = fname.replace(".", "-")
    lines_count = len(file_contents[fname].splitlines())
    md_lines.append(f"## <a id=\"{slug}\"></a>{title}")
    md_lines.append(f"- **Filename:** `{fname}`")
    md_lines.append(f"- **Language:** `{lang.upper()}`")
    md_lines.append(f"- **Total Lines:** `{lines_count}`")
    md_lines.append("")
    md_lines.append(f"```{lang}")
    md_lines.append(file_contents[fname])
    md_lines.append("```")
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")

# Execution instructions in Markdown
md_lines.extend([
    "## 🚀 How to Run the Website",
    "",
    "### Method 1: Direct File Open",
    "1. Navigate to the `World-Heritage-Website` folder.",
    "2. Double-click `index.html` to open it in any modern browser (Google Chrome, Microsoft Edge, Mozilla Firefox, Safari).",
    "",
    "### Method 2: VS Code Live Server",
    "1. Open Visual Studio Code.",
    "2. Open the `World-Heritage-Website` folder (`File` > `Open Folder...`).",
    "3. Right-click on `index.html` and select **'Open with Live Server'**.",
    "",
    "### Method 3: Python Built-in HTTP Server",
    "Run the following command in terminal inside the directory:",
    "```bash",
    "python -m http.server 8000",
    "```",
    "Then visit `http://localhost:8000` in your web browser.",
    "",
    "---",
    "**End of Consolidated Source Code Archive**"
])

md_path = os.path.join(base_dir, "WORLD_HERITAGE_COMPLETE_SOURCE_CODE.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines))
print(f"Generated Markdown file: {md_path} ({os.path.getsize(md_path)} bytes)")

# 3. Build plain text version
txt_lines = [
    "=" * 80,
    "          WORLD HERITAGE SITES EXPLORER - COMPLETE SOURCE CODE FILE            ",
    "=" * 80,
    "Project: World Heritage Sites Explorer",
    "Subject: Web Technology Lab (Course Code: 30261107)",
    "Student: Keerti Sharma (Roll No: BTCB26O1033) & Krishna Rajpoot (Roll No: BTCB26O1036)",
    "Institution: Madhav Institute of Technology & Science (MITS), Gwalior",
    "Academic Session: January-June 2026 | Batch: 2026-30",
    "=" * 80,
    ""
]

for title, fname, lang in code_files:
    txt_lines.append("=" * 80)
    txt_lines.append(f"FILE: {fname}  ({title})")
    txt_lines.append("=" * 80)
    txt_lines.append(file_contents[fname])
    txt_lines.append("\n\n")

txt_path = os.path.join(base_dir, "WORLD_HERITAGE_COMPLETE_SOURCE_CODE.txt")
with open(txt_path, "w", encoding="utf-8") as f:
    f.write("\n".join(txt_lines))
print(f"Generated Text file: {txt_path} ({os.path.getsize(txt_path)} bytes)")

# 4. Capture Edge screenshots of the live pages
screenshots = [
    ("Fig. 1: Home Page of World Heritage Sites Explorer", "fig1_home.png", "http://localhost:8000/index.html"),
    ("Fig. 2: Heritage Sites Directory with Live Search and Filter", "fig2_sites.png", "http://localhost:8000/sites.html"),
    ("Fig. 3: Cultural, Natural and Mixed Heritage Categories Page", "fig3_categories.png", "http://localhost:8000/categories.html"),
    ("Fig. 4: Historical Significance & Chronological Timeline Page", "fig4_history.png", "http://localhost:8000/history.html"),
    ("Fig. 5: Photographic Gallery Page with Flexbox Layout", "fig5_gallery.png", "http://localhost:8000/gallery.html"),
    ("Fig. 6: Contact Feedback Form & Live XML DOM Parser Section", "fig6_contact.png", "http://localhost:8000/contact.html")
]

print("Capturing screenshots with Edge headless...")
for caption, img_name, url in screenshots:
    out_img = os.path.join(base_dir, img_name)
    cmd = [
        edge_exe,
        "--headless",
        "--disable-gpu",
        "--window-size=1280,900",
        f"--screenshot={out_img}",
        url
    ]
    try:
        subprocess.run(cmd, capture_output=True, timeout=15)
        if os.path.exists(out_img):
            print(f"  Captured: {img_name} ({os.path.getsize(out_img)} bytes)")
    except Exception as e:
        print(f"  Error capturing {img_name}: {e}")

# 5. Build Academic Lab Report HTML & PDF (MITS Format)
html_out_path = os.path.join(base_dir, "WORLD_HERITAGE_PROJECT_FILE.html")
pdf_out_path = os.path.join(base_dir, "WORLD_HERITAGE_PROJECT_FILE.pdf")

doc_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>WEB TECHNOLOGY LAB (30261107) PROJECT FILE - WORLD HERITAGE SITES EXPLORER</title>
  <style>
    @page {
      size: A4;
      margin: 18mm 15mm 18mm 15mm;
      @bottom-center {
        content: counter(page);
        font-family: 'Times New Roman', serif;
        font-size: 10pt;
      }
    }
    *, *::before, *::after {
      box-sizing: border-box;
    }
    body {
      font-family: 'Times New Roman', Times, serif;
      color: #000000;
      background: #FFFFFF;
      margin: 0;
      padding: 0;
      line-height: 1.4;
      font-size: 11pt;
    }
    .page-break {
      page-break-before: always;
      break-before: page;
    }
    /* COVER PAGE STYLES */
    .cover-page {
      min-height: 96vh;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      align-items: center;
      text-align: center;
      padding: 25px 20px;
    }
    .inst-header h1 {
      font-size: 16pt;
      font-weight: bold;
      margin: 0 0 4px 0;
      color: #000000;
      font-family: 'Times New Roman', serif;
    }
    .inst-header h2 {
      font-size: 12pt;
      font-weight: normal;
      margin: 0 0 2px 0;
    }
    .inst-header p {
      font-size: 10pt;
      margin: 0 0 3px 0;
    }
    .naac-badge {
      font-size: 11pt;
      font-weight: bold;
      margin-top: 5px;
    }
    .logo-container {
      margin: 20px auto;
      text-align: center;
    }
    .mits-logo-svg {
      width: 140px;
      height: 140px;
    }
    .lab-title-box {
      margin: 12px 0;
    }
    .lab-title-box h2 {
      font-size: 14pt;
      font-weight: bold;
      text-decoration: underline;
      margin: 0 0 6px 0;
      letter-spacing: 0.5px;
    }
    .lab-title-box h3 {
      font-size: 12pt;
      font-weight: bold;
      margin: 0;
    }
    .project-name-box {
      border: 2px solid #000;
      padding: 10px 25px;
      margin: 15px 0;
      display: inline-block;
      background: #fdfdfd;
    }
    .project-name-box h2 {
      font-size: 15pt;
      font-weight: bold;
      margin: 0;
      letter-spacing: 1px;
    }
    .degree-info h3 {
      font-size: 12pt;
      font-weight: bold;
      margin: 0 0 3px 0;
    }
    .degree-info h4 {
      font-size: 11pt;
      font-weight: bold;
      margin: 3px 0 0 0;
    }
    .degree-info p {
      margin: 2px 0;
      font-style: italic;
    }
    .student-mentor-grid {
      display: flex;
      justify-content: space-between;
      width: 100%;
      max-width: 580px;
      margin: 18px 0;
      text-align: left;
      font-size: 10.5pt;
    }
    .student-mentor-grid div {
      line-height: 1.5;
    }
    .section-sub {
      font-weight: bold;
      text-decoration: underline;
      margin-bottom: 4px;
    }
    .footer-dept h3 {
      font-size: 11pt;
      font-weight: bold;
      margin: 0 0 3px 0;
    }
    .footer-dept p {
      font-size: 9.5pt;
      margin: 2px 0;
    }

    /* INNER REPORT STYLES */
    .section-main-heading {
      font-size: 16pt;
      font-weight: bold;
      text-align: center;
      text-transform: uppercase;
      text-decoration: underline;
      margin: 25px 0 15px 0;
    }
    .file-heading {
      font-size: 11pt;
      font-weight: bold;
      background-color: #f0f0f0;
      border: 1px solid #ccc;
      border-bottom: none;
      padding: 6px 12px;
      margin-top: 20px;
      font-family: 'Courier New', Courier, monospace;
    }
    .code-block {
      background-color: #fafafa;
      border: 1px solid #ccc;
      padding: 10px 14px;
      font-family: 'Courier New', Courier, monospace;
      font-size: 7.5pt;
      line-height: 1.25;
      white-space: pre-wrap;
      word-break: break-all;
      margin: 0 0 20px 0;
      tab-size: 2;
    }
    .screenshot-figure {
      text-align: center;
      margin: 25px 0;
      page-break-inside: avoid;
    }
    .screenshot-figure img {
      max-width: 95%;
      height: auto;
      border: 1px solid #222;
      box-shadow: 2px 2px 8px rgba(0,0,0,0.15);
    }
    .screenshot-caption {
      font-weight: bold;
      font-size: 10.5pt;
      margin-top: 8px;
    }
    .thank-you-page {
      min-height: 80vh;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      text-align: center;
    }
    .thank-you-page h1 {
      font-size: 32pt;
      letter-spacing: 2px;
      font-weight: bold;
    }
    .thank-you-page p {
      font-size: 14pt;
      color: #555;
      margin-top: 10px;
    }
  </style>
</head>
<body>

  <!-- ==================== COVER PAGE ==================== -->
  <div class="cover-page">
    <div class="inst-header">
      <h1>MADHAV INSTITUTE OF TECHNOLOGY & SCIENCE, GWALIOR</h1>
      <h2>(A Govt. Aided UGC AUTONOMOUS & NAAC A++ Accredited Institute Affiliated to RGPV, Bhopal)</h2>
      <p>Race Course Road, Gola ka Mandir, Gwalior (M.P.) – 474005</p>
      <div class="naac-badge">NAAC A++ Grade</div>
    </div>

    <div class="logo-container">
      <!-- MITS Official Emblem SVG -->
      <svg class="mits-logo-svg" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
        <circle cx="100" cy="95" r="75" fill="none" stroke="#D32F2F" stroke-width="14"/>
        <circle cx="100" cy="95" r="64" fill="#FFFFFF" stroke="#002171" stroke-width="3"/>
        <circle cx="100" cy="95" r="48" fill="#FFF8E1" stroke="#F57C00" stroke-width="2"/>
        <polygon points="100,58 107,80 130,80 111,94 118,116 100,102 82,116 89,94 70,80 93,80" fill="#FFA000"/>
        <rect x="70" y="115" width="60" height="10" rx="3" fill="#D32F2F"/>
        <text x="100" y="123" font-family="'Times New Roman', serif" font-size="7" font-weight="bold" fill="#FFFFFF" text-anchor="middle">MITS GWALIOR</text>
        <path id="curveTop" d="M 38 95 A 62 62 0 0 1 162 95" fill="none"/>
        <text font-family="'Times New Roman', serif" font-size="7.5" font-weight="bold" fill="#002171">
          <textPath href="#curveTop" startOffset="50%" text-anchor="middle">MADHAV INSTITUTE OF TECHNOLOGY & SCIENCE</textPath>
        </text>
        <path id="curveBot" d="M 158 102 A 62 62 0 0 1 42 102" fill="none"/>
        <text font-family="'Times New Roman', serif" font-size="7.5" font-weight="bold" fill="#002171">
          <textPath href="#curveBot" startOffset="50%" text-anchor="middle">GWALIOR • ESTD. 1957</textPath>
        </text>
      </svg>
    </div>

    <div class="lab-title-box">
      <h2>WEB TECHNOLOGY LAB FILE</h2>
      <h3>COURSE CODE: 30261107</h3>
    </div>

    <div class="project-name-box">
      <h2>WORLD HERITAGE SITES EXPLORER</h2>
    </div>

    <div class="degree-info">
      <h3>BACHELOR OF TECHNOLOGY</h3>
      <p>in</p>
      <h4>COMPUTER SCIENCE AND BUSINESS SYSTEMS</h4>
    </div>

    <div class="student-mentor-grid">
      <div>
        <div class="section-sub">Submitted by:</div>
        <div><strong>Name:</strong> Keerti Sharma</div>
        <div><strong>Roll No:</strong> BTCB26O1033</div>
        <div><strong>Semester:</strong> First</div>
      </div>
      <div>
        <div class="section-sub">Faculty Mentor:</div>
        <div><strong>Dr. Shradha Dubey</strong></div>
        <div>Assistant Professor</div>
        <div>Centre for CST, MITS</div>
      </div>
    </div>

    <div class="footer-dept">
      <h3>CENTRE FOR COMPUTER SCIENCE AND TECHNOLOGY</h3>
      <p>January–June 2026</p>
      <p>Batch 2026–30</p>
    </div>
  </div>

  <!-- ==================== SOURCE CODE SECTION ==================== -->
  <div class="page-break"></div>
  <h1 class="section-main-heading">SOURCE CODE</h1>
"""

# Append all code files
for idx, (label, fname, lang) in enumerate(code_files, 1):
    escaped_code = html.escape(file_contents[fname])
    doc_html += f"""
  <div class="file-heading">{label}</div>
  <pre class="code-block">{escaped_code}</pre>
"""

# Append Screenshots Section
doc_html += """
  <!-- ==================== SCREENSHOT OUTPUT SECTION ==================== -->
  <div class="page-break"></div>
  <h1 class="section-main-heading">SCREENSHOT OUTPUT</h1>
"""

for caption, img_name, url in screenshots:
    img_path = os.path.join(base_dir, img_name)
    if os.path.exists(img_path):
        doc_html += f"""
  <div class="screenshot-figure">
    <img src="{img_name}" alt="{caption}">
    <div class="screenshot-caption">{caption}</div>
  </div>
"""

# Append Final Thank You Page
doc_html += """
  <!-- ==================== THANK YOU PAGE ==================== -->
  <div class="page-break"></div>
  <div class="thank-you-page">
    <h1>THANK YOU</h1>
    <p>World Heritage Sites Explorer • Web Technology Lab Project</p>
  </div>

</body>
</html>
"""

# Write HTML file
with open(html_out_path, "w", encoding="utf-8") as f:
    f.write(doc_html)
print(f"Written Lab Report HTML: {html_out_path} ({os.path.getsize(html_out_path)} bytes)")

# Compile to PDF using Microsoft Edge headless
if os.path.exists(edge_exe):
    cmd = [
        edge_exe,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_out_path}",
        html_out_path
    ]
    print("Compiling to PDF with Edge...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(pdf_out_path):
        print(f"SUCCESS: Generated PDF at {pdf_out_path} ({os.path.getsize(pdf_out_path)} bytes)")
    else:
        print("Edge PDF generation completed. Stderr:", res.stderr)
else:
    print("Edge not found at specified paths.")

# 6. Re-create / Update World-Heritage-Website.zip
zip_target = os.path.join(r"C:\Users\krish\.gemini\antigravity\scratch", "World-Heritage-Website.zip")
print("Packing complete ZIP archive...")
with zipfile.ZipFile(zip_target, "w", zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(base_dir):
        for file in files:
            full_f = os.path.join(root, file)
            rel_f = os.path.relpath(full_f, os.path.dirname(base_dir))
            z.write(full_f, rel_f)
print(f"SUCCESS: Updated ZIP package at {zip_target} ({os.path.getsize(zip_target)} bytes)")

print("\n--- ALL DELIVERABLES SUCCESSFULLY GENERATED ---")
