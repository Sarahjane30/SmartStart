"""Generate the SmartStart beginner Word guide (no Git / no VS Code required)."""

from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = Path(__file__).resolve().parent / "SmartStart_Beginner_Run_Guide.docx"
GITHUB_URL = "https://github.com/Sarahjane30/SmartStart"
ZIP_HINT = "https://github.com/Sarahjane30/SmartStart/archive/refs/heads/main.zip"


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


def add_mixed_para(doc, parts, *, space_after=8):
    """parts: list of (text, bold, italic) or (text, bold)."""
    p = doc.add_paragraph()
    for part in parts:
        text = part[0]
        bold = part[1] if len(part) > 1 else False
        italic = part[2] if len(part) > 2 else False
        run = p.add_run(text)
        set_run_font(run, bold=bold, italic=italic)
    p.paragraph_format.space_after = Pt(space_after)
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
    """Render a simple monospaced command block."""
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

    # Narrow-ish margins for readable guide
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # --- Title ---
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run("SmartStart")
    set_run_font(r, size=28, bold=True, color=RGBColor(0x1A, 0x3A, 0x5C))
    title.paragraph_format.space_after = Pt(4)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = subtitle.add_run("How to Run This on Your Laptop")
    set_run_font(r, size=16, bold=True, color=RGBColor(0x2C, 0x5F, 0x8A))
    subtitle.paragraph_format.space_after = Pt(4)

    tag = doc.add_paragraph()
    tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = tag.add_run(
        "A step-by-step guide for absolute beginners\n"
        "(No Visual Studio Code • No Git • No coding experience needed)"
    )
    set_run_font(r, size=11, italic=True, color=RGBColor(0x55, 0x55, 0x55))
    tag.paragraph_format.space_after = Pt(18)

    # --- What is this ---
    add_heading_styled(doc, "1. What is SmartStart?", level=1)
    add_para(
        doc,
        "SmartStart is a practice (sandbox) app that shows how employee onboarding "
        "might work for HR, IT, and managers. Everything inside it is fake / synthetic "
        "data — no real employee information is used.",
    )
    add_para(
        doc,
        "When you finish this guide, you will open a web page on your own computer "
        "that looks like a small “Command Center” dashboard. You do not need to "
        "know how to code.",
    )

    # --- What you need ---
    add_heading_styled(doc, "2. What you need before you start", level=1)
    add_para(doc, "You only need:")
    add_bullet(doc, "A Windows PC or a Mac laptop")
    add_bullet(doc, "An internet connection (to download Python and the project once)")
    add_bullet(doc, "A web browser you already have (Chrome, Edge, Safari, or Firefox)")
    add_para(doc, "You do NOT need:")
    add_bullet(doc, "Visual Studio Code (VS Code)")
    add_bullet(doc, "Git")
    add_bullet(doc, "Any paid software")
    add_callout(
        doc,
        "Tip",
        "If a step fails, skip to Section 8 (Troubleshooting) near the end of this document.",
    )

    # --- Overview of steps ---
    add_heading_styled(doc, "3. Big picture — the 5 steps", level=1)
    add_para(doc, "Here is the whole journey in plain English:")
    add_numbered(doc, "Download the SmartStart project as a ZIP file (like downloading a folder).")
    add_numbered(doc, "Unzip / extract that folder onto your Desktop.")
    add_numbered(doc, "Install Python (the free program that runs SmartStart).")
    add_numbered(doc, "Open the built-in Terminal / Command Prompt and type a few commands.")
    add_numbered(doc, "Open your browser to see the app.")
    add_para(
        doc,
        "That is all. The rest of this guide walks you through each step slowly.",
    )

    # --- Download ---
    add_heading_styled(doc, "4. Download SmartStart (no Git needed)", level=1)
    add_para(
        doc,
        "Git is a developer tool. You do not need it. You can download the project "
        "as a single ZIP file from GitHub, the same way you download any other file.",
    )

    add_heading_styled(doc, "Option A — Download from the GitHub website (easiest)", level=2)
    add_numbered(doc, f"Open your browser and go to: {GITHUB_URL}")
    add_numbered(
        doc,
        "On the green button that says “Code”, click it. "
        "(If you do not see green, look for a button labeled Code near the top right of the file list.)",
    )
    add_numbered(doc, "In the menu that opens, click “Download ZIP”.")
    add_numbered(
        doc,
        "Wait for the download to finish. The file is usually named something like "
        "SmartStart-main.zip and lands in your Downloads folder.",
    )

    add_heading_styled(doc, "Option B — Direct ZIP link", level=2)
    add_para(doc, "You can also paste this address into your browser and press Enter:")
    add_code_block(doc, ZIP_HINT)
    add_para(doc, "Your browser should start downloading the ZIP automatically.")

    add_heading_styled(doc, "Unzip the folder", level=2)
    add_para(doc, "On Windows:")
    add_numbered(doc, "Open your Downloads folder.")
    add_numbered(doc, "Right-click SmartStart-main.zip → Extract All… → Extract.")
    add_numbered(
        doc,
        "Move the new folder named SmartStart-main to your Desktop "
        "(drag it onto the Desktop so it is easy to find).",
    )
    add_para(doc, "On a Mac:")
    add_numbered(doc, "Open your Downloads folder.")
    add_numbered(doc, "Double-click SmartStart-main.zip. macOS will create a folder next to it.")
    add_numbered(doc, "Drag that SmartStart-main folder onto your Desktop.")
    add_callout(
        doc,
        "Important",
        "From now on, “the SmartStart folder” means the unzipped folder on your Desktop "
        "(SmartStart-main), NOT the .zip file.",
    )

    # --- Install Python ---
    add_heading_styled(doc, "5. Install Python (required)", level=1)
    add_para(
        doc,
        "SmartStart is written in Python. Your laptop needs Python version 3.11 or newer. "
        "Python is free.",
    )

    add_heading_styled(doc, "5A. Windows — install Python", level=2)
    add_numbered(doc, "Open your browser and go to: https://www.python.org/downloads/")
    add_numbered(
        doc,
        "Click the big yellow button that says “Download Python 3.x.x” "
        "(any 3.11, 3.12, or 3.13 is fine).",
    )
    add_numbered(doc, "Open the downloaded installer (.exe file).")
    add_numbered(
        doc,
        "CRITICAL: On the first screen, check the box that says "
        "“Add python.exe to PATH” (or “Add Python to PATH”) at the bottom. "
        "Then click “Install Now”.",
    )
    add_numbered(doc, "When it says Setup was successful, click Close.")
    add_callout(
        doc,
        "Warning",
        "If you forget “Add Python to PATH”, the next commands will fail with "
        "“python is not recognized”. Uninstall Python from Settings → Apps, then "
        "reinstall and check that box.",
    )

    add_heading_styled(doc, "5B. Mac — install Python", level=2)
    add_para(
        doc,
        "Macs often come with an older Python that is not enough. Install a fresh one:",
    )
    add_numbered(doc, "Open your browser and go to: https://www.python.org/downloads/")
    add_numbered(doc, "Click “Download Python 3.x.x” (3.11 or newer).")
    add_numbered(doc, "Open the downloaded .pkg file and follow the installer clicks (Continue → Agree → Install).")
    add_numbered(
        doc,
        "When finished, you may see a folder with an “Install Certificates.command” file. "
        "Double-click it once if it appears, then close the Terminal window it opens.",
    )

    add_heading_styled(doc, "5C. Check that Python works", level=2)
    add_para(doc, "On Windows:")
    add_numbered(doc, "Click the Start button.")
    add_numbered(doc, "Type: cmd")
    add_numbered(doc, "Open “Command Prompt”.")
    add_para(doc, "On a Mac:")
    add_numbered(doc, "Press Command (⌘) + Space to open Spotlight.")
    add_numbered(doc, "Type: Terminal")
    add_numbered(doc, "Press Enter to open Terminal.")
    add_para(
        doc,
        "In that black (or white) window, type the next line exactly, then press Enter:",
    )
    add_code_block(doc, "python --version")
    add_para(
        doc,
        "If that says something like “Python was not found”, try this instead:",
    )
    add_code_block(doc, "python3 --version")
    add_para(
        doc,
        "You should see a version number such as Python 3.12.3. "
        "If the number starts with 3.11 or higher, you are ready. "
        "Remember whether your computer responded to python or python3 — "
        "you will use the same word in later steps.",
    )

    # --- Open terminal in project ---
    add_heading_styled(doc, "6. Open a terminal inside the SmartStart folder", level=1)
    add_para(
        doc,
        "You must run commands from inside the SmartStart folder. "
        "Think of the terminal as a text remote control for your computer.",
    )

    add_heading_styled(doc, "Windows — easy way with File Explorer", level=2)
    add_numbered(doc, "Open the SmartStart-main folder on your Desktop.")
    add_numbered(
        doc,
        "Click once in the address bar at the top (where it shows the folder path), "
        "type cmd, and press Enter. A Command Prompt window opens already inside that folder.",
    )
    add_para(doc, "Alternative: open Command Prompt, then type:")
    add_code_block(
        doc,
        [
            "cd Desktop\\SmartStart-main",
        ],
    )
    add_para(
        doc,
        "If your Desktop path is different, or the folder has another name, "
        "adjust the path. You can also type cd followed by a space, then drag the "
        "SmartStart-main folder into the Command Prompt window and press Enter.",
    )

    add_heading_styled(doc, "Mac — easy way with Terminal", level=2)
    add_numbered(doc, "Open Terminal (Spotlight → Terminal).")
    add_numbered(doc, "Type cd followed by a space (do not press Enter yet).")
    add_numbered(
        doc,
        "Drag the SmartStart-main folder from your Desktop into the Terminal window. "
        "The full path should appear after cd.",
    )
    add_numbered(doc, "Press Enter.")
    add_para(doc, "Or type this if the folder is on your Desktop:")
    add_code_block(doc, "cd ~/Desktop/SmartStart-main")

    add_heading_styled(doc, "Confirm you are in the right place", level=2)
    add_para(doc, "Type this and press Enter:")
    add_code_block(
        doc,
        [
            "dir          (Windows)",
            "ls           (Mac)",
        ],
    )
    add_para(
        doc,
        "You should see folders named backend, frontend, docs, and tests, "
        "plus a file named pyproject.toml. If you do not see those, you are in "
        "the wrong folder — go back and cd into SmartStart-main again.",
    )

    # --- Install & run ---
    add_heading_styled(doc, "7. Install SmartStart and start it", level=1)
    add_para(
        doc,
        "Stay in the same terminal window from Section 6. "
        "Use python or python3 — whichever worked in Section 5C.",
    )

    add_heading_styled(doc, "Step 1 — Install the project (one time)", level=2)
    add_para(doc, "Copy this command, paste it into the terminal, and press Enter:")
    add_code_block(doc, 'python -m pip install -e ".[dev]"')
    add_para(doc, "If python did not work for you earlier, use:")
    add_code_block(doc, 'python3 -m pip install -e ".[dev]"')
    add_para(
        doc,
        "This downloads a few free helper libraries. It may take one or two minutes. "
        "Wait until you see a new blank line and your cursor is blinking again. "
        "Lots of text scrolling by is normal.",
    )
    add_callout(
        doc,
        "Windows note",
        "Keep the quotation marks around .[dev]. They matter on Windows.",
    )

    add_heading_styled(doc, "Step 2 — Start the app", level=2)
    add_para(doc, "Type this and press Enter:")
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8000")
    add_para(doc, "Or with python3:")
    add_code_block(doc, "python3 -m uvicorn backend.main:app --reload --port 8000")
    add_para(
        doc,
        "When it works, you should see messages that mention Uvicorn running on "
        "http://127.0.0.1:8000. Leave this window open — closing it stops the app.",
    )

    add_heading_styled(doc, "Step 3 — Open it in your browser", level=2)
    add_para(doc, "Open Chrome, Edge, Safari, or Firefox and go to exactly this address:")
    add_code_block(doc, "http://127.0.0.1:8000/")
    add_para(
        doc,
        "You should see the SmartStart Employer Command Center (dashboard, alerts, analytics). "
        "Optional: API documentation is at http://127.0.0.1:8000/docs",
    )

    add_heading_styled(doc, "How to stop the app", level=2)
    add_para(
        doc,
        "Click the terminal window, then press Ctrl + C (on a Mac that is Control + C, "
        "not Command + C). The app stops. To start it again later, open a terminal in "
        "the SmartStart folder and run only the uvicorn command from Step 2 "
        "(you do not need to reinstall every time).",
    )

    # --- Troubleshooting ---
    add_heading_styled(doc, "8. Troubleshooting (common problems)", level=1)

    add_heading_styled(doc, "“python is not recognized” / “command not found”", level=2)
    add_bullet(doc, "Try python3 instead of python.")
    add_bullet(
        doc,
        "On Windows: reinstall Python from python.org and check “Add Python to PATH”, "
        "then close and reopen Command Prompt.",
    )
    add_bullet(doc, "On Mac: make sure the python.org installer finished, then reopen Terminal.")

    add_heading_styled(doc, "“No such file or directory” / can’t find pyproject.toml", level=2)
    add_para(
        doc,
        "You are not inside the SmartStart folder. Go back to Section 6 and cd into "
        "SmartStart-main. Confirm with dir (Windows) or ls (Mac) that you see backend and frontend.",
    )

    add_heading_styled(doc, "pip / install errors about permissions", level=2)
    add_para(doc, "Try adding --user:")
    add_code_block(doc, 'python -m pip install --user -e ".[dev]"')

    add_heading_styled(doc, "Port 8000 already in use", level=2)
    add_para(
        doc,
        "Something else is using that port. Either close the other program, or start SmartStart on another port:",
    )
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8001")
    add_para(doc, "Then open http://127.0.0.1:8001/ in your browser.")

    add_heading_styled(doc, "Browser says “can’t connect” / “refused”", level=2)
    add_bullet(doc, "Make sure the terminal is still running the uvicorn command (do not close it).")
    add_bullet(doc, "Check you typed http://127.0.0.1:8000/ exactly (not https).")
    add_bullet(doc, "Look at the terminal for red error text and re-read the install step.")

    add_heading_styled(doc, "Antivirus or company laptop blocks the download", level=2)
    add_para(
        doc,
        "Ask your IT helper to allow python.org downloads and local apps on port 8000, "
        "or try on a personal laptop if that is allowed.",
    )

    # --- Cheat sheet ---
    add_heading_styled(doc, "9. Cheat sheet (after the first setup)", level=1)
    add_para(
        doc,
        "Every later time you want to use SmartStart:",
    )
    add_numbered(doc, "Open Command Prompt (Windows) or Terminal (Mac).")
    add_numbered(doc, "Go into the folder (example for Desktop):")
    add_code_block(
        doc,
        [
            "cd Desktop\\SmartStart-main          (Windows)",
            "cd ~/Desktop/SmartStart-main        (Mac)",
        ],
    )
    add_numbered(doc, "Start the app:")
    add_code_block(doc, "python -m uvicorn backend.main:app --reload --port 8000")
    add_numbered(doc, "Open http://127.0.0.1:8000/ in your browser.")
    add_numbered(doc, "When finished, press Ctrl + C in the terminal.")

    # --- What you will see ---
    add_heading_styled(doc, "10. What you will see in the app", level=1)
    add_para(doc, "Inside the Command Center you can explore:")
    add_bullet(doc, " a table of synthetic “joiners” (new hires) and their onboarding state", bold_prefix="Dashboard —")
    add_bullet(doc, " fake SLA / pending-task warnings", bold_prefix="Alerts —")
    add_bullet(doc, " simple charts and KPIs", bold_prefix="Analytics —")
    add_bullet(doc, " filter the view for HR, IT, or Manager", bold_prefix="Role views —")
    add_para(
        doc,
        "All names, emails, and tickets are made-up practice data.",
    )

    # --- Glossary ---
    add_heading_styled(doc, "11. Tiny glossary (no jargon left unexplained)", level=1)
    add_bullet(doc, " a website that hosts this project’s files so you can download them.", bold_prefix="GitHub —")
    add_bullet(doc, " a compressed package, like a suitcase for many files. You unzip it to use the files.", bold_prefix="ZIP —")
    add_bullet(
        doc,
        " a free programming language. SmartStart’s “engine” runs in Python.",
        bold_prefix="Python —",
    )
    add_bullet(
        doc,
        " a text window where you type commands. On Windows it is often called Command Prompt; on Mac it is Terminal.",
        bold_prefix="Terminal —",
    )
    add_bullet(
        doc,
        " short for “change directory” — move the terminal into a folder.",
        bold_prefix="cd —",
    )
    add_bullet(
        doc,
        " an address that points at your own computer (not the public internet).",
        bold_prefix="127.0.0.1 —",
    )
    add_bullet(
        doc,
        " the door number the app listens on. You open http://127.0.0.1:8000/ to visit it.",
        bold_prefix="Port 8000 —",
    )

    # --- Footer ---
    add_heading_styled(doc, "12. Need the project link again?", level=1)
    add_para(doc, "Project page:")
    add_code_block(doc, GITHUB_URL)
    add_para(doc, "Direct ZIP download:")
    add_code_block(doc, ZIP_HINT)
    add_para(
        doc,
        "You did it — if the dashboard opens in your browser, SmartStart is running on your laptop.",
        italic=True,
    )

    doc.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
