#!/usr/bin/env python3
"""
BA Markdown → Word (.docx) Converter
Su dung chi stdlib Python — khong can cai them gi.
Usage:
    python3 convert_to_word.py                          # Convert tat ca project hien tai
    python3 convert_to_word.py projects/otp-login       # Convert 1 project cu the
    python3 convert_to_word.py projects/otp-login/01_BA_INTAKE.md  # Convert 1 file
"""

import os
import sys
import re
import zipfile
import shutil
from pathlib import Path
from datetime import datetime

# ─── DOCX XML templates ────────────────────────────────────────────────────────

CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
</Types>"""

RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

WORD_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
</Relationships>"""

SETTINGS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:defaultTabStop w:val="720"/>
</w:settings>"""

STYLES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
          xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml">
  <w:style w:type="paragraph" w:styleId="Normal" w:default="1">
    <w:name w:val="Normal"/>
    <w:pPr><w:spacing w:after="120"/></w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:sz w:val="22"/>
      <w:szCs w:val="22"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/>
    <w:pPr>
      <w:spacing w:before="240" w:after="120"/>
      <w:jc w:val="left"/>
    </w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:b/>
      <w:sz w:val="36"/>
      <w:szCs w:val="36"/>
      <w:color w:val="1F4E79"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/>
    <w:pPr>
      <w:spacing w:before="200" w:after="80"/>
    </w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:b/>
      <w:sz w:val="28"/>
      <w:szCs w:val="28"/>
      <w:color w:val="2E74B5"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading3">
    <w:name w:val="heading 3"/>
    <w:pPr>
      <w:spacing w:before="160" w:after="60"/>
    </w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:b/>
      <w:sz w:val="24"/>
      <w:szCs w:val="24"/>
      <w:color w:val="2E74B5"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="ListBullet">
    <w:name w:val="List Bullet"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr>
      <w:ind w:left="360" w:hanging="360"/>
      <w:spacing w:after="60"/>
    </w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="CodeBlock">
    <w:name w:val="Code Block"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr>
      <w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/>
      <w:ind w:left="360"/>
      <w:spacing w:after="60"/>
    </w:pPr>
    <w:rPr>
      <w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/>
      <w:sz w:val="18"/>
      <w:szCs w:val="18"/>
    </w:rPr>
  </w:style>
  <w:style w:type="table" w:styleId="TableGrid">
    <w:name w:val="Table Grid"/>
    <w:tblPr>
      <w:tblBorders>
        <w:top w:val="single" w:sz="4" w:space="0" w:color="2E74B5"/>
        <w:left w:val="single" w:sz="4" w:space="0" w:color="2E74B5"/>
        <w:bottom w:val="single" w:sz="4" w:space="0" w:color="2E74B5"/>
        <w:right w:val="single" w:sz="4" w:space="0" w:color="2E74B5"/>
        <w:insideH w:val="single" w:sz="4" w:space="0" w:color="BDD7EE"/>
        <w:insideV w:val="single" w:sz="4" w:space="0" w:color="BDD7EE"/>
      </w:tblBorders>
    </w:tblPr>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:sz w:val="20"/>
    </w:rPr>
  </w:style>
</w:styles>"""

# ─── XML escape ────────────────────────────────────────────────────────────────

def xe(text):
    """Escape XML special chars."""
    return (text
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;"))

# ─── Run formatters (bold, italic, code) ──────────────────────────────────────

def parse_inline(text):
    """Convert **bold**, *italic*, `code` to w:r XML runs."""
    runs = []
    # Pattern: **bold**, *italic*, `code`
    pattern = re.compile(r'(\*\*(.+?)\*\*|\*(.+?)\*|`(.+?)`|([^*`]+))')
    for m in pattern.finditer(text):
        if m.group(2):  # **bold**
            runs.append(f'<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">{xe(m.group(2))}</w:t></w:r>')
        elif m.group(3):  # *italic*
            runs.append(f'<w:r><w:rPr><w:i/></w:rPr><w:t xml:space="preserve">{xe(m.group(3))}</w:t></w:r>')
        elif m.group(4):  # `code`
            runs.append(f'<w:r><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:sz w:val="18"/><w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/></w:rPr><w:t xml:space="preserve">{xe(m.group(4))}</w:t></w:r>')
        elif m.group(5):  # plain text
            txt = m.group(5)
            if txt:
                runs.append(f'<w:r><w:t xml:space="preserve">{xe(txt)}</w:t></w:r>')
    return "".join(runs)

def make_para(text, style="Normal", extra_rpr=""):
    runs = parse_inline(text)
    if not runs:
        runs = f'<w:r><w:t></w:t></w:r>'
    return f'<w:p><w:pPr><w:pStyle w:val="{style}"/></w:pPr>{runs}</w:p>'

def make_heading(text, level):
    style = f"Heading{level}"
    clean = re.sub(r'^#{1,6}\s*', '', text)
    return make_para(clean, style)

def make_bullet(text):
    clean = re.sub(r'^\s*[-*]\s+', '', text)
    # Remove leading checkbox [ ] [x] [/]
    clean = re.sub(r'^\[[ x/]\]\s*', '', clean)
    runs = parse_inline(clean)
    return f'<w:p><w:pPr><w:pStyle w:val="ListBullet"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr></w:pPr>{runs}</w:p>'

def make_code_line(text):
    return f'<w:p><w:pPr><w:pStyle w:val="CodeBlock"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New"/><w:sz w:val="18"/></w:rPr><w:t xml:space="preserve">{xe(text)}</w:t></w:r></w:p>'

# ─── Table builder ─────────────────────────────────────────────────────────────

def make_table(rows):
    """rows: list of list of strings. First row = header."""
    xml = ['<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="0" w:type="auto"/><w:tblLook w:val="04A0"/></w:tblPr>']
    for i, row in enumerate(rows):
        xml.append('<w:tr>')
        is_header = (i == 0)
        for cell in row:
            fill = "2E74B5" if is_header else "FFFFFF"
            text_color = "FFFFFF" if is_header else "000000"
            bold = "<w:b/>" if is_header else ""
            runs = parse_inline(cell.strip())
            xml.append(f'''<w:tc>
  <w:tcPr>
    <w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>
    <w:tcMar><w:top w:w="60" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tcMar>
  </w:tcPr>
  <w:p><w:pPr><w:spacing w:after="60"/></w:pPr>
  <w:r><w:rPr>{bold}<w:color w:val="{text_color}"/><w:sz w:val="20"/></w:rPr><w:t xml:space="preserve">{xe(cell.strip())}</w:t></w:r>
  </w:p></w:tc>''')
        xml.append('</w:tr>')
    xml.append('</w:tbl><w:p/>')
    return "\n".join(xml)

# ─── Markdown parser ───────────────────────────────────────────────────────────

def md_to_docx_body(md_text):
    lines = md_text.splitlines()
    body_parts = []
    i = 0
    in_code = False
    code_lines = []
    table_lines = []
    in_table = False

    while i < len(lines):
        line = lines[i]

        # Code block
        if line.strip().startswith("```"):
            if in_code:
                # End code block
                for cl in code_lines:
                    body_parts.append(make_code_line(cl))
                body_parts.append('<w:p/>')
                code_lines = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        # Table detection
        if "|" in line:
            if not in_table:
                in_table = True
                table_lines = []
            # Skip separator rows like |---|---|
            if re.match(r'^\s*\|[\s\-:|]+\|\s*$', line):
                i += 1
                continue
            cells = [c for c in line.split("|") if c != ""]
            if cells:
                table_lines.append(cells)
            i += 1
            continue
        else:
            if in_table:
                if table_lines:
                    body_parts.append(make_table(table_lines))
                table_lines = []
                in_table = False

        # Headings
        if line.startswith("# "):
            body_parts.append(make_heading(line, 1))
        elif line.startswith("## "):
            body_parts.append(make_heading(line, 2))
        elif line.startswith("### "):
            body_parts.append(make_heading(line, 3))
        elif line.startswith("#### "):
            body_parts.append(make_heading(line, 3))
        # Bullet / checklist
        elif re.match(r'^\s*[-*]\s+', line):
            body_parts.append(make_bullet(line))
        # Horizontal rule
        elif re.match(r'^---+$', line.strip()):
            body_parts.append('<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="2E74B5"/></w:pBdr></w:pPr></w:p>')
        # Blank line
        elif line.strip() == "":
            body_parts.append('<w:p/>')
        # Normal paragraph
        else:
            body_parts.append(make_para(line))

        i += 1

    # Flush table if file ends in table
    if in_table and table_lines:
        body_parts.append(make_table(table_lines))

    return "\n".join(body_parts)

# ─── Numbering (for bullet lists) ──────────────────────────────────────────────

NUMBERING = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:abstractNum w:abstractNumId="0">
    <w:lvl w:ilvl="0">
      <w:start w:val="1"/>
      <w:numFmt w:val="bullet"/>
      <w:lvlText w:val="•"/>
      <w:lvlJc w:val="left"/>
      <w:pPr><w:ind w:left="360" w:hanging="360"/></w:pPr>
      <w:rPr><w:rFonts w:ascii="Symbol" w:hAnsi="Symbol"/></w:rPr>
    </w:lvl>
  </w:abstractNum>
  <w:num w:numId="1">
    <w:abstractNumId w:val="0"/>
  </w:num>
</w:numbering>"""

WORD_RELS_WITH_NUM = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>
</Relationships>"""

CONTENT_TYPES_WITH_NUM = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
  <Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>
</Types>"""

# ─── DOCX builder ──────────────────────────────────────────────────────────────

def build_docx(md_text, out_path):
    body = md_to_docx_body(md_text)
    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <w:body>
{body}
    <w:sectPr>
      <w:pgSz w:w="12240" w:h="15840"/>
      <w:pgMar w:top="1440" w:right="1080" w:bottom="1440" w:left="1080"/>
    </w:sectPr>
  </w:body>
</w:document>"""

    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES_WITH_NUM)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/document.xml", document_xml)
        z.writestr("word/styles.xml", STYLES)
        z.writestr("word/settings.xml", SETTINGS)
        z.writestr("word/numbering.xml", NUMBERING)
        z.writestr("word/_rels/document.xml.rels", WORD_RELS_WITH_NUM)

    print(f"  ✅ {out_path}")

# ─── Main ──────────────────────────────────────────────────────────────────────

def convert_file(md_path, output_dir=None):
    md_path = Path(md_path)
    if output_dir:
        out_dir = Path(output_dir)
    else:
        out_dir = md_path.parent / "word_output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / (md_path.stem + ".docx")
    text = md_path.read_text(encoding="utf-8")
    build_docx(text, str(out_path))
    return out_path

def convert_directory(dir_path):
    dir_path = Path(dir_path)
    output_dir = dir_path / "word_output"
    md_files = sorted(dir_path.glob("*.md"))
    if not md_files:
        print(f"  ⚠️  Khong tim thay file .md trong {dir_path}")
        return
    print(f"\n📁 Convert {len(md_files)} file tu: {dir_path}")
    print(f"   → Output: {output_dir}\n")
    for f in md_files:
        convert_file(f, output_dir)
    print(f"\n✨ Xong! {len(md_files)} file Word da duoc tao tai:\n   {output_dir}\n")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        # Default: convert all projects
        base = Path(__file__).parent / "projects"
        for proj in sorted(base.iterdir()):
            if proj.is_dir():
                convert_directory(proj)
    else:
        target = Path(sys.argv[1])
        if target.is_dir():
            convert_directory(target)
        elif target.suffix == ".md":
            out = convert_file(target)
            print(f"\n✨ Da tao: {out}\n")
        else:
            print("Usage: python3 convert_to_word.py [thu_muc_project hoac file.md]")
