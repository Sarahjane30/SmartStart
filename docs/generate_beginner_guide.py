"""Generate beginner Word guide for core SmartStart (waters-intro-scroll, no companion apps)."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = Path(__file__).resolve().parent / "SmartStart_Beginner_Run_Guide.docx"
ZIP_NAME = "SmartStart.zip"
SOURCE_BRANCH = "cursor/waters-intro-scroll-76dd"


def set_run_font(run, name="Calibri", size=11, bold=False, italic=False, color=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def add_heading_styled(doc, text, level=1):
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        if level == 1:
            set_run_font(run, size=18, bold=True, color=RGBColor(0x1A, 0x3A, 0x5C))
        elif level == 2:
            set_run_font(run, size=14, bold=True, color=RGBColor(0x2C, 0x5F, 0x8A))
        else:
            set_run_font(run, size=12, bold=True, color=RGBColor(0x3D, 0x6B, 0x8F))
    return p


def add_para(doc, text, *, bold=False, italic=False, size=11, space_after=8):
    p = doc.add_paragraph()
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, italic=italic)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    return p


def add_bullet(doc, text, *, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    if bold_prefix:
        r1 = p.add_run(bold_prefix)
        set_run_font(r1, bold=True)
        r2 = p.add_run(text)
        set_run_font(r2)
    else:
        run = p.add_run(text)
        set_run_font(run)
    p.paragraph_format.space_after = Pt(4)
    return p


def add_numbered(doc, text):
    p = doc.add_paragraph(style="List Number")
    run = p.add_run(text)
    set_run_font(run)
    p.paragraph_format.space_after = Pt(4)
    return p


def add_callout(doc, title, body):
    p = doc.add_paragraph()
    r1 = p.add_run(f"{title}: ")
    set_run_font(r1, bold=True, color=RGBColor(0x8A, 0x5A, 0x00))
    r2 = p.add_run(body)
    set_run_font(r2, italic=True, color=RGBColor(0x5A, 0x4A, 0x20))
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.left_indent = Inches(0.15)
    return p


def add_code_block(doc, lines):
    if isinstance(lines, str):
        lines = lines.strip("\n").splitlines()
    for i, line in enumerate(lines):
        p = doc.add_paragraph()
        run = p.add_run(line if line else " ")
        set_run_font(run, name="Consolas", size=10, color=RGBColor(0x1E, 0x1E, 0x1E))
        p.paragraph_format.space_before = Pt(0 if i else 4)
        p.paragraph_format.space_after = Pt(0 if i < len(lines) - 1 else 8)
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.line_spacing = 1.15
    return


def build():
    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run("SmartStart")
    set_run_font(r, size=28, bold=True, color=RGBColor(0x1A, 0x3A, 0x5C))
    title.paragraph_format.space_after = Pt(4)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = subtitle.add_run("Extract the ZIP & Run SmartStart")
    set_run_font(r, size=16, bold=True, color=RGBColor(0x2C, 0x5F, 0x8A))
    subtitle.paragraph_format.space_after = Pt(4)

    tag = doc.add_paragraph()
    tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = tag.add_run(
        "Absolute beginners — no Visual Studio Code, no Git\n"
        f"Core SmartStart only (from {SOURCE_BRANCH})\n"
        "No iCIMS • No Jira • No ServiceNow • No IRA desktop to start"
    )
    set_run_font(r, size=11, italic=True, color=RGBColor(0x55, 0x55, 0x55))
    tag.paragraph_format.space_after = Pt(18)

    add_heading_styled(doc, "1. What this ZIP is", level=1)
    add_para(
        doc,
        f"This guide uses {ZIP_NAME}: the latest core SmartStart web app, taken from the "
        f"{SOURCE_BRANCH} branch, with companion apps removed so you only run one website.",
    )
    add_para(doc, "You will open a Sign-in portal, then use Employer or Employee views. That is all.")
    add_callout(
        doc,
        "Note",
        "You may still see a small folder named ira inside the project. That is an internal "
        "library the website needs. You do not install or start a separate IRA app.",
    )

    add_heading_styled(doc, "2. What you need", level=1)
    add_bullet(doc, f"The file {ZIP_NAME} (next to this Word guide / in the docs folder)")
    add_bullet(doc, "A Windows PC or a Mac")
    add_bullet(doc, "A browser (Chrome, Edge, Safari, or Firefox)")
    add_bullet(doc, "Internet once, only if Python is not installed yet")

    add_heading_styled(doc, "3. Extract (unzip) SmartStart.zip", level=1)

    add_heading_styled(doc, "Windows", level=2)
    add_numbered(doc, f"Find {ZIP_NAME}.")
    add_numbered(doc, "Right-click → Extract All… → choose Desktop → Extract.")
    add_numbered(
        doc,
        "Open the SmartStart folder. You should see backend, frontend, tests, and pyproject.toml. "
        "You should NOT need to open or start anything named icims, jira, or servicenow — those are not in this pack.",
    )

    add_heading_styled(doc, "Mac", level=2)
    add_numbered(doc, f"Double-click {ZIP_NAME}.")
    add_numbered(doc, "Drag the SmartStart folder to your Desktop.")
    add_numbered(doc, "Confirm you see backend, frontend, tests, and pyproject.toml.")

    add_callout(
        doc,
        "Important",
        "Work from the unzipped SmartStart folder, not from inside the .zip file.",
    )

    add_heading_styled(doc, "4. Install Python (only if needed)", level=1)
    add_para(doc, "SmartStart needs Python 3.11 or newer.")

    add_heading_styled(doc, "Check first", level=2)
    add_para(doc, "Windows: Start → type cmd → open Command Prompt.")
    add_para(doc, "Mac: Command (⌘) + Space → Terminal → Enter.")
    add_code_block(
        doc,
        [
            "python --version",
            "python3 --version",
        ],
    )
    add_para(
        doc,
        "If you see 3.11 or higher, skip install. Remember whether python or python3 worked.",
    )

    add_heading_styled(doc, "Install on Windows", level=2)
    add_numbered(doc, "Go to https://www.python.org/downloads/ and download Python 3.11+.")
    add_numbered(
        doc,
        "Run the installer. CRITICAL: check “Add python.exe to PATH”, then Install Now.",
    )
    add_numbered(doc, "Close and reopen Command Prompt. Check python --version again.")

    add_heading_styled(doc, "Install on Mac", level=2)
    add_numbered(doc, "Download Python 3.11+ from https://www.python.org/downloads/")
    add_numbered(doc, "Open the .pkg and finish the installer.")
    add_numbered(doc, "If “Install Certificates.command” appears, double-click it once.")
    add_numbered(doc, "Reopen Terminal and check python3 --version.")

    add_heading_styled(doc, "5. Open a terminal inside the SmartStart folder", level=1)

    add_heading_styled(doc, "Windows", level=2)
    add_numbered(doc, "Open the unzipped SmartStart folder.")
    add_numbered(doc, "Click the address bar, type cmd, press Enter.")

    add_heading_styled(doc, "Mac", level=2)
    add_numbered(doc, "Open Terminal.")
    add_numbered(doc, "Type cd then a space, drag the SmartStart folder in, press Enter.")

    add_heading_styled(doc, "Confirm", level=2)
    add_code_block(
        doc,
        [
            "dir          (Windows)",
            "ls           (Mac)",
        ],
    )
    add_para(
        doc,
        "You must see backend, frontend, and pyproject.toml before continuing.",
    )

    add_heading_styled(doc, "6. Install once, then start SmartStart", level=1)

    add_heading_styled(doc, "Step A — Install (first time only)", level=2)
    add_code_block(doc, 'python -m pip install -e ".[dev]"')
    add_para(doc, "If needed:")
    add_code_block(doc, 'python3 -m pip install -e ".[dev]"')
    add_para(
        doc,
        "Wait until scrolling stops. Keep the quotation marks around .[dev].",
    )

    add_heading_styled(doc, "Step B — Start the app", level=2)
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8000")
    add_para(doc, "Or:")
    add_code_block(doc, "python3 -m uvicorn backend.main:app --reload --port 8000")
    add_para(
        doc,
        "Leave this window open. You should see Uvicorn running on http://127.0.0.1:8000.",
    )

    add_heading_styled(doc, "Step C — Open SmartStart in your browser", level=2)
    add_code_block(doc, "http://127.0.0.1:8000/")
    add_para(
        doc,
        "You should see the SmartStart Sign-in portal. From there you can open Employer or Employee views.",
    )
    add_bullet(doc, " http://127.0.0.1:8000/employer", bold_prefix="Employer Command Center —")
    add_bullet(doc, " http://127.0.0.1:8000/employee", bold_prefix="Employee Experience —")
    add_bullet(doc, " http://127.0.0.1:8000/ai", bold_prefix="AI features —")
    add_bullet(doc, " http://127.0.0.1:8000/docs", bold_prefix="API docs —")
    add_para(
        doc,
        "To stop later: click the terminal and press Ctrl + C (Control + C on Mac, not Command + C).",
    )

    add_heading_styled(doc, "7. Troubleshooting", level=1)

    add_heading_styled(doc, "“python is not recognized” / “command not found”", level=2)
    add_bullet(doc, "Try python3 instead of python.")
    add_bullet(doc, "Windows: reinstall Python with “Add Python to PATH” checked.")

    add_heading_styled(doc, "Wrong folder", level=2)
    add_para(
        doc,
        "cd into the unzipped SmartStart folder that contains backend and frontend, then retry.",
    )

    add_heading_styled(doc, "pip permission errors", level=2)
    add_code_block(doc, 'python -m pip install --user -e ".[dev]"')

    add_heading_styled(doc, "Port 8000 already in use", level=2)
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8001")
    add_para(doc, "Then open http://127.0.0.1:8001/")

    add_heading_styled(doc, "Browser can’t connect", level=2)
    add_bullet(doc, "Keep the uvicorn terminal open.")
    add_bullet(doc, "Use http://127.0.0.1:8000/ (not https).")

    add_heading_styled(doc, "Still looks like the old first version", level=2)
    add_para(
        doc,
        f"Stop the old app, delete the old unzipped folder, extract this {ZIP_NAME} again, "
        "reinstall, restart, and hard-refresh the browser (Ctrl + F5). "
        "The latest UI starts at a Sign-in portal, not a lone Command Center table.",
    )

    add_heading_styled(doc, "8. Next time (cheat sheet)", level=1)
    add_numbered(doc, "Open Command Prompt / Terminal.")
    add_numbered(doc, "cd into the unzipped SmartStart folder.")
    add_numbered(doc, "Start:")
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8000")
    add_numbered(doc, "Open http://127.0.0.1:8000/")
    add_numbered(doc, "Stop with Ctrl + C when finished.")

    add_heading_styled(doc, "9. Tiny glossary", level=1)
    add_bullet(doc, f" {ZIP_NAME} — extract before running.", bold_prefix="ZIP —")
    add_bullet(doc, " free program that runs SmartStart (need 3.11+).", bold_prefix="Python —")
    add_bullet(doc, " Command Prompt (Windows) or Terminal (Mac).", bold_prefix="Terminal —")
    add_bullet(doc, " move into a folder.", bold_prefix="cd —")
    add_bullet(doc, " your computer + SmartStart’s door number.", bold_prefix="http://127.0.0.1:8000/ —")

    add_para(
        doc,
        "Success: the browser shows the SmartStart Sign-in portal from one local website on port 8000.",
        italic=True,
    )

    doc.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
