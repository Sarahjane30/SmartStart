"""Generate the SmartStart beginner Word guide (ZIP already provided — extract & run)."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = Path(__file__).resolve().parent / "SmartStart_Beginner_Run_Guide.docx"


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
    r = subtitle.add_run("Extract the ZIP & Run It on Your Laptop")
    set_run_font(r, size=16, bold=True, color=RGBColor(0x2C, 0x5F, 0x8A))
    subtitle.paragraph_format.space_after = Pt(4)

    tag = doc.add_paragraph()
    tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = tag.add_run(
        "For absolute beginners — you already have the ZIP file\n"
        "(No Visual Studio Code • No Git • No coding experience needed)"
    )
    set_run_font(r, size=11, italic=True, color=RGBColor(0x55, 0x55, 0x55))
    tag.paragraph_format.space_after = Pt(6)

    ver = doc.add_paragraph()
    ver.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = ver.add_run("Guide for the latest SmartStart (Layers 1–2, Command Center)")
    set_run_font(r, size=10, italic=True, color=RGBColor(0x66, 0x66, 0x66))
    ver.paragraph_format.space_after = Pt(18)

    # --- Intro ---
    add_heading_styled(doc, "1. What this is", level=1)
    add_para(
        doc,
        "SmartStart is a practice (sandbox) app for employee onboarding. "
        "All names and data inside are fake / synthetic. When you finish these steps, "
        "a dashboard called the Employer Command Center opens in your web browser.",
    )
    add_para(
        doc,
        "Someone already gave you (or you already have) a ZIP file of the project. "
        "You do not need to download anything from GitHub. You also do not need "
        "Visual Studio Code or Git.",
    )

    # --- What you need ---
    add_heading_styled(doc, "2. What you need", level=1)
    add_bullet(doc, "The SmartStart ZIP file (already on your laptop, USB drive, email, or shared folder)")
    add_bullet(doc, "A Windows PC or a Mac")
    add_bullet(doc, "A web browser (Chrome, Edge, Safari, or Firefox)")
    add_bullet(doc, "Internet once, to install Python if it is not installed yet")
    add_callout(
        doc,
        "Tip",
        "If a step fails, jump to Section 7 (Troubleshooting).",
    )

    # --- Extract ---
    add_heading_styled(doc, "3. Extract (unzip) the ZIP file", level=1)
    add_para(
        doc,
        "A ZIP is a packed folder. You must unpack it before the app can run. "
        "The file name may look like SmartStart.zip, SmartStart-main.zip, or similar.",
    )

    add_heading_styled(doc, "Windows", level=2)
    add_numbered(doc, "Find the ZIP file (Downloads, Desktop, USB stick, or wherever it was saved).")
    add_numbered(doc, "Right-click the ZIP → Extract All… → choose Desktop → Extract.")
    add_numbered(
        doc,
        "You should now see a normal folder (not ending in .zip). Open it. "
        "Inside you should see folders named backend, frontend, docs, and tests, "
        "plus a file named pyproject.toml.",
    )

    add_heading_styled(doc, "Mac", level=2)
    add_numbered(doc, "Find the ZIP file.")
    add_numbered(doc, "Double-click it. macOS creates an unpacked folder next to the ZIP.")
    add_numbered(doc, "Drag that folder to your Desktop so it is easy to find.")
    add_numbered(
        doc,
        "Open the folder and confirm you see backend, frontend, docs, tests, and pyproject.toml.",
    )
    add_callout(
        doc,
        "Important",
        "From here on, “the SmartStart folder” means the unzipped folder — "
        "not the .zip file. Leave the .zip alone after extracting.",
    )

    # --- Python ---
    add_heading_styled(doc, "4. Install Python (only if you do not have it)", level=1)
    add_para(
        doc,
        "SmartStart needs Python 3.11 or newer. Check first before installing.",
    )

    add_heading_styled(doc, "Check if Python is already there", level=2)
    add_para(doc, "On Windows: Start → type cmd → open Command Prompt.")
    add_para(doc, "On Mac: press Command (⌘) + Space → type Terminal → Enter.")
    add_para(doc, "Type one of these and press Enter:")
    add_code_block(
        doc,
        [
            "python --version",
            "python3 --version",
        ],
    )
    add_para(
        doc,
        "If you see Python 3.11, 3.12, 3.13 (or higher), skip to Section 5. "
        "Remember whether python or python3 worked — use that same word later.",
    )

    add_heading_styled(doc, "Install Python on Windows", level=2)
    add_numbered(doc, "Go to https://www.python.org/downloads/ and click the yellow Download button.")
    add_numbered(doc, "Run the installer.")
    add_numbered(
        doc,
        "CRITICAL: check “Add python.exe to PATH” (or “Add Python to PATH”) at the bottom, "
        "then click Install Now.",
    )
    add_numbered(doc, "Close the installer. Close and reopen Command Prompt, then check python --version again.")

    add_heading_styled(doc, "Install Python on Mac", level=2)
    add_numbered(doc, "Go to https://www.python.org/downloads/ and download Python 3.11 or newer.")
    add_numbered(doc, "Open the .pkg and finish the installer (Continue → Agree → Install).")
    add_numbered(
        doc,
        "If a window offers “Install Certificates.command”, double-click it once, then close that window.",
    )
    add_numbered(doc, "Reopen Terminal and check python3 --version.")

    # --- Terminal in folder ---
    add_heading_styled(doc, "5. Open a terminal inside the SmartStart folder", level=1)
    add_para(
        doc,
        "Commands must run from inside the unzipped SmartStart folder.",
    )

    add_heading_styled(doc, "Windows", level=2)
    add_numbered(doc, "Open the unzipped SmartStart folder.")
    add_numbered(
        doc,
        "Click the address bar at the top, type cmd, and press Enter. "
        "Command Prompt opens already in that folder.",
    )
    add_para(doc, "Or in Command Prompt, type cd then a space, drag the SmartStart folder into the window, and press Enter.")

    add_heading_styled(doc, "Mac", level=2)
    add_numbered(doc, "Open Terminal.")
    add_numbered(doc, "Type cd then a space (do not press Enter yet).")
    add_numbered(doc, "Drag the unzipped SmartStart folder into the Terminal window, then press Enter.")

    add_heading_styled(doc, "Confirm you are in the right place", level=2)
    add_para(doc, "Type:")
    add_code_block(
        doc,
        [
            "dir          (Windows)",
            "ls           (Mac)",
        ],
    )
    add_para(
        doc,
        "You must see backend, frontend, and pyproject.toml. If not, you are in the wrong folder — "
        "go back and open the terminal inside the unzipped project folder.",
    )

    # --- Install & run ---
    add_heading_styled(doc, "6. Install once, then start the app", level=1)
    add_para(
        doc,
        "Stay in the same terminal. Use python or python3 — whichever worked in Section 4.",
    )

    add_heading_styled(doc, "Step A — Install (first time only)", level=2)
    add_code_block(doc, 'python -m pip install -e ".[dev]"')
    add_para(doc, "If that fails, try:")
    add_code_block(doc, 'python3 -m pip install -e ".[dev]"')
    add_para(
        doc,
        "Wait until scrolling text stops and you get a blinking cursor again. "
        "Keep the quotation marks around .[dev] — they matter on Windows.",
    )

    add_heading_styled(doc, "Step B — Start SmartStart", level=2)
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8000")
    add_para(doc, "Or:")
    add_code_block(doc, "python3 -m uvicorn backend.main:app --reload --port 8000")
    add_para(
        doc,
        "When it works, the terminal mentions Uvicorn running on http://127.0.0.1:8000. "
        "Leave this window open — closing it stops the app.",
    )

    add_heading_styled(doc, "Step C — Open the Command Center", level=2)
    add_para(doc, "In your browser, go to:")
    add_code_block(doc, "http://127.0.0.1:8000/")
    add_para(
        doc,
        "You should see the Employer Command Center (Dashboard, Alerts, Analytics, role views). "
        "Optional API docs: http://127.0.0.1:8000/docs",
    )
    add_para(
        doc,
        "To stop the app later: click the terminal and press Ctrl + C "
        "(on Mac that is Control + C, not Command + C).",
    )

    # --- Troubleshooting ---
    add_heading_styled(doc, "7. Troubleshooting", level=1)

    add_heading_styled(doc, "“python is not recognized” / “command not found”", level=2)
    add_bullet(doc, "Try python3 instead of python.")
    add_bullet(
        doc,
        "Windows: reinstall from python.org with “Add Python to PATH” checked, then reopen Command Prompt.",
    )

    add_heading_styled(doc, "Can’t find backend / pyproject.toml", level=2)
    add_para(
        doc,
        "You are still inside the ZIP, or in the wrong folder. Extract the ZIP fully, then open "
        "the terminal inside the unzipped folder that contains backend and frontend.",
    )

    add_heading_styled(doc, "Install / pip permission errors", level=2)
    add_code_block(doc, 'python -m pip install --user -e ".[dev]"')

    add_heading_styled(doc, "Port 8000 already in use", level=2)
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8001")
    add_para(doc, "Then open http://127.0.0.1:8001/ instead.")

    add_heading_styled(doc, "Browser can’t connect", level=2)
    add_bullet(doc, "Keep the terminal running — do not close it while using the app.")
    add_bullet(doc, "Use http://127.0.0.1:8000/ exactly (not https).")

    # --- Cheat sheet ---
    add_heading_styled(doc, "8. Next time (cheat sheet)", level=1)
    add_para(doc, "After the first install, you only need:")
    add_numbered(doc, "Open Command Prompt (Windows) or Terminal (Mac).")
    add_numbered(doc, "cd into the unzipped SmartStart folder (drag-and-drop the folder after typing cd ).")
    add_numbered(doc, "Start the app:")
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8000")
    add_numbered(doc, "Open http://127.0.0.1:8000/ in your browser.")
    add_numbered(doc, "When done, press Ctrl + C in the terminal.")

    # --- What you’ll see ---
    add_heading_styled(doc, "9. What you will see", level=1)
    add_bullet(doc, " table of synthetic “joiners” (new hires) and their onboarding state", bold_prefix="Dashboard —")
    add_bullet(doc, " fake SLA / pending-task warnings", bold_prefix="Alerts —")
    add_bullet(doc, " simple charts and KPIs", bold_prefix="Analytics —")
    add_bullet(doc, " filter for HR, IT, or Manager", bold_prefix="Role views —")
    add_para(doc, "All data is made-up practice data for the latest Layers 1–2 build.")

    # --- Glossary ---
    add_heading_styled(doc, "10. Tiny glossary", level=1)
    add_bullet(doc, " packed folder you already have; extract it before running.", bold_prefix="ZIP —")
    add_bullet(doc, " free program that runs SmartStart (need 3.11+).", bold_prefix="Python —")
    add_bullet(
        doc,
        " text window for commands (Command Prompt on Windows, Terminal on Mac).",
        bold_prefix="Terminal —",
    )
    add_bullet(doc, " “change directory” — move into a folder.", bold_prefix="cd —")
    add_bullet(doc, " address that means your own computer.", bold_prefix="127.0.0.1 —")
    add_bullet(doc, " door number the app uses; open http://127.0.0.1:8000/", bold_prefix="Port 8000 —")

    add_para(
        doc,
        "If the dashboard opens in your browser, you are done — SmartStart is running.",
        italic=True,
    )

    doc.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
