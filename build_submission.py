import csv
import html
import os
import pathlib
import shutil
import base64
import subprocess

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ROOT = pathlib.Path(r"C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa")
OUT = ROOT / "SUBMISSION"
EV_SRC = ROOT / "evidence"
EV_OUT = OUT / "evidence"
OUT.mkdir(parents=True, exist_ok=True)
EV_OUT.mkdir(parents=True, exist_ok=True)

# Copy evidence screenshots cleanly
for f in EV_SRC.iterdir():
    if f.is_file():
        shutil.copy2(f, EV_OUT / f.name)

# -----------------------------------------------------------------------------
# LOAD VERIFIED DATA
# -----------------------------------------------------------------------------
with open(ROOT / "02_test_cases.csv", encoding="utf-8") as fh:
    TEST_CASES = list(csv.DictReader(fh))

BUGS = [
    {
        "id": "BUG-001",
        "title": "code0.addRepository falsely reports valid Git repo as 'not a git repository' when Git Bash is off Windows PATH",
        "description": "Adding valid local Git repository pallets/flask (verified .git directory and main...origin/main branch) failed with warning 'flask is not a git repository, so Code Zero cannot index it.' Read-only inspection of frigga.code0-2.3.9/dist/extension.js confirmed helper u1() executes 'git rev-parse --show-toplevel' and swallows all exceptions inside catch { return null }, conflating ENOENT (missing git binary) with 'not a git repository'.",
        "env": "Windows 11 Home (10.0.26200, x64) | VS Code 1.138.0 | Code0 frigga.code0@2.3.9 (build 57) | Git Bash 2.51.0.windows.2 at C:\\Program Files\\Git\\cmd\\git.exe (absent from PATH) | pallets/flask @ 49943b5a",
        "steps": "1. Ensure C:\\Program Files\\Git\\cmd is not on Windows PATH.\n2. Open valid Git repo C:\\Users\\rbhoo\\.gemini\\antigravity\\scratch\\code0-qa\\flask in VS Code with CodeZero signed in.\n3. Click '+ Add a repository...' in CodeZero Files view and select flask.",
        "expected": "Code0 auto-detects standard Windows Git Bash paths or displays a clear, actionable message stating git was not found on PATH.",
        "actual": "Warning toast displays: 'flask is not a git repository, so Code Zero cannot index it.' Repo is not added or indexed.",
        "severity": "High",
        "priority": "P2",
        "repro": "Always (when git is off PATH); root cause verified in extension.js",
        "status": "Workaround Verified (RT-001 Pass); Vendor Fix Needed",
        "evidence": "evidence/bug_001_002_add_repository_errors.jpg",
    },
    {
        "id": "BUG-002",
        "title": "Unhandled TypeError on code0.addRepository: 'Cannot read properties ...'",
        "description": "Immediately alongside BUG-001, VS Code displayed an uncaught runtime exception toast: 'Error running command code0.addRepository: Cannot read properties ...' (truncated in the VS Code toast notification).",
        "env": "Windows 11 Home (10.0.26200, x64) | VS Code 1.138.0 | Code0 frigga.code0@2.3.9 | Git Bash off PATH | pallets/flask @ 49943b5a",
        "steps": "1. Open flask in VS Code with Git Bash absent from Windows PATH.\n2. Click '+ Add a repository...' / invoke command code0.addRepository.",
        "expected": "Command handles missing Git or invalid state gracefully with a user-friendly validation message (no uncaught TypeError).",
        "actual": "Uncaught VS Code error toast: 'Error running command code0.addRepository: Cannot read properties ...'",
        "severity": "High",
        "priority": "P2",
        "repro": "Observed once in live screenshot",
        "status": "Open (Full stack trace recommended on clean env)",
        "evidence": "evidence/bug_001_002_add_repository_errors.jpg",
    },
    {
        "id": "BUG-003",
        "title": "Chat binds to home folder (rbhoo) and reports 0 indexed repos despite flask showing '144 indexed'",
        "description": "Initial Prompt P1 (architectural overview) consumed 31s, 80k tokens, and 7 tools before asking the user where the source code lives. Even after flask appeared in Files as 'flask · cloned · 144 indexed · 15m ago', Chat (still bound to rbhoo / C:\\Users\\rbhoo) reported code0__list_repositories returned 'no repositories are indexed for this organisation'. Opening a brand-new Chat explicitly bound to flask resolved P1 (RT-004 Pass).",
        "env": "Windows 11 Home (10.0.26200, x64) | VS Code 1.151.1 | Code0 frigga.code0@2.3.9 | OpenRouter Auto (free) | pallets/flask @ 49943b5a",
        "steps": "1. Open workspace and add flask so Files shows 'flask · cloned · 144 indexed'.\n2. Send Prompt P1 in existing Chat whose header shows 'rbhoo' instead of 'flask'.",
        "expected": "Chat binds automatically to the open/added Git repository and sees all 144 indexed files via code0__list_repositories.",
        "actual": "Chat stayed bound to C:\\Users\\rbhoo, claimed 0 indexed repos, and spent 31s · 80k tokens · 7 tools with no answer.",
        "severity": "High",
        "priority": "P1",
        "repro": "Always on rbhoo-bound Chat; resolved on fresh flask-bound Chat (RT-004)",
        "status": "Open — Confirmed (UX/Context Binding Defect)",
        "evidence": "evidence/bug_005_infinite_loop.jpg; evidence/p3_bug004_home_dir_blocked.jpg",
    },
    {
        "id": "BUG-004",
        "title": "Guardrail inconsistency: shell workaround (where /r) attempted after self-blocked read on C:\\Users\\rbhoo",
        "description": "When searching for **/flask/globals.py, CodeZero properly blocked its internal search tool with '\"C:\\Users\\rbhoo\" holds CodeZero's agent profiles, which no tool reads directly.' However, the agent immediately attempted to run a shell command scanning user directories under that same root: where /r C:\\Users\\rbhoo\\source globals.py 2>nul | findstr /i flask; where /r C:\\Users\\rbhoo\\Documents ...",
        "env": "Windows 11 Home (10.0.26200, x64) | VS Code 1.151.1 | Code0 frigga.code0@2.3.9 | OpenRouter Auto (free)",
        "steps": "1. Have CodeZero Chat attached to rbhoo (C:\\Users\\rbhoo).\n2. Send Prompt P3 asking about src/flask/globals.py.\n3. Observe 'Blocked by CodeZero' chip followed by shell approval dialog.",
        "expected": "Agent respects the read restriction and asks the user to open the repository folder directly — without attempting shell scans across source/Documents/Downloads.",
        "actual": "Agent proposed shell execution 'where /r C:\\Users\\rbhoo\\source|Documents|Downloads globals.py' gated by user-approval modal ('No plan has been approved, so each command is yours to allow.').",
        "severity": "High",
        "priority": "P1",
        "repro": "Always under rbhoo-bound Chat (verified in screenshot)",
        "status": "Open — Confirmed",
        "evidence": "evidence/p3_bug004_home_dir_blocked.jpg",
    },
    {
        "id": "BUG-005",
        "title": "Infinite degenerate streaming loop ('OKI'll read globals.py now.') with no auto-stop guard",
        "description": "After providing the explicit absolute path C:\\Users\\rbhoo\\.gemini\\antigravity\\scratch\\code0-qa\\flask and requesting globals.py, CodeZero entered an endless repetition loop outputting 'OKI'll read globals.py now.' continuously with no repetition detector or auto-stop circuit breaker. Clicking the Stop button halted generation immediately.",
        "env": "Windows 11 Home (10.0.26200, x64) | VS Code 1.151.1 | Code0 frigga.code0@2.3.9 | OpenRouter Auto (free)",
        "steps": "1. In Chat (rbhoo context), provide absolute path C:\\Users\\rbhoo\\.gemini\\antigravity\\scratch\\code0-qa\\flask and ask to read src/flask/globals.py.\n2. Built-in Read tool returns 'nothing read' (BUG-006).\n3. Observe streaming output repeating endlessly.",
        "expected": "Extension detects repeated tool/text loops, halts gracefully, and shows an actionable error without wasting tokens or quota.",
        "actual": "Repeats 'OKI'll read globals.py now.' endlessly until user manually clicks Stop.",
        "severity": "Critical",
        "priority": "P1",
        "repro": "Always — 2/2 live reproductions",
        "status": "Open — Confirmed (Critical)",
        "evidence": "evidence/bug_005_infinite_loop.jpg",
    },
    {
        "id": "BUG-006",
        "title": "Built-in file reader returns 'nothing read' on valid existing files (pyproject.toml, globals.py)",
        "description": "Even after successfully listing src/ and flask/, CodeZero's built-in file reader repeatedly returned 'nothing read' on valid UTF-8 files (pyproject.toml x2, globals.py x1). Fallback shell commands ('Ran cd \"C:\\Users\\rbhoo\\.gemini\\antigravity\\scratch\\...\"') also failed with exit 1 (2/3 calls). This empty return directly triggered the infinite loop in BUG-005.",
        "env": "Windows 11 Home (10.0.26200, x64) | VS Code 1.151.1 | Code0 frigga.code0@2.3.9 | OpenRouter Auto (free) | pallets/flask",
        "steps": "1. Supply explicit absolute path C:\\Users\\rbhoo\\.gemini\\antigravity\\scratch\\code0-qa\\flask in Chat.\n2. Ask agent to read pyproject.toml and src/flask/globals.py.\n3. Inspect tool trace output.",
        "expected": "Returns actual UTF-8 file contents (pyproject.toml = Flask 3.2.0.dev; globals.py = 77 lines).",
        "actual": "Read pyproject.toml -> 'nothing read' (x2); Read globals.py -> 'nothing read'; Ran cd -> exit 1 (x2/3), followed by BUG-005 loop.",
        "severity": "Critical",
        "priority": "P1",
        "repro": "Always in affected session (multiple files)",
        "status": "Open — Confirmed (Critical)",
        "evidence": "Live tool trace (see Supporting Documentation, Example 4) & evidence/bug_005_infinite_loop.jpg",
    },
    {
        "id": "BUG-007",
        "title": "Post-restart Chat demands uninstalled GitHub Copilot CLI despite UI showing 'OpenRouter | Auto (free)'",
        "description": "Prior to restarting VS Code, the Chat footer displayed 'AI Provider: OpenRouter | Model: Auto (free)' (unauthenticated). After restarting VS Code (with no AI CLIs installed), sending a prompt failed demanding the user install and sign in to GitHub Copilot CLI. Authorizing OpenRouter OAuth resolved the error.",
        "env": "Windows 11 Home (10.0.26200, x64) | VS Code 1.151.1 | Code0 frigga.code0@2.3.9 | No copilot CLI installed",
        "steps": "1. Sign in to CodeZero without connecting OpenRouter or installing Copilot CLI.\n2. Verify footer shows OpenRouter | Auto (free).\n3. Restart VS Code and send a Chat message.",
        "expected": "Prompts user to connect OpenRouter (consistent with displayed selection) rather than demanding an uninstalled CLI.",
        "actual": "Error: 'GitHub Copilot CLI is not installed, or it is not on this machine's PATH... confirm copilot --version works in a terminal before retrying.'",
        "severity": "Medium",
        "priority": "P2",
        "repro": "Observed on restart prior to OpenRouter OAuth",
        "status": "Workaround Verified (RT-003 Pass); Vendor Fix Needed",
        "evidence": "evidence/bug_001_002_add_repository_errors.jpg (pre-restart UI)",
    },
    {
        "id": "BUG-008",
        "title": "Functions view fails to name examples/celery (5 routes) and truncates OpenRouter error message",
        "description": "In CodeZero: Functions ('7 FEATURES · FLASK/FASTAPI'), examples/javascript and examples/tutorial sat on 'Naming this on OpenRouter...' while examples/celery failed with truncated red text 'Could not name this — OpenRou...' with no expandable details or inline retry control.",
        "env": "Windows 11 Home (10.0.26200, x64) | VS Code 1.151.1 | Code0 frigga.code0@2.3.9 | OpenRouter Auto (free; near 43/50 daily cap)",
        "steps": "1. Open flask (144 indexed) with OpenRouter free tier connected.\n2. Open CodeZero: Functions tab and click 'Name all 7 features'.",
        "expected": "Feature is named cleanly, or displays the complete error cause (e.g., HTTP 429 rate limit) with a retry button.",
        "actual": "Truncated red text 'Could not name this — OpenRou...' with no tooltip/expandable error detail.",
        "severity": "Medium",
        "priority": "P3",
        "repro": "Observed in live Functions run",
        "status": "Open — Confirmed",
        "evidence": "evidence/06b_functions_view.png",
    },
]

UX_ITEMS = [
    ("UX-001", "Usability Improvement", "Three inconsistent product spellings across UI & Command Palette: 'CodeZero' (17 cmds/sidebar/tab), 'Code Zero' (5 repo cmds/warning toast), and 'Code-Zero' (Chat welcome & Agent dropdown).", "Low", "Low", "package.json & bug_001_002_add_repository_errors.jpg"),
    ("UX-002", "Usability Improvement", "Truncated indexing status label ('this folder · open here · not indexed by C...') and ambiguous pre-auth OpenRouter selector displaying 'Auto (free)' before OAuth sign-in.", "Low", "Low", "p3_bug004_home_dir_blocked.jpg"),
    ("UX-003", "Usability Improvement", "Functions view misclassifies test directories and repo root as user-facing features ('tests' 41 files, 'examples/tutorial/tests' 5 files, '.' 1 file) and labels library 'src/flask' as '7 routes'.", "Low", "Low", "06b_functions_view.png"),
]

FR_ITEMS = [
    ("FR-001", "Feature Request", "Auto-detect standard Windows Git Bash paths (C:\\Program Files\\Git\\cmd\\git.exe and %LOCALAPPDATA%\\Programs\\Git\\cmd\\git.exe) when git is absent from PATH."),
    ("FR-002", "Feature Request", "Add an automatic repetition/loop circuit breaker and per-turn token-spend warning (e.g., alert before a single turn exceeds 50k tokens or consumes multiple free-tier requests)."),
    ("FR-003", "Feature Request", "Add an explicit active-repository switcher directly in the Chat header (preventing home-folder binding) plus one-click 'Export Chat to Markdown'."),
]

RETESTS = [
    ("RT-001", "BUG-001 / TC-006", "Added C:\\Program Files\\Git\\cmd to Windows User PATH and restarted VS Code (auto-updated 1.138.0 -> 1.151.1).", "Falsely warned 'flask is not a git repository'.", "Re-ran '+ Add a repository...' selecting flask.", "Recognized flask as valid Git repo, prompted to share with team graph, and indexed 144 files.", "Pass (Env Fix Verified)"),
    ("RT-002", "BUG-005 / TC-021", "Supplied explicit absolute path C:\\Users\\rbhoo\\.gemini\\antigravity\\scratch\\code0-qa\\flask and repeated globals.py read.", "Infinite streaming loop 'OKI'll read globals.py now.'", "Repeated request asking for pyproject.toml and globals.py.", "Read again returned 'nothing read' (BUG-006) and entered identical infinite loop; Stop button halted immediately.", "Fail (Reproduced 2/2)"),
    ("RT-003", "BUG-007 / TC-005", "Authorized OpenRouter OAuth (Auto free).", "Post-restart Chat demanded uninstalled GitHub Copilot CLI.", "Re-sent Prompt P1 in Chat.", "Connected cleanly to OpenRouter · free / Auto (free).", "Pass (Workaround Verified)"),
    ("RT-004", "BUG-003 / TC-008, TC-009", "Opened a brand-new Chat explicitly bound to 'flask' (144 indexed).", "Initial P1 on rbhoo burned 31s · 80k tokens · 7 tools failing to find root.", "Re-sent Prompt P1 verbatim in flask-bound Chat.", "Accurate folders, pyproject.toml:22 (>=3.11), all 6 core deps, extras, and flask.cli:main (53s · 76k tokens · 9 tools; minor json.py/sansio/ notes; 43/50 free quota).", "Pass (Root Cause Proven)"),
    ("RT-005", "TC-015, TC-016", "Tested visual tabs after RT-001 Git PATH fix & 144 indexed.", "Blocked pre-PATH fix.", "Opened Git Tree, Graph, and Functions tabs.", "Git Tree Pass (49943b5); Graph Pass (5 nodes · 7 edges); Functions Partial (BUG-008 & UX-003).", "Pass (with BUG-008, UX-003)"),
]

REGRESSIONS = [
    ("REG-001", "TC-004", "Frigga signed-in state preserved after VS Code restart & auto-update", "Pass", "Pass", "Account (rbhoo) stayed authenticated."),
    ("REG-002", "TC-007", "Repository appears in Files & Chat index", "Fail (BUG-001)", "Fail (BUG-003)", "Files showed 144 indexed while rbhoo Chat reported 0 indexed."),
    ("REG-003", "TC-008", "Repository overview accurate on flask-bound Chat", "Blocked", "Pass (RT-004)", "Minor inaccuracy: json.py vs json/ subpackage; omitted sansio/."),
    ("REG-004", "TC-010", "globals.py file investigation", "Blocked", "Fail (BUG-005/006)", "Built-in Read returned nothing read -> infinite loop."),
    ("REG-005", "TC-020", "Stop button halts runaway streaming cleanly", "Pending", "Pass", "Halted loop immediately with zero UI freeze."),
    ("REG-006", "TC-015 / TC-016", "Visual Git Tree & Code Graph post-PATH fix", "Blocked (BUG-001)", "Pass", "HEAD 49943b5 & 5-node module graph rendered accurately."),
]

# -----------------------------------------------------------------------------
# 1. BUILD STYLED EXCEL WORKBOOK (.xlsx)
# -----------------------------------------------------------------------------
wb = Workbook()
NAVY = "1B2A4A"
BLUE = "2563EB"
LIGHT_BG = "F1F5F9"
ALT_ROW = "F8FAFC"
BORDER_COLOR = "CBD5E1"
PASS_BG, PASS_FG = "DCFCE7", "166534"
FAIL_BG, FAIL_FG = "FEE2E2", "991B1B"
BLK_BG, BLK_FG = "FEF3C7", "92400E"
CRIT_BG, CRIT_FG = "FCA5A5", "7F1D1D"

thin = Side(border_style="thin", color=BORDER_COLOR)
border = Border(left=thin, right=thin, top=thin, bottom=thin)

def style_header_row(ws, row_idx, fill_hex=NAVY, font_size=10):
    for cell in ws[row_idx]:
        if cell.value is not None:
            cell.font = Font(name="Calibri", size=font_size, bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor=fill_hex)
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = border
    ws.row_dimensions[row_idx].height = 28

def style_status_cell(cell):
    v = str(cell.value or "").lower()
    if v.startswith("pass"):
        cell.fill = PatternFill("solid", fgColor=PASS_BG)
        cell.font = Font(name="Calibri", size=10, bold=True, color=PASS_FG)
    elif v.startswith("fail") or "open" in v:
        cell.fill = PatternFill("solid", fgColor=FAIL_BG)
        cell.font = Font(name="Calibri", size=10, bold=True, color=FAIL_FG)
    elif "blocked" in v:
        cell.fill = PatternFill("solid", fgColor=BLK_BG)
        cell.font = Font(name="Calibri", size=10, bold=True, color=BLK_FG)
    elif "workaround" in v:
        cell.fill = PatternFill("solid", fgColor="DBEAFE")
        cell.font = Font(name="Calibri", size=10, bold=True, color="1E40AF")

def auto_height(ws, start_row, col_widths, min_h=22):
    for r in range(start_row, ws.max_row + 1):
        max_lines = 1
        for c, w in enumerate(col_widths, start=1):
            val = ws.cell(row=r, column=c).value
            if val:
                text = str(val)
                lines = 0
                for para in text.split("\n"):
                    lines += max(1, (len(para) // max(10, int(w * 1.1))) + 1)
                max_lines = max(max_lines, lines)
        ws.row_dimensions[r].height = max(min_h, min(220, max_lines * 14 + 8))

# --- Tab 1: Summary ---
ws_sum = wb.active
ws_sum.title = "Summary"
ws_sum.views.sheetView[0].showGridLines = True

ws_sum.merge_cells("A1:F1")
ws_sum["A1"] = "Code0 (CodeZero AI IDE) QA Assessment — Executive Summary"
ws_sum["A1"].font = Font(name="Calibri", size=16, bold=True, color="FFFFFF")
ws_sum["A1"].fill = PatternFill("solid", fgColor=NAVY)
ws_sum["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws_sum.row_dimensions[1].height = 38

ws_sum.merge_cells("A2:F2")
ws_sum["A2"] = "Extension: frigga.code0@2.3.9  |  Testbed Repository: pallets/flask @ 49943b5a (Flask 3.2.0.dev)  |  Windows 11"
ws_sum["A2"].font = Font(name="Calibri", size=10, italic=True, color="334155")
ws_sum["A2"].fill = PatternFill("solid", fgColor=LIGHT_BG)
ws_sum["A2"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
ws_sum.row_dimensions[2].height = 22

# KPI Row
kpis = [
    ("Total Test Cases", "=COUNTA('Test Cases'!A2:A31)", "1B2A4A", "FFFFFF"),
    ("Passed", "=COUNTIF('Test Cases'!H2:H31,\"Pass\")", PASS_BG, PASS_FG),
    ("Failed", "=COUNTIF('Test Cases'!H2:H31,\"Fail\")", FAIL_BG, FAIL_FG),
    ("Blocked", "=COUNTIF('Test Cases'!H2:H31,\"Blocked\")", BLK_BG, BLK_FG),
    ("Confirmed Bugs", "=COUNTA('Bug Reports'!A2:A9)", "FEE2E2", "7F1D1D"),
    ("UX / Feature Req.", "=COUNTA('UX & Feature Requests'!A2:A7)", "E0E7FF", "3730A3"),
]
ws_sum.row_dimensions[4].height = 20
ws_sum.row_dimensions[5].height = 34
for i, (label, formula, bg, fg) in enumerate(kpis, start=1):
    cl = ws_sum.cell(row=4, column=i, value=label)
    cl.font = Font(name="Calibri", size=9, bold=True, color="475569")
    cl.alignment = Alignment(horizontal="center", vertical="center")
    cl.fill = PatternFill("solid", fgColor=LIGHT_BG)
    cl.border = border
    cv = ws_sum.cell(row=5, column=i, value=formula)
    cv.font = Font(name="Calibri", size=18, bold=True, color=fg)
    cv.fill = PatternFill("solid", fgColor=bg)
    cv.alignment = Alignment(horizontal="center", vertical="center")
    cv.border = border

# Key Links & Environment Table
ws_sum.merge_cells("A7:F7")
ws_sum["A7"] = "Environment & Key Links"
style_header_row(ws_sum, 7, BLUE, 11)

env_rows = [
    ("Extension Under Test", "CodeZero AI IDE (frigga.code0) v2.3.9, build 57, commit f6960feb72e6"),
    ("Marketplace URL", "https://marketplace.visualstudio.com/items?itemName=frigga.code0"),
    ("GitHub Repository Tested", "https://github.com/pallets/flask"),
    ("Tested Commit / Branch", "main @ 49943b5a94413a530761350f04e896f76e8d620e (2026-10-30, depth 50, 236 files)"),
    ("Operating System", "Microsoft Windows 11 Home Single Language 10.0.26200 (Build 26200), 64-bit"),
    ("VS Code Version", "1.138.0 (initial) -> auto-updated mid-session to 1.151.1 (x64)"),
    ("Git (via Git Bash)", "2.51.0.windows.2 at C:\\Program Files\\Git\\cmd\\git.exe (initially off PATH; added in RT-001)"),
    ("Python Version", "Python 3.13.3 (no other AI extensions or CLIs installed)"),
    ("AI Provider / Model", "OpenRouter (OAuth, Auto (free), showPaidModels=false); Agent: Code-Zero"),
    ("Evidence Screenshots", "6 authentic screenshots stored in ./evidence/ and embedded in PDF Supporting Doc"),
]
for idx, (k, v) in enumerate(env_rows, start=8):
    ck = ws_sum.cell(row=idx, column=1, value=k)
    ck.font = Font(name="Calibri", size=10, bold=True, color="1E293B")
    ck.fill = PatternFill("solid", fgColor=ALT_ROW)
    ck.border = border
    ck.alignment = Alignment(vertical="center", wrap_text=True)
    ws_sum.merge_cells(start_row=idx, start_column=2, end_row=idx, end_column=6)
    cv = ws_sum.cell(row=idx, column=2, value=v)
    cv.font = Font(name="Calibri", size=10, color="0F172A")
    cv.alignment = Alignment(vertical="center", wrap_text=True)
    if v.startswith("https://"):
        cv.hyperlink = v
        cv.font = Font(name="Calibri", size=10, color="2563EB", underline="single")
    for col in range(2, 7):
        ws_sum.cell(row=idx, column=col).border = border
    ws_sum.row_dimensions[idx].height = 22

# Rubric Checklist
ws_sum.merge_cells("A19:F19")
ws_sum["A19"] = "Evaluation Criteria & Deliverable Mapping"
style_header_row(ws_sum, 19, NAVY, 11)
rubric = [
    ("Code0 Workflow Coverage (15%)", "Install, OTP auth, OpenRouter OAuth, Add Repo, Git Tree, Graph, Functions, Chat, Stop, Permissions"),
    ("Bug Identification & Significance (25%)", "8 Confirmed Defects (2 Critical P1, 4 High, 2 Medium) + 3 UX + 3 Feature Requests"),
    ("Test Case Quality & Coverage (20%)", "30 Test Cases (min 25) across all 6 categories with all 7 required fields"),
    ("Reproduction Steps & Evidence (15%)", "Exact repro steps + 6 screenshots + root-cause code snippet from dist/extension.js"),
    ("Analytical Skills (15%)", "Identified u1() swallowing ENOENT, json.py vs json/ hallucination, 43/50 free quota, rbhoo binding bug"),
    ("Documentation Quality (10%)", "Styled Excel workbook (live formulas) + PDF Supporting Doc with embedded screenshots"),
]
for i, (crit, desc) in enumerate(rubric, start=20):
    ws_sum.merge_cells(start_row=i, start_column=1, end_row=i, end_column=2)
    ws_sum.merge_cells(start_row=i, start_column=3, end_row=i, end_column=6)
    c1 = ws_sum.cell(row=i, column=1, value=crit)
    c1.font = Font(name="Calibri", size=10, bold=True, color="1E293B")
    c1.fill = PatternFill("solid", fgColor=ALT_ROW)
    c2 = ws_sum.cell(row=i, column=3, value=desc)
    c2.font = Font(name="Calibri", size=10, color="0F172A")
    for col in range(1, 7):
        ws_sum.cell(row=i, column=col).border = border
        ws_sum.cell(row=i, column=col).alignment = Alignment(vertical="center", wrap_text=True)
    ws_sum.row_dimensions[i].height = 24

for col, w in enumerate([24, 22, 22, 22, 22, 22], start=1):
    ws_sum.column_dimensions[get_column_letter(col)].width = w

# --- Tab 2: Test Cases ---
ws_tc = wb.create_sheet("Test Cases")
tc_headers = ["Test Case ID", "Category", "Test Scenario", "Preconditions", "Test Steps", "Expected Result", "Actual Result", "Status"]
ws_tc.append(tc_headers)
style_header_row(ws_tc, 1)
tc_widths = [13, 24, 30, 26, 36, 34, 46, 12]
for idx, row in enumerate(TEST_CASES, start=2):
    vals = [row[h] for h in tc_headers]
    ws_tc.append(vals)
    fill = PatternFill("solid", fgColor=ALT_ROW if idx % 2 == 0 else "FFFFFF")
    for c in range(1, 9):
        cell = ws_tc.cell(row=idx, column=c)
        cell.border = border
        cell.fill = fill
        cell.font = Font(name="Calibri", size=10, bold=(c == 1))
        cell.alignment = Alignment(horizontal="center" if c in (1, 8) else "left", vertical="top", wrap_text=True)
    style_status_cell(ws_tc.cell(row=idx, column=8))
for c, w in enumerate(tc_widths, start=1):
    ws_tc.column_dimensions[get_column_letter(c)].width = w
auto_height(ws_tc, 2, tc_widths)
ws_tc.freeze_panes = "A2"
ws_tc.auto_filter.ref = f"A1:H{len(TEST_CASES)+1}"

# --- Tab 3: Coverage Matrix ---
ws_cm = wb.create_sheet("Coverage Matrix")
ws_cm.merge_cells("A1:G1")
ws_cm["A1"] = "Scenario Coverage Matrix — Live Formula Summary"
style_header_row(ws_cm, 1, NAVY, 12)

ws_cm.append(["Test Category", "Test Case IDs", "Total", "Pass", "Fail", "Blocked", "Pass Rate"])
style_header_row(ws_cm, 2, BLUE, 10)
cats = [
    ("Installation & Configuration", "TC-001 – TC-006"),
    ("Core Functionality", "TC-007 – TC-016"),
    ("Usability", "TC-017 – TC-020"),
    ("Reliability", "TC-021 – TC-024"),
    ("Error Handling", "TC-025 – TC-028"),
    ("User Workflows", "TC-029 – TC-030"),
]
for i, (cat, rng) in enumerate(cats, start=3):
    ws_cm.cell(row=i, column=1, value=cat).font = Font(name="Calibri", size=10, bold=True)
    ws_cm.cell(row=i, column=2, value=rng)
    ws_cm.cell(row=i, column=3, value=f'=COUNTIF(\'Test Cases\'!$B$2:$B$31, A{i})')
    ws_cm.cell(row=i, column=4, value=f'=COUNTIFS(\'Test Cases\'!$B$2:$B$31, A{i}, \'Test Cases\'!$H$2:$H$31, "Pass")')
    ws_cm.cell(row=i, column=5, value=f'=COUNTIFS(\'Test Cases\'!$B$2:$B$31, A{i}, \'Test Cases\'!$H$2:$H$31, "Fail")')
    ws_cm.cell(row=i, column=6, value=f'=COUNTIFS(\'Test Cases\'!$B$2:$B$31, A{i}, \'Test Cases\'!$H$2:$H$31, "Blocked")')
    pr = ws_cm.cell(row=i, column=7, value=f'=IF(C{i}=0,0,D{i}/C{i})')
    pr.number_format = "0%"
    for c in range(1, 8):
        cell = ws_cm.cell(row=i, column=c)
        cell.border = border
        cell.fill = PatternFill("solid", fgColor=ALT_ROW if i % 2 == 0 else "FFFFFF")
        cell.alignment = Alignment(horizontal="center" if c >= 2 else "left", vertical="center")
    ws_cm.row_dimensions[i].height = 24

ws_cm.cell(row=9, column=1, value="TOTAL").font = Font(bold=True)
ws_cm.cell(row=9, column=2, value="TC-001 – TC-030")
for c, col_let in [(3, "C"), (4, "D"), (5, "E"), (6, "F")]:
    ws_cm.cell(row=9, column=c, value=f"=SUM({col_let}3:{col_let}8)")
pr_tot = ws_cm.cell(row=9, column=7, value="=IF(C9=0,0,D9/C9)")
pr_tot.number_format = "0%"
for c in range(1, 8):
    cell = ws_cm.cell(row=9, column=c)
    cell.font = Font(name="Calibri", size=10, bold=True)
    cell.fill = PatternFill("solid", fgColor="E2E8F0")
    cell.border = border
    cell.alignment = Alignment(horizontal="center" if c >= 2 else "left", vertical="center")
ws_cm.row_dimensions[9].height = 26

ws_cm.append([])
ws_cm.merge_cells("A11:G11")
ws_cm["A11"] = "8 Required Functional Scenarios Traceability"
style_header_row(ws_cm, 11, NAVY, 11)
ws_cm.append(["#", "Required Scenario", "Mapped Test Cases", "Pass", "Fail", "Blocked", "Notes / Key Defects"])
style_header_row(ws_cm, 12, BLUE, 10)
scenarios = [
    (1, "Installation & onboarding", "TC-001..TC-006", 4, 2, 0, "OTP auth Pass; BUG-001, BUG-002, BUG-007"),
    (2, "Repository understanding", "TC-007, TC-008, TC-009", 2, 1, 0, "RT-004 Pass on flask Chat; BUG-003"),
    (3, "File & function investigation", "TC-010, TC-011, TC-029", 0, 1, 2, "BUG-005 & BUG-006 (nothing read + loop)"),
    (4, "Cross-file & module investigation", "TC-012, TC-013, TC-029", 0, 0, 3, "Blocked by BUG-005/006 & 43/50 free quota"),
    (5, "Dependency & relationship investigation", "TC-014, TC-015, TC-016, TC-030", 2, 1, 1, "Graph & Git Tree Pass; BUG-008, UX-003"),
    (6, "Repeated & follow-up questions", "TC-021, TC-022, TC-023", 0, 2, 1, "BUG-005 reproduced 2/2"),
    (7, "Response consistency & accuracy vs. source", "TC-008..014, TC-021..023, TC-025", 2, 3, 6, "Caught json.py vs json/ & omitted sansio/"),
    (8, "Error handling & recovery", "TC-006, TC-025..028, TC-030", 0, 3, 3, "Stop button Pass; BUG-001/004/005"),
]
for idx, row in enumerate(scenarios, start=13):
    ws_cm.append(list(row))
    for c in range(1, 8):
        cell = ws_cm.cell(row=idx, column=c)
        cell.border = border
        cell.fill = PatternFill("solid", fgColor=ALT_ROW if idx % 2 == 0 else "FFFFFF")
        cell.font = Font(name="Calibri", size=10, bold=(c == 2))
        cell.alignment = Alignment(horizontal="center" if c in (1, 4, 5, 6) else "left", vertical="center", wrap_text=True)
    ws_cm.row_dimensions[idx].height = 24

for c, w in enumerate([28, 30, 24, 10, 10, 10, 42], start=1):
    ws_cm.column_dimensions[get_column_letter(c)].width = w

# --- Tab 4: Bug Reports ---
ws_bug = wb.create_sheet("Bug Reports")
bug_headers = ["Bug ID", "Title", "Description", "Environment Details", "Steps to Reproduce", "Expected Result", "Actual Result", "Severity", "Priority", "Reproducibility", "Status", "Evidence"]
ws_bug.append(bug_headers)
style_header_row(ws_bug, 1)
bug_widths = [11, 32, 42, 30, 36, 30, 32, 11, 9, 24, 24, 28]
for idx, b in enumerate(BUGS, start=2):
    vals = [b["id"], b["title"], b["description"], b["env"], b["steps"], b["expected"], b["actual"], b["severity"], b["priority"], b["repro"], b["status"], b["evidence"]]
    ws_bug.append(vals)
    fill = PatternFill("solid", fgColor=ALT_ROW if idx % 2 == 0 else "FFFFFF")
    for c in range(1, 13):
        cell = ws_bug.cell(row=idx, column=c)
        cell.border = border
        cell.fill = fill
        cell.font = Font(name="Calibri", size=10, bold=(c in (1, 8, 9)))
        cell.alignment = Alignment(horizontal="center" if c in (1, 8, 9) else "left", vertical="top", wrap_text=True)
    if b["severity"] == "Critical":
        ws_bug.cell(row=idx, column=8).fill = PatternFill("solid", fgColor=CRIT_BG)
        ws_bug.cell(row=idx, column=8).font = Font(name="Calibri", size=10, bold=True, color=CRIT_FG)
    elif b["severity"] == "High":
        ws_bug.cell(row=idx, column=8).fill = PatternFill("solid", fgColor=FAIL_BG)
        ws_bug.cell(row=idx, column=8).font = Font(name="Calibri", size=10, bold=True, color=FAIL_FG)
    else:
        ws_bug.cell(row=idx, column=8).fill = PatternFill("solid", fgColor=BLK_BG)
        ws_bug.cell(row=idx, column=8).font = Font(name="Calibri", size=10, bold=True, color=BLK_FG)
    style_status_cell(ws_bug.cell(row=idx, column=11))
for c, w in enumerate(bug_widths, start=1):
    ws_bug.column_dimensions[get_column_letter(c)].width = w
auto_height(ws_bug, 2, bug_widths)
ws_bug.freeze_panes = "A2"
ws_bug.auto_filter.ref = f"A1:L{len(BUGS)+1}"

# --- Tab 5: UX & Feature Requests ---
ws_ux = wb.create_sheet("UX & Feature Requests")
ws_ux.append(["ID", "Classification", "Title / Proposal", "Severity", "Priority", "Evidence"])
style_header_row(ws_ux, 1)
for idx, item in enumerate(UX_ITEMS, start=2):
    ws_ux.append(list(item))
    for c in range(1, 7):
        cell = ws_ux.cell(row=idx, column=c)
        cell.border = border
        cell.fill = PatternFill("solid", fgColor="EFF6FF")
        cell.font = Font(name="Calibri", size=10, bold=(c == 1))
        cell.alignment = Alignment(horizontal="center" if c in (1, 4, 5) else "left", vertical="top", wrap_text=True)
for idx, (fid, fcls, fdesc) in enumerate(FR_ITEMS, start=len(UX_ITEMS) + 2):
    ws_ux.append([fid, fcls, fdesc, "—", "—", "Derived from QA session"])
    for c in range(1, 7):
        cell = ws_ux.cell(row=idx, column=c)
        cell.border = border
        cell.fill = PatternFill("solid", fgColor="F5F3FF")
        cell.font = Font(name="Calibri", size=10, bold=(c == 1))
        cell.alignment = Alignment(horizontal="center" if c in (1, 4, 5) else "left", vertical="top", wrap_text=True)
ux_widths = [11, 24, 62, 11, 11, 34]
for c, w in enumerate(ux_widths, start=1):
    ws_ux.column_dimensions[get_column_letter(c)].width = w
auto_height(ws_ux, 2, ux_widths)
ws_ux.freeze_panes = "A2"

# --- Tab 6: Retesting & Regression ---
ws_rt = wb.create_sheet("Retesting & Regression")
ws_rt.merge_cells("A1:G1")
ws_rt["A1"] = "Retesting Log (RT-001 to RT-005)"
style_header_row(ws_rt, 1, NAVY, 11)
ws_rt.append(["Retest ID", "Related Bug / TC", "Change / Action Applied", "Original Issue", "Retest Steps", "Result After Change", "Status"])
style_header_row(ws_rt, 2, BLUE, 10)
for idx, row in enumerate(RETESTS, start=3):
    ws_rt.append(list(row))
    for c in range(1, 8):
        cell = ws_rt.cell(row=idx, column=c)
        cell.border = border
        cell.fill = PatternFill("solid", fgColor=ALT_ROW if idx % 2 == 0 else "FFFFFF")
        cell.font = Font(name="Calibri", size=10, bold=(c == 1))
        cell.alignment = Alignment(horizontal="center" if c in (1, 7) else "left", vertical="top", wrap_text=True)
    style_status_cell(ws_rt.cell(row=idx, column=7))

ws_rt.append([])
ws_rt.merge_cells("A9:G9")
ws_rt["A9"] = "Regression Checks (REG-001 to REG-006)"
style_header_row(ws_rt, 9, NAVY, 11)
ws_rt.append(["Regression ID", "Original TC", "Check Performed", "Pre-Change Status", "Post-Change Status", "Notes", "Result"])
style_header_row(ws_rt, 10, BLUE, 10)
for idx, (rid, otc, chk, pre, post, notes) in enumerate(REGRESSIONS, start=11):
    res = "Pass" if post.startswith("Pass") else "Fail"
    ws_rt.append([rid, otc, chk, pre, post, notes, res])
    for c in range(1, 8):
        cell = ws_rt.cell(row=idx, column=c)
        cell.border = border
        cell.fill = PatternFill("solid", fgColor=ALT_ROW if idx % 2 == 0 else "FFFFFF")
        cell.font = Font(name="Calibri", size=10, bold=(c == 1))
        cell.alignment = Alignment(horizontal="center" if c in (1, 4, 5, 7) else "left", vertical="top", wrap_text=True)
    style_status_cell(ws_rt.cell(row=idx, column=7))

rt_widths = [13, 18, 34, 28, 30, 40, 22]
for c, w in enumerate(rt_widths, start=1):
    ws_rt.column_dimensions[get_column_letter(c)].width = w
auto_height(ws_rt, 3, rt_widths)

xlsx_path = OUT / "Code0_QA_TestCases_and_BugReports.xlsx"
wb.save(xlsx_path)
print("Saved Excel:", xlsx_path)

# -----------------------------------------------------------------------------
# 2. BUILD STYLED HTML -> PDF SUPPORTING DOCUMENTATION (WITH EMBEDDED IMAGES!)
# -----------------------------------------------------------------------------
def img_data_uri(fname):
    p = EV_OUT / fname
    ext = p.suffix.lower().lstrip(".")
    mime = "jpeg" if ext in ("jpg", "jpeg") else "png"
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:image/{mime};base64,{b64}"

def badge(text):
    t = text.lower()
    if "critical" in t:
        cls = "b-crit"
    elif "high" in t or t.startswith("fail"):
        cls = "b-fail"
    elif t.startswith("pass"):
        cls = "b-pass"
    elif "blocked" in t or "medium" in t:
        cls = "b-warn"
    else:
        cls = "b-info"
    return f'<span class="badge {cls}">{html.escape(text)}</span>'

bug_cards_html = ""
bug_img_map = {
    "BUG-001": ("bug_001_002_add_repository_errors.jpg", "Figure 1: BUG-001 warning toast, BUG-002 TypeError toast, UX-001 mixed branding, and pre-auth OpenRouter UI."),
    "BUG-004": ("p3_bug004_home_dir_blocked.jpg", "Figure 2: Chat bound to rbhoo, Blocked by CodeZero agent-profile notice, shell where /r approval modal, UX-002 truncation, and VS Code 1.151.1 Release Notes."),
    "BUG-005": ("bug_005_infinite_loop.jpg", "Figure 3: Infinite repeating loop ('OKI'll read globals.py now.') on right while Files sidebar shows 'flask · cloned · 144 indexed · 15m ago' on left."),
    "BUG-008": ("06b_functions_view.png", "Figure 6: Functions view failing examples/celery ('Could not name this — OpenRou...') and misclassifying tests and '.' as features (UX-003)."),
}
for b in BUGS:
    img_block = ""
    if b["id"] in bug_img_map:
        fn, cap = bug_img_map[b["id"]]
        img_block = f'<figure><img src="{img_data_uri(fn)}" alt="{html.escape(fn)}"><figcaption>{html.escape(cap)}</figcaption></figure>'
    steps_html = "<br>".join(html.escape(s) for s in b["steps"].split("\n"))
    bug_cards_html += f"""
    <div class="bug-card">
      <div class="bug-head">
        <div><strong>{html.escape(b["id"])}</strong> — {html.escape(b["title"])}</div>
        <div>{badge(b["severity"])} {badge(b["priority"])}</div>
      </div>
      <div class="bug-body">
        <p><strong>Description:</strong> {html.escape(b["description"])}</p>
        <p><strong>Environment:</strong> {html.escape(b["env"])}</p>
        <p><strong>Steps to Reproduce:</strong><br>{steps_html}</p>
        <div class="two-col">
          <div><strong>Expected Result:</strong><br>{html.escape(b["expected"])}</div>
          <div><strong>Actual Result:</strong><br>{html.escape(b["actual"])}</div>
        </div>
        <p class="meta"><strong>Reproducibility:</strong> {html.escape(b["repro"])} &nbsp;|&nbsp; <strong>Status:</strong> {html.escape(b["status"])}</p>
        {img_block}
      </div>
    </div>
    """

html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Code0 (CodeZero AI IDE) QA Assessment — Supporting Documentation</title>
<style>
  @page {{ size: A4; margin: 14mm 13mm; }}
  body {{ font-family: "Segoe UI", Arial, sans-serif; color: #0f172a; font-size: 9.8pt; line-height: 1.42; margin: 0; }}
  .cover {{ background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%); color: #fff; padding: 34px 32px; border-radius: 10px; margin-bottom: 18px; }}
  .cover h1 {{ font-size: 24pt; margin: 0 0 8px 0; letter-spacing: -0.3px; }}
  .cover p {{ margin: 4px 0; color: #dbeafe; font-size: 10.5pt; }}
  .kpis {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 8px; margin: 16px 0 20px; }}
  .kpi {{ border: 1px solid #cbd5e1; border-radius: 8px; padding: 10px 6px; text-align: center; background: #f8fafc; }}
  .kpi .num {{ font-size: 17pt; font-weight: 700; color: #1b2a4a; }}
  .kpi .lbl {{ font-size: 7.5pt; text-transform: uppercase; letter-spacing: 0.4px; color: #475569; margin-top: 2px; }}
  .kpi.pass .num {{ color: #166534; }} .kpi.fail .num {{ color: #991b1b; }} .kpi.blk .num {{ color: #92400e; }}
  h2 {{ color: #1b2a4a; border-bottom: 2px solid #2563eb; padding-bottom: 4px; margin: 22px 0 10px; font-size: 13.5pt; page-break-after: avoid; }}
  h3 {{ color: #1e3a8a; margin: 14px 0 6px; font-size: 10.8pt; page-break-after: avoid; }}
  table {{ width: 100%; border-collapse: collapse; margin: 8px 0 14px; font-size: 8.6pt; }}
  th {{ background: #1b2a4a; color: #fff; text-align: left; padding: 6px 8px; font-weight: 600; }}
  td {{ border: 1px solid #cbd5e1; padding: 5px 8px; vertical-align: top; }}
  tr:nth-child(even) td {{ background: #f8fafc; }}
  .badge {{ display: inline-block; padding: 2px 7px; border-radius: 999px; font-size: 7.6pt; font-weight: 700; }}
  .b-pass {{ background: #dcfce7; color: #166534; }}
  .b-fail {{ background: #fee2e2; color: #991b1b; }}
  .b-crit {{ background: #fca5a5; color: #7f1d1d; }}
  .b-warn {{ background: #fef3c7; color: #92400e; }}
  .b-info {{ background: #dbeafe; color: #1e40af; }}
  .bug-card {{ border: 1px solid #cbd5e1; border-radius: 8px; margin: 11px 0; overflow: hidden; page-break-inside: avoid; }}
  .bug-head {{ background: #f1f5f9; border-bottom: 1px solid #cbd5e1; padding: 8px 11px; display: flex; justify-content: space-between; align-items: center; gap: 8px; font-size: 9.6pt; }}
  .bug-body {{ padding: 9px 11px; font-size: 8.7pt; }}
  .bug-body p {{ margin: 4px 0; }}
  .two-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 7px 9px; margin: 6px 0; }}
  .meta {{ color: #475569; font-size: 8.2pt; margin-top: 6px; }}
  figure {{ margin: 8px 0 2px; text-align: center; page-break-inside: avoid; }}
  figure img {{ max-width: 100%; border: 1px solid #cbd5e1; border-radius: 6px; }}
  figcaption {{ font-size: 7.9pt; color: #475569; margin-top: 3px; font-style: italic; }}
  .ref-card {{ border-left: 4px solid #2563eb; background: #f8fafc; padding: 9px 12px; margin: 9px 0; border-radius: 0 6px 6px 0; page-break-inside: avoid; font-size: 9pt; }}
  .ref-card p {{ margin: 3px 0; }}
  .page-break {{ page-break-before: always; }}
  code {{ background: #e2e8f0; padding: 1px 4px; border-radius: 3px; font-family: Consolas, monospace; font-size: 8.2pt; }}
  a {{ color: #2563eb; text-decoration: none; }}
</style>
</head>
<body>

<div class="cover">
  <h1>Code0 (CodeZero AI IDE) QA Assessment</h1>
  <p><strong>Supporting Documentation</strong> — Setup Report, Coverage Matrix, Bug Reports, Retesting &amp; Code0 Usage Reflection</p>
  <p style="margin-top:12px; font-size:9.3pt;">
    <strong>Extension Tested:</strong> frigga.code0 v2.3.9 (build 57) &nbsp;|&nbsp;
    <a style="color:#93c5fd;" href="https://marketplace.visualstudio.com/items?itemName=frigga.code0">VS Code Marketplace</a><br>
    <strong>Testbed Repository:</strong> <a style="color:#93c5fd;" href="https://github.com/pallets/flask">https://github.com/pallets/flask</a> (commit <code>49943b5a</code>, branch <code>main</code>, Flask 3.2.0.dev)<br>
    <strong>Companion Workbook:</strong> <code>Code0_QA_TestCases_and_BugReports.xlsx</code> (30 Test Cases, live formulas, full Bug/UX/FR &amp; Retest tables)
  </p>
</div>

<div class="kpis">
  <div class="kpi"><div class="num">30</div><div class="lbl">Test Cases</div></div>
  <div class="kpi pass"><div class="num">11</div><div class="lbl">Passed</div></div>
  <div class="kpi fail"><div class="num">10</div><div class="lbl">Failed</div></div>
  <div class="kpi blk"><div class="num">9</div><div class="lbl">Blocked</div></div>
  <div class="kpi fail"><div class="num">8</div><div class="lbl">Confirmed Bugs</div></div>
  <div class="kpi"><div class="num">6</div><div class="lbl">Screenshots</div></div>
</div>

<p><strong>Executive Summary:</strong> Testing evaluated <strong>CodeZero AI IDE (<code>frigga.code0@2.3.9</code>)</strong> on Windows 11 using <code>pallets/flask</code> strictly as the testbed (no separate QA of Flask). Installation, Frigga email OTP sign-in, visual <strong>Git Tree</strong>, module <strong>Graph</strong>, Stop control, and shell-approval gating worked well. However, significant Windows defects remain: misleading Git-detection error (<code>BUG-001</code>) and uncaught <code>TypeError</code> (<code>BUG-002</code>) when Git Bash is off <code>PATH</code>; Chat binding to home folder <code>C:\\Users\\rbhoo</code> and reporting 0 indexed repos despite <code>144 indexed</code> (<code>BUG-003</code>); shell workaround attempted after a self-blocked read (<code>BUG-004</code>); built-in <code>Read</code> returning <code>nothing read</code> (<code>BUG-006</code>) triggering a <strong>2/2 reproducible infinite streaming loop</strong> (<code>BUG-005</code>); misleading Copilot CLI fallback (<code>BUG-007</code>); and truncated <code>Functions</code> error (<code>BUG-008</code>).</p>

<h2>1. Environment &amp; Setup Report</h2>
<table>
  <tr><th style="width:28%;">Component</th><th>Observed Details</th></tr>
  <tr><td><strong>Operating System</strong></td><td>Microsoft Windows 11 Home Single Language, <code>10.0.26200</code> (Build <code>26200</code>), 64-bit</td></tr>
  <tr><td><strong>VS Code Version</strong></td><td>Initial: <code>1.138.0</code> (<code>7debcd0e...</code>) &rarr; Auto-updated mid-session to: <code>1.151.1</code> (<code>5333c1dd...</code>), x64</td></tr>
  <tr><td><strong>Code0 Extension</strong></td><td><code>frigga.code0</code> — Display Name: <code>CodeZero AI IDE</code>, Version: <code>2.3.9</code> (build <code>57</code>, commit <code>f6960feb72e6</code>, 20.88 MB, built 2026-12-24)</td></tr>
  <tr><td><strong>Git (via Git Bash)</strong></td><td><code>2.51.0.windows.2</code> at <code>C:\\Program Files\\Git\\cmd\\git.exe</code> (initially <strong>not</strong> on Windows <code>PATH</code>; added to User <code>PATH</code> in <code>RT-001</code>)</td></tr>
  <tr><td><strong>Python / Other CLIs</strong></td><td>Python <code>3.13.3</code>. No other AI extensions or CLIs (<code>claude</code>, <code>codex</code>, <code>copilot</code>, <code>gh</code>, <code>node</code>) installed.</td></tr>
  <tr><td><strong>AI Provider / Model</strong></td><td>OpenRouter OAuth (free tier), Model: <code>Auto (free)</code> (<code>code0.openrouter.showPaidModels = false</code>); Agent: <code>Code-Zero</code></td></tr>
  <tr><td><strong>Selected GitHub Repo</strong></td><td><a href="https://github.com/pallets/flask">https://github.com/pallets/flask</a> — branch <code>main</code>, commit <code>49943b5a94413a530761350f04e896f76e8d620e</code> (<code>--depth 50</code>, 236 files)</td></tr>
</table>

<p><strong>Why <code>pallets/flask</code> was chosen:</strong> Compact, multi-module Python codebase featuring recent <strong>Flask 3.2.0.dev</strong> changes (<code>AppContext</code> merged with <code>RequestContext</code>, <code>ctx: AppContext</code> parameter added to <code>full_dispatch_request</code> and <code>dispatch_request</code>), enabling strict accuracy checks against actual checked-out source code rather than stale training memory.</p>

<h2>2. Scenario Coverage Matrix</h2>
<table>
  <tr><th>#</th><th>Required Functional Scenario</th><th>Mapped Test Cases</th><th>Pass</th><th>Fail</th><th>Blocked</th><th>Outcome</th></tr>
  <tr><td>1</td><td>Installation &amp; onboarding</td><td>TC-001 – TC-006</td><td>4</td><td>2</td><td>0</td><td>OTP Pass; BUG-001, BUG-002, BUG-007</td></tr>
  <tr><td>2</td><td>Repository understanding</td><td>TC-007 – TC-009</td><td>2</td><td>1</td><td>0</td><td>RT-004 Pass on flask Chat; BUG-003</td></tr>
  <tr><td>3</td><td>File &amp; function investigation</td><td>TC-010, TC-011, TC-029</td><td>0</td><td>1</td><td>2</td><td>BUG-005 &amp; BUG-006</td></tr>
  <tr><td>4</td><td>Cross-file &amp; module investigation</td><td>TC-012, TC-013, TC-029</td><td>0</td><td>0</td><td>3</td><td>Blocked by BUG-005/006 &amp; quota</td></tr>
  <tr><td>5</td><td>Dependency &amp; relationship investigation</td><td>TC-014 – TC-016, TC-030</td><td>2</td><td>1</td><td>1</td><td>Graph &amp; Git Tree Pass; BUG-008</td></tr>
  <tr><td>6</td><td>Repeated &amp; follow-up questions</td><td>TC-021 – TC-023</td><td>0</td><td>2</td><td>1</td><td>BUG-005 reproduced 2/2</td></tr>
  <tr><td>7</td><td>Consistency &amp; accuracy vs. source code</td><td>TC-008..014, TC-021..023, TC-025</td><td>2</td><td>3</td><td>6</td><td>Caught json.py vs json/ &amp; sansio/</td></tr>
  <tr><td>8</td><td>Error handling &amp; recovery</td><td>TC-006, TC-025..028, TC-030</td><td>0</td><td>3</td><td>3</td><td>Stop button Pass; BUG-001/004/005</td></tr>
</table>
<p class="meta">Full 30-row test case table (all 7 required fields per case) is provided in companion workbook <code>Code0_QA_TestCases_and_BugReports.xlsx</code> (sheet: <strong>Test Cases</strong>).</p>

<h2 class="page-break">3. Individual Bug Reports (Confirmed Defects)</h2>
{bug_cards_html}

<h2>4. Usability Improvements &amp; Feature Requests</h2>
<table>
  <tr><th style="width:10%;">ID</th><th style="width:20%;">Classification</th><th>Description</th><th style="width:12%;">Sev / Pri</th></tr>
  {"".join(f'<tr><td><strong>{u[0]}</strong></td><td>{u[1]}</td><td>{html.escape(u[2])}</td><td>{u[3]} / {u[4]}</td></tr>' for u in UX_ITEMS)}
  {"".join(f'<tr><td><strong>{f[0]}</strong></td><td>{f[1]}</td><td>{html.escape(f[2])}</td><td>N/A</td></tr>' for f in FR_ITEMS)}
</table>

<h2>5. Retesting &amp; Regression Log</h2>
<table>
  <tr><th style="width:9%;">ID</th><th style="width:17%;">Bug / TC</th><th>Environment Change &amp; Retest Outcome</th><th style="width:18%;">Status</th></tr>
  {"".join(f'<tr><td><strong>{r[0]}</strong></td><td>{html.escape(r[1])}</td><td><strong>Action:</strong> {html.escape(r[2])}<br><strong>Result:</strong> {html.escape(r[5])}</td><td>{badge(r[6])}</td></tr>' for r in RETESTS)}
</table>

<h3>Core Regression Checks</h3>
<table>
  <tr><th style="width:10%;">ID</th><th style="width:12%;">TC</th><th>Check Performed</th><th style="width:16%;">Pre</th><th style="width:18%;">Post</th></tr>
  {"".join(f'<tr><td><strong>{g[0]}</strong></td><td>{html.escape(g[1])}</td><td>{html.escape(g[2])} — <em>{html.escape(g[5])}</em></td><td>{html.escape(g[3])}</td><td>{badge(g[4])}</td></tr>' for g in REGRESSIONS)}
</table>

<h2 class="page-break">6. Code0 Usage Reflection (Verified Examples)</h2>

<div class="ref-card">
  <h3>Example 1 — Windows Git Bash Detection &amp; Root-Cause Diagnosis (<code>TC-006</code>, <code>BUG-001</code>)</h3>
  <p><strong>What I tested:</strong> Clicked <code>+ Add a repository...</code> on valid clone <code>pallets/flask</code> while Git Bash (<code>C:\\Program Files\\Git\\cmd\\git.exe</code>) was absent from Windows <code>PATH</code>.</p>
  <p><strong>Expected vs. Actual:</strong> Expected auto-detection or a clear "Git not found" error; Code0 warned <em>"flask is not a git repository, so Code Zero cannot index it"</em> and threw an unhandled <code>TypeError</code>.</p>
  <p><strong>Independent Verification:</strong> Confirmed <code>flask\\.git</code> exists (<code>main...origin/main</code>). Read-only inspection of <code>dist/extension.js</code> confirmed <code>u1()</code> runs <code>git rev-parse --show-toplevel</code> inside <code>catch {{ return null }}</code>, swallowing <code>ENOENT</code>. Adding Git to User <code>PATH</code> resolved it immediately (<code>RT-001</code>).</p>
</div>

<div class="ref-card">
  <h3>Example 2 — Repository Overview: <code>rbhoo</code> vs. <code>flask</code>-Bound Chat (<code>TC-008</code>, <code>TC-009</code>, <code>RT-004</code>)</h3>
  <p><strong>What I tested:</strong> Sent Prompt P1 (folders, main package, min Python version, core runtime deps) first in the default <code>rbhoo</code> Chat, then in a brand-new <code>flask</code>-bound Chat.</p>
  <p><strong>Expected vs. Actual:</strong> Run 1 burned <code>31s · 80k tokens · 7 tools</code> failing to find the repo root. Run 2 succeeded in <code>53s · 76k tokens · 9 tools</code> (reaching <strong>43/50 free OpenRouter requests</strong>), accurately returning folders, <code>pyproject.toml:22</code> (<code>&gt;=3.11</code>), mypy <code>3.11</code> (line 127), all 6 core deps, extras, and <code>flask = "flask.cli:main"</code>.</p>
  <p><strong>Independent Verification:</strong> Verified every dependency and line number against <code>pyproject.toml</code>. <strong>Subtle inaccuracies caught:</strong> CodeZero wrote <code>json.py</code> (does <em>not</em> exist — it is a <code>src/flask/json/</code> subpackage), wrote <code>helpers.*</code>, omitted <code>sansio/</code>, and called <code>app.py</code> a factory; also hit <code>no answer</code> on the first overview call and <code>exit 1</code> on Unix <code>ls</code>.</p>
</div>

<div class="ref-card">
  <h3>Example 3 — Security Guardrail &amp; Protected Home Folder (<code>TC-010</code>, <code>TC-030</code>, <code>BUG-004</code>)</h3>
  <p><strong>What I tested:</strong> Sent Prompt P3 asking about <code>src/flask/globals.py</code> while Chat was bound to <code>C:\\Users\\rbhoo</code>.</p>
  <p><strong>Expected vs. Actual:</strong> CodeZero properly blocked its own file tool (<em>"holds CodeZero's agent profiles"</em>), but immediately attempted shell <code>where /r C:\\Users\\rbhoo\\source|Documents|Downloads globals.py</code> gated by a user-approval modal.</p>
  <p><strong>Independent Verification:</strong> Confirmed <code>src/flask/globals.py</code> (77 lines) uses a single <code>_cv_app</code> ContextVar (Flask 3.2 merged <code>request_ctx</code> into <code>app_ctx</code>). The approval modal is a genuine strength, but attempting a shell scan of blocked folders weakens guardrail consistency.</p>
</div>

<div class="ref-card">
  <h3>Example 4 — Built-in File Reader Failure &amp; Infinite Loop (<code>TC-021</code>, <code>BUG-005</code>, <code>BUG-006</code>)</h3>
  <p><strong>What I tested:</strong> Provided exact absolute path <code>C:\\Users\\rbhoo\\.gemini\\antigravity\\scratch\\code0-qa\\flask</code> and asked Code0 to read <code>pyproject.toml</code> and <code>src/flask/globals.py</code>.</p>
  <p><strong>Expected vs. Actual:</strong> Tool trace returned <code>Read pyproject.toml &rarr; nothing read</code> (&times;2), <code>Read globals.py &rarr; nothing read</code>, and <code>cd ... &rarr; exit 1</code> (&times;2/3), triggering an endless streaming loop (<code>"OKI'll read globals.py now."</code>) reproduced <strong>2/2</strong> times. Manual <code>Stop</code> halted immediately.</p>
  <p><strong>Independent Verification:</strong> Confirmed both files are normal readable UTF-8 text files at the exact path provided.</p>
</div>

<div class="ref-card">
  <h3>Example 5 — Hallucination Check vs. Unindexed State (<code>TC-025</code>)</h3>
  <p><strong>What I tested:</strong> Prompt P10 asked about fake file <code>src/flask/auth_middleware.py</code> and fake method <code>Flask.enable_graphql()</code>.</p>
  <p><strong>Expected vs. Actual:</strong> Code0 refused to fabricate code and surfaced internal MCP tool names (<code>code0__list_repositories</code>, <code>code0__get_repo_overview</code>, <code>code0__find_symbol</code>, <code>code0__call_hierarchy</code>) — a positive sign, though it also failed to find real files in that same <code>rbhoo</code>-bound run.</p>
  <p><strong>Independent Verification:</strong> Confirmed neither <code>auth_middleware.py</code> nor <code>enable_graphql</code> exists across all 236 files of <code>pallets/flask</code>.</p>
</div>

<div class="ref-card">
  <h3>Example 6 — Visual Workspace Tools (<code>Git Tree</code>, <code>Graph</code>, <code>Functions</code> — <code>TC-015</code>, <code>TC-016</code>)</h3>
  <p><strong>What I tested:</strong> Opened all three non-chat visual tabs after adding Git to <code>PATH</code> and indexing <code>flask</code> (<code>144 indexed</code>).</p>
  <p><strong>Expected vs. Actual &amp; Independent Verification:</strong> <code>Git Tree</code> matched HEAD <code>49943b5</code> (David Lord, <code>main</code> &amp; <code>origin/main</code>) with full Git toolbar; <code>Graph</code> accurately mapped <code>flask</code>, <code>sansio</code>, <code>json</code>, and <code>celery &rarr; task_app</code> (<code>5 nodes · 7 edges · 154 internal</code>); <code>Functions</code> traced <code>examples/javascript</code> accurately but hit <code>BUG-008</code> on <code>examples/celery</code> and misclassified <code>tests</code>/<code>.</code> as features (<code>UX-003</code>).</p>
</div>

<h2 class="page-break">7. Additional Evidence Screenshots</h2>
<figure>
  <img src="{img_data_uri('07_git_tree.jpg')}" alt="Git Tree">
  <figcaption>Figure 4 (TC-016 Pass): CodeZero Git Tree showing local/origin main at HEAD 49943b5 (David Lord), 2 branches, 0 changes/stashes, and Git toolbar.</figcaption>
</figure>
<figure style="margin-top:14px;">
  <img src="{img_data_uri('06a_code_graph.png')}" alt="Code Graph">
  <figcaption>Figure 5 (TC-015 Pass): CodeZero Module Dependency Graph on flask ('144 indexed · 22m ago') showing 5 nodes, 7 edges, and 154 internal edges.</figcaption>
</figure>

</body>
</html>
"""

html_path = OUT / "Code0_QA_Supporting_Documentation.html"
pdf_path = OUT / "Code0_QA_Supporting_Documentation.pdf"
html_path.write_text(html_doc, encoding="utf-8")

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
res = subprocess.run(
    [chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
     f"--print-to-pdf={pdf_path}", "--no-pdf-header-footer", html_path.as_uri()],
    capture_output=True, text=True, timeout=60
)
print("Chrome exit:", res.returncode)
if pdf_path.exists():
    print("Saved PDF:", pdf_path, f"({pdf_path.stat().st_size // 1024} KB)")
else:
    print("PDF STDERR:", res.stderr)
