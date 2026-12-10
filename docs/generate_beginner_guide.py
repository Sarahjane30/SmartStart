"""Generate the SmartStart beginner Word guide for the LATEST ZIP (v0.6 portal build)."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = Path(__file__).resolve().parent / "SmartStart_Beginner_Run_Guide.docx"
ZIP_NAME = "SmartStart.zip"
VERSION_LABEL = "latest build (v0.6 — Layers 1–4 + portal, IRA, companions)"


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
    r = subtitle.add_run("Extract the ZIP & Run the Latest Version")
    set_run_font(r, size=16, bold=True, color=RGBColor(0x2C, 0x5F, 0x8A))
    subtitle.paragraph_format.space_after = Pt(4)

    tag = doc.add_paragraph()
    tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = tag.add_run(
        "For absolute beginners — no Visual Studio Code, no Git\n"
        f"Uses {ZIP_NAME} — {VERSION_LABEL}"
    )
    set_run_font(r, size=11, italic=True, color=RGBColor(0x55, 0x55, 0x55))
    tag.paragraph_format.space_after = Pt(18)

    # --- Why your old run looked like v1 ---
    add_heading_styled(doc, "0. If you already ran an older SmartStart", level=1)
    add_para(
        doc,
        "The first SmartStart (Layers 1–2 only) opens straight into a Command Center dashboard. "
        "The latest SmartStart opens a Sign-in / portal page where you choose Employer or Employee.",
    )
    add_para(doc, "You are on the old version if:")
    add_bullet(doc, "The browser title or page jumps straight into a joiner table with no Employer / Employee choice")
    add_bullet(doc, "Your folder has only backend, frontend, docs, tests (no icims, ira, jira, servicenow, preboarding, ithelp)")
    add_para(
        doc,
        "Fix: stop the old app (Ctrl + C in the terminal), delete or ignore the old unzipped folder, "
        f"and use the file named {ZIP_NAME} from the docs folder (bundled with this guide). "
        "Then follow Section 2 below.",
    )
    add_callout(
        doc,
        "How to know you have the latest ZIP",
        f"After unzipping {ZIP_NAME}, the SmartStart folder must contain folders like "
        "icims, ira, jira, servicenow, preboarding, and ithelp — not only backend and frontend.",
    )

    # --- What this is ---
    add_heading_styled(doc, "1. What you will run", level=1)
    add_para(
        doc,
        "SmartStart is a practice (sandbox) employee-experience platform. All data is fake / synthetic. "
        "The latest build includes:",
    )
    add_bullet(doc, " Employer / Employee sign-in portal", bold_prefix="Portal —")
    add_bullet(doc, " Command Center for HR / IT / Manager / Ops", bold_prefix="Employer —")
    add_bullet(doc, " Intern / FTE dashboards", bold_prefix="Employee —")
    add_bullet(doc, " chatbot / predict / recommend screens", bold_prefix="AI features —")
    add_bullet(
        doc,
        " optional mock iCIMS, ServiceNow, Jira, Waters Welcome, and IRA desktop companion",
        bold_prefix="Companions —",
    )

    # --- What you need ---
    add_heading_styled(doc, "2. What you need", level=1)
    add_bullet(doc, f"The file {ZIP_NAME} (the latest pack — sit it next to this Word guide, or find it in the docs folder)")
    add_bullet(doc, "A Windows PC or a Mac")
    add_bullet(doc, "A web browser (Chrome, Edge, Safari, or Firefox)")
    add_bullet(doc, "Internet once, if Python is not installed yet")

    # --- Extract ---
    add_heading_styled(doc, "3. Extract (unzip) SmartStart.zip", level=1)
    add_para(
        doc,
        f"Use {ZIP_NAME} only — not an older SmartStart-main.zip from the first version.",
    )

    add_heading_styled(doc, "Windows", level=2)
    add_numbered(doc, f"Find {ZIP_NAME}.")
    add_numbered(doc, "Right-click → Extract All… → choose Desktop → Extract.")
    add_numbered(
        doc,
        "Open the new SmartStart folder. Confirm you see backend, frontend, icims, ira, jira, "
        "servicenow, preboarding, ithelp, and pyproject.toml.",
    )

    add_heading_styled(doc, "Mac", level=2)
    add_numbered(doc, f"Double-click {ZIP_NAME}.")
    add_numbered(doc, "Drag the SmartStart folder to your Desktop.")
    add_numbered(
        doc,
        "Open it and confirm the same folders listed above (including icims / ira / jira / servicenow).",
    )
    add_callout(
        doc,
        "Important",
        "Always work from the unzipped SmartStart folder, not from inside the .zip file.",
    )

    # --- Python ---
    add_heading_styled(doc, "4. Install Python (only if needed)", level=1)
    add_para(doc, "You need Python 3.11 or newer.")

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
        "If you see 3.11+, skip install. Remember whether python or python3 worked.",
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

    # --- Terminal ---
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
        "You must see backend, frontend, icims, ira, and pyproject.toml. "
        "If you only see backend and frontend, you unzipped the old first-version ZIP — switch to SmartStart.zip.",
    )

    # --- Install & run ---
    add_heading_styled(doc, "6. Install once, then start the latest app", level=1)

    add_heading_styled(doc, "Step A — Install (first time only)", level=2)
    add_code_block(doc, 'python -m pip install -e ".[dev]"')
    add_para(doc, "If needed:")
    add_code_block(doc, 'python3 -m pip install -e ".[dev]"')
    add_para(
        doc,
        "Wait until the text stops scrolling. Keep the quotation marks around .[dev].",
    )

    add_heading_styled(doc, "Step B — Start SmartStart", level=2)
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8000")
    add_para(doc, "Or:")
    add_code_block(doc, "python3 -m uvicorn backend.main:app --reload --port 8000")
    add_para(
        doc,
        "Leave this window open. You should see Uvicorn running on http://127.0.0.1:8000.",
    )

    add_heading_styled(doc, "Step C — Open the portal (latest UI)", level=2)
    add_para(doc, "In your browser open:")
    add_code_block(doc, "http://127.0.0.1:8000/")
    add_para(
        doc,
        "You should see a Sign-in / portal page (title like “SmartStart — Sign in”), "
        "not the old single Command Center table.",
    )
    add_bullet(doc, " choose Employer, then open the Command Center", bold_prefix="Employer path —")
    add_bullet(doc, " pick an Intern or FTE to open their experience", bold_prefix="Employee path —")
    add_bullet(doc, " http://127.0.0.1:8000/ai (after employer sign-in)", bold_prefix="AI features —")
    add_bullet(doc, " http://127.0.0.1:8000/docs", bold_prefix="API docs —")
    add_para(
        doc,
        "Stop the app later with Ctrl + C in the terminal (Control + C on Mac, not Command + C).",
    )

    # --- Optional companions ---
    add_heading_styled(doc, "7. Optional — companion apps (still beginner-friendly)", level=1)
    add_para(
        doc,
        "The main SmartStart site on port 8000 is enough for most demos. "
        "If you want the extra practice websites, open a NEW terminal for each one, "
        "cd into the same SmartStart folder, then run:",
    )
    add_code_block(
        doc,
        [
            "python -m uvicorn icims.backend.main:app --reload --port 8100",
            "python -m uvicorn servicenow.backend.main:app --reload --port 8200",
            "python -m uvicorn jira.backend.main:app --reload --port 8300",
            "python -m uvicorn preboarding.backend.main:app --reload --port 8500",
        ],
    )
    add_para(doc, "Then open:")
    add_bullet(doc, " http://127.0.0.1:8100/  (demo login hr.demo / hr-demo-2026)", bold_prefix="Mock iCIMS —")
    add_bullet(doc, " http://127.0.0.1:8200/  (demo login it.demo / it-demo-2026)", bold_prefix="Mock ServiceNow —")
    add_bullet(doc, " http://127.0.0.1:8300/  (demo login mgr.demo / mgr-demo-2026)", bold_prefix="Mock Jira —")
    add_bullet(doc, " http://127.0.0.1:8500/  (Waters Welcome / Day-1 pack)", bold_prefix="Pre-boarding —")
    add_para(
        doc,
        "IRA desktop companion (Windows-oriented): install once with "
        'python -m pip install -e ".[ira]" then run python -m ira. '
        "Skip this unless you specifically need the desktop companion.",
    )

    # --- Troubleshooting ---
    add_heading_styled(doc, "8. Troubleshooting", level=1)

    add_heading_styled(doc, "Still seeing the old first-version dashboard", level=2)
    add_bullet(doc, f"You extracted the wrong ZIP. Use {ZIP_NAME} from the docs folder.")
    add_bullet(doc, "Close the old terminal, delete the old unzipped folder, extract again, reinstall, restart.")
    add_bullet(doc, "Hard-refresh the browser (Ctrl + F5) after the new server is running.")

    add_heading_styled(doc, "“python is not recognized” / “command not found”", level=2)
    add_bullet(doc, "Try python3 instead of python.")
    add_bullet(doc, "Windows: reinstall Python with “Add Python to PATH” checked.")

    add_heading_styled(doc, "Wrong folder / missing icims or pyproject.toml", level=2)
    add_para(
        doc,
        "cd into the unzipped SmartStart folder that contains backend AND icims. "
        "Do not run commands from Desktop alone.",
    )

    add_heading_styled(doc, "pip permission errors", level=2)
    add_code_block(doc, 'python -m pip install --user -e ".[dev]"')

    add_heading_styled(doc, "Port 8000 already in use", level=2)
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8001")
    add_para(doc, "Then open http://127.0.0.1:8001/")

    add_heading_styled(doc, "Browser can’t connect", level=2)
    add_bullet(doc, "Keep the uvicorn terminal open.")
    add_bullet(doc, "Use http://127.0.0.1:8000/ (not https).")

    # --- Cheat sheet ---
    add_heading_styled(doc, "9. Next time (cheat sheet)", level=1)
    add_numbered(doc, "Open Command Prompt / Terminal.")
    add_numbered(doc, "cd into the unzipped SmartStart folder.")
    add_numbered(doc, "Start:")
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8000")
    add_numbered(doc, "Open http://127.0.0.1:8000/ and use the portal.")
    add_numbered(doc, "Stop with Ctrl + C when finished.")

    # --- Glossary ---
    add_heading_styled(doc, "10. Tiny glossary", level=1)
    add_bullet(doc, f" the latest project pack ({ZIP_NAME}). Extract before running.", bold_prefix="ZIP —")
    add_bullet(doc, " first screen of the latest build — Employer or Employee.", bold_prefix="Portal —")
    add_bullet(doc, " free runtime for SmartStart (3.11+).", bold_prefix="Python —")
    add_bullet(doc, " Command Prompt (Windows) or Terminal (Mac).", bold_prefix="Terminal —")
    add_bullet(doc, " move into a folder.", bold_prefix="cd —")
    add_bullet(doc, " your own computer’s address + door 8000.", bold_prefix="http://127.0.0.1:8000/ —")

    add_para(
        doc,
        "Success check: the browser shows the latest Sign-in portal, not the old Layer-1/2-only Command Center.",
        italic=True,
    )

    doc.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
