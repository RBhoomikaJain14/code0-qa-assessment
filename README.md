# Code0 (CodeZero) VS Code Extension - QA Assessment

This repository contains my QA testing work for the **CodeZero AI IDE (Code0)** VS Code extension (`frigga.code0`, version `2.3.9`).

- **Extension tested:** https://marketplace.visualstudio.com/items?itemName=frigga.code0
- **GitHub repo used for testing:** https://github.com/pallets/flask (branch `main`, commit `49943b5a`)
- **My testing scope:** I tested Code0 itself (installation, setup, repo understanding, file investigation, usability, reliability, and error handling). I did not perform a separate QA assessment of Flask.

---

## What Is in This Repository

| File / Folder | What It Contains |
| :--- | :--- |
| `Code0_QA_Report_Simple.pdf` | The full written QA report (8 pages) with setup details, scenario coverage matrix, all 8 bug reports, usability improvements, feature requests, retesting log, 5+ usage reflection examples, and embedded screenshots. |
| `Code0_QA_TestCases_and_BugReports.xlsx` | Excel workbook with 6 tabs: Summary, all 30 Test Cases, Coverage Matrix (with live formulas), Bug Reports, UX & Feature Requests, and Retesting & Regression. |
| `evidence/` | All 6 original screenshots captured during testing. |

---

## Environment Used

- **OS:** Windows 11 Home Single Language (10.0.26200, 64-bit)
- **VS Code:** Started on `1.138.0`, auto-updated mid-session to `1.151.1`
- **Code0 extension:** `frigga.code0` v2.3.9 (build 57)
- **Git:** Git Bash `2.51.0.windows.2` (`C:\Program Files\Git\cmd\git.exe` - initially not on Windows `PATH`, added during retesting)
- **Python:** `3.13.3`
- **AI provider in Code0:** OpenRouter (free OAuth login), model `Auto (free)`
- **Other AI extensions or CLIs installed:** None

### Why I Chose `pallets/flask`

`pallets/flask` is a clean, well-known Python project with multiple connected modules and clear dependency info in `pyproject.toml`. It also has recent Flask `3.2.0.dev` changes (such as merging `RequestContext` into `AppContext`), which made it easy to check whether Code0 actually read the local files instead of guessing from older memory.

---

## Quick Results Summary

- **Total test cases:** 30
  - **Pass:** 11
  - **Fail:** 10
  - **Blocked:** 9
- **Confirmed bugs:** 8 (`BUG-001` to `BUG-008`)
- **Usability improvements:** 3 (`UX-001` to `UX-003`)
- **Feature requests:** 3 (`FR-001` to `FR-003`)

---

## What Worked Well

- Installing the extension and signing in with email + OTP worked smoothly.
- **Git Tree** showed the exact commit history, branches, and HEAD commit (`49943b5` by David Lord) once Git was added to Windows `PATH`.
- **Graph** showed real module dependencies across `flask`, `sansio`, `json`, and `celery` (`5 nodes, 7 edges, 154 internal`).
- The **Stop** button stopped a stuck chat response immediately without freezing VS Code.
- Code0 asked for permission before trying to run a shell command.
- When I opened a fresh chat bound directly to `flask`, it gave an accurate repository overview (folders, `pyproject.toml:22` Python `>=3.11`, all 6 core dependencies, optional extras, and `flask = "flask.cli:main"`).

---

## Main Bugs Found (in Simple Terms)

1. **`BUG-001` (High / P2):** When Git Bash was not on Windows `PATH`, Code0 falsely said *"flask is not a git repository"* instead of saying Git was not found. Checking `dist/extension.js` showed `u1()` catches every error and returns `null`.
2. **`BUG-002` (High / P2):** During the same `Add a repository...` failure, VS Code showed an unhandled error: `Error running command code0.addRepository: Cannot read properties ...`
3. **`BUG-003` (High / P1):** Chat stayed attached to my home folder (`C:\Users\rbhoo`) instead of `flask`, and claimed 0 repos were indexed even while the sidebar showed `flask - cloned - 144 indexed`. It spent 31s, 80k tokens, and 7 tools without answering.
4. **`BUG-004` (High / P1):** After blocking its own search tool on `C:\Users\rbhoo` (where Code0 stores agent profiles), the agent tried a shell command (`where /r`) to search my `source`, `Documents`, and `Downloads` folders anyway.
5. **`BUG-005` (Critical / P1):** When trying to read `globals.py`, Chat got stuck repeating `"OKI'll read globals.py now."` endlessly with no auto-stop guard. Reproduced 2 out of 2 times.
6. **`BUG-006` (Critical / P1):** The built-in file reader returned `nothing read` for normal existing files (`pyproject.toml` and `globals.py`), which directly caused the loop in `BUG-005`.
7. **`BUG-007` (Medium / P2):** After restarting VS Code, Chat failed and told me to install GitHub Copilot CLI even though the UI had shown `OpenRouter | Auto (free)`. Connecting OpenRouter via OAuth fixed this.
8. **`BUG-008` (Medium / P3):** In the **Functions** tab, naming `examples/celery` failed with a cut-off error (`Could not name this - OpenRou...`) and no retry button.

### Other Notes (Not Bugs)

- **Usability improvements:** Inconsistent product naming (`CodeZero`, `Code Zero`, and `Code-Zero`), truncated sidebar text (`not indexed by C...`), and test folders (`tests`, `examples/tutorial/tests`, `.`) listed as "features" in the Functions tab.
- **Accuracy & token cost:** Even on the passing `flask` overview run, Code0 wrote `json.py` (it is actually a `src/flask/json/` folder), left out `sansio/`, hit `exit 1` running Linux `ls` on Windows, and used `53s`, `76k tokens`, and `9 tools` (pushing my OpenRouter free account to `43/50` requests for the day).
- **Feature requests:** Auto-detect Windows Git Bash paths, add an automatic loop/token circuit breaker, and add a repo switcher right in the Chat header plus Markdown chat export.

---

## Retesting Summary

| Retest | What I Did | Result |
| :--- | :--- | :--- |
| `RT-001` | Added `C:\Program Files\Git\cmd` to Windows User `PATH` and restarted VS Code | **Pass** - Code0 recognized `flask` and indexed 144 files |
| `RT-002` | Repeated the `globals.py` read with the full absolute path | **Fail** - Reproduced `nothing read` and infinite loop (2/2) |
| `RT-003` | Connected OpenRouter via free OAuth | **Pass** - Stopped asking for Copilot CLI |
| `RT-004` | Opened a fresh Chat bound directly to `flask` and re-ran Prompt P1 | **Pass** - Returned accurate overview (with minor notes above) |
| `RT-005` | Opened Git Tree, Graph, and Functions after Git fix & indexing | **Pass (with notes)** - Git Tree & Graph passed; Functions had `BUG-008` and `UX-003` |

---

## How to View the Screenshots

All 6 original screenshots are in the `evidence/` folder (and are also embedded inside `Code0_QA_Report_Simple.pdf`):

- `bug_001_002_add_repository_errors.jpg` - `BUG-001`, `BUG-002`, and mixed naming (`UX-001`)
- `p3_bug004_home_dir_blocked.jpg` - `rbhoo` chat binding, blocked read notice, and `where /r` approval popup (`BUG-004`)
- `bug_005_infinite_loop.jpg` - Infinite loop (`BUG-005`) while sidebar shows `flask - 144 indexed` (`BUG-003`)
- `07_git_tree.jpg` - Working Git Tree at commit `49943b5`
- `06a_code_graph.png` - Working module dependency Graph
- `06b_functions_view.png` - Functions tab showing `BUG-008` and `UX-003`
