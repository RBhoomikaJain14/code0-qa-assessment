# Code0 (CodeZero AI IDE) QA Assessment â€” Complete Submission Summary

**Extension Evaluated:** [CodeZero AI IDE (`frigga.code0`) v2.3.9](https://marketplace.visualstudio.com/items?itemName=frigga.code0)  
**Testbed Repository:** [`pallets/flask`](https://github.com/pallets/flask) @ commit `49943b5a94413a530761350f04e896f76e8d620e` (`main`, Flask `3.2.0.dev`)  
**Environment:** Windows 11 Home (`10.0.26200`, x64) | VS Code `1.138.0` â†’ auto-updated mid-session to `1.151.1` | Git Bash `2.51.0.windows.2` | Python `3.13.3` | AI Provider: OpenRouter (`Auto (free)`)

---

## Executive Summary

| Metric | Result |
| :--- | :--- |
| **Total Test Cases** | **30** (exceeds minimum of `25`) |
| **Pass / Fail / Blocked** | **11 Pass** Â· **10 Fail** Â· **9 Blocked** |
| **Confirmed Defects (Bugs)** | **8** (`BUG-001` â€“ `BUG-008`, incl. 2 Critical P1, 4 High, 2 Medium) |
| **Usability Improvements** | **3** (`UX-001` â€“ `UX-003`) |
| **Feature Requests** | **3** (`FR-001` â€“ `FR-003`) |
| **Retests Executed** | **`RT-001` Pass** (Git `PATH` fix), **`RT-002` Fail** (`BUG-005` 2/2 repro), **`RT-003` Pass** (OpenRouter OAuth), **`RT-004` Pass** (fresh `flask`-bound Chat), **`RT-005` Pass w/ caveats** (`Git Tree`, `Graph`, `Functions`) |
| **Evidence Screenshots** | **6 authentic screenshots** saved in `evidence/` |
| **Usage Reflection Examples** | **5+ real documented examples** with independent Flask source verification |

**Key Conclusion:** Once Git Bash is added to `PATH` and a fresh Chat is explicitly bound to `flask`, **Code0's visual tools (`Git Tree`, `Graph`) and repo overview (`P1`) work well** (with minor inaccuracies like `json.py` vs. `json/` subpackage and high free-tier token cost: `76k` tokens / `9` tools / `43/50` daily requests). However, on Windows 11, **critical issues remain**: `u1()` swallowing `ENOENT` (`BUG-001`), uncaught `code0.addRepository` `TypeError` (`BUG-002`), Chat silently binding to `C:\Users\rbhoo` (`BUG-003`) and attempting shell `where /r` after self-blocking (`BUG-004`), built-in `Read` returning `nothing read` (`BUG-006`) triggering a reproducible infinite streaming loop (`BUG-005`), misleading Copilot CLI error (`BUG-007`), and truncated `Functions` error (`BUG-008`).

---

## Deliverable Files Index

| # | Deliverable | File |
| :- | :--- | :--- |
| â˜… | **Single Combined Submission Report (PDF/Doc-ready)** | [COMPLETE_SUBMISSION_REPORT.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/COMPLETE_SUBMISSION_REPORT.md) |
| 1 | Environment & Setup Report (+ GitHub repo link) | [01_environment_and_setup_report.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/01_environment_and_setup_report.md) |
| 2 | 30 Meaningful Test Cases (Markdown + CSV) | [02_test_cases.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/02_test_cases.md) Â· [02_test_cases.csv](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/02_test_cases.csv) |
| 3 | Scenario Coverage Matrix | [03_scenario_coverage_matrix.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/03_scenario_coverage_matrix.md) |
| 4 | Individual Bug Reports (+ UX Improvements & Feature Requests) | [04_bug_reports.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/04_bug_reports.md) |
| 5 | Retesting & Regression Log | [05_retesting_and_regression.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/05_retesting_and_regression.md) |
| 6 | Code0 Usage Reflection (Verified Examples) | [06_code0_usage_reflection.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/06_code0_usage_reflection.md) |
| 7 | Evidence Folder (6 Screenshots) | [evidence/](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/) |

### Saved Evidence Screenshots (`evidence/`)
1. [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg) â€” `BUG-001`, `BUG-002`, `UX-001`, pre-auth `OpenRouter` UI.
2. [p3_bug004_home_dir_blocked.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/p3_bug004_home_dir_blocked.jpg) â€” `rbhoo` binding, `Blocked by CodeZero`, `where /r` approval modal (`BUG-004`), `UX-002`, VS Code `1.151.1` Release Notes.
3. [bug_005_infinite_loop.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_005_infinite_loop.jpg) â€” Infinite `"OKI'll read globals.py now."` loop (`BUG-005`) right alongside **`flask Â· cloned Â· 144 indexed Â· 15m ago`** (`BUG-003`).
4. [07_git_tree.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/07_git_tree.jpg) â€” `Git Tree` passing (`TC-016`, HEAD `49943b5`).
5. [06a_code_graph.png](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/06a_code_graph.png) â€” `Graph` passing (`TC-015`, `5 nodes Â· 7 edges Â· 154 internal`).
6. [06b_functions_view.png](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/06b_functions_view.png) â€” `Functions` mapping `examples/javascript`, failing `examples/celery` (`BUG-008`), mislabeling `tests`/`.` (`UX-003`).


---

# 1. Environment & Setup Report â€” Code0 (CodeZero) QA Assessment

> **Assessment Scope:** Evaluating **CodeZero AI IDE (`frigga.code0`)** functionality, accuracy, reliability, and usability using a publicly available GitHub repository (`pallets/flask`) solely as the testing environment (no separate QA assessment of Flask itself).

---

## 1.1 Environment Details

| Component | Details | Verified Via |
| :--- | :--- | :--- |
| **Operating System** | Microsoft Windows 11 Home Single Language | `Get-CimInstance Win32_OperatingSystem` |
| **OS Version / Build** | `10.0.26200` (Build `26200`), 64-bit | PowerShell |
| **Visual Studio Code (Initial)** | `1.138.0` (commit `7debcd0e2acdea1c52de81bf9ee1620444407dda`, `x64`) | `code --version` |
| **Visual Studio Code (Mid-Session Auto-Update)** | `1.151.1` (commit `5333c1dd678257d8b3d71cbd683e0923ad2d3d0d`, `x64`) | `code --version` & Release Notes tab (`p3_bug004_home_dir_blocked.jpg`) |
| **Code0 Extension ID** | `frigga.code0` (Display Name: `CodeZero AI IDE`) | `code --list-extensions --show-versions` |
| **Code0 Extension Version** | `2.3.9` (build `57`, commit `f6960feb72e6fec8503bf30e123f1df6d3e3d37d`) | `package.json` |
| **Extension Built At** | `2026-12-24T08:32:19.383Z` | `package.json` |
| **Extension Install Size** | `20,880,913` bytes (~19.9 MB) | `package.json` metadata |
| **Required VS Code Engine** | `^1.90.0` (Compatible with both `1.138.0` and `1.151.1`) | `package.json` |
| **Marketplace URL** | https://marketplace.visualstudio.com/items?itemName=frigga.code0 | Official Marketplace |
| **Git (via Git Bash)** | `2.51.0.windows.2` at `C:\Program Files\Git\cmd\git.exe` (and `bin\git.exe`) | Direct executable check |
| **Git on Windows `PATH`** | **Initially:** No (neither User nor Machine `PATH`). **After `RT-001` fix:** Added `C:\Program Files\Git\cmd` to User `PATH`. | PowerShell `[Environment]::SetEnvironmentVariable` |
| **Python** | `3.13.3` (`C:\Users\rbhoo\AppData\Local\Programs\Python\Python313\python.exe`) | `python --version` |
| **Other AI Extensions** | None installed (`copilot`, `claude`, `codex`, `cursor`, `cline`, `continue`, `windsurf`) | `code --list-extensions` |
| **Other AI CLIs on `PATH`** | None (`claude`, `codex`, `gh`, `node`, `copilot` not found on `PATH`) | `Get-Command` |
| **AI Backend Used in Code0** | **OpenRouter** (OAuth connection) â€” Model: **`Auto (free)`** (`code0.openrouter.showPaidModels` = `false`); Agent: `Code-Zero` | Live VS Code Chat UI |

---

## 1.2 Selected Public GitHub Repository (Testbed)

| Attribute | Value |
| :--- | :--- |
| **Repository** | `pallets/flask` |
| **GitHub URL** | https://github.com/pallets/flask |
| **Local Clone Path** | `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` |
| **Branch** | `main` (`main...origin/main`) |
| **Commit Tested** | `49943b5a94413a530761350f04e896f76e8d620e` (`2026-10-30`: *add `versionchanged` for ctx signature change (#6176)*) |
| **Clone Depth** | Shallow clone (`--depth 50`) |
| **Total Files (excl. `.git`)** | `236` files (`src/flask` contains 22 `.py` modules + `sansio/` + `json/` subpackages) |
| **Why Selected** | Compact, well-known multi-module Python codebase with clean dependency metadata (`pyproject.toml`) and recent Flask `3.2.0.dev` architectural changes (`AppContext` merged with `RequestContext`, `ctx: AppContext` parameter added to `full_dispatch_request` & `dispatch_request`), making it ideal for verifying Code0 reads actual checked-out source code rather than relying on stale training memory. |

---

## 1.3 Setup & Onboarding Steps Executed

1. Verified OS (`Windows 11 10.0.26200 x64`) and initial VS Code version (`1.138.0`).
2. Located Git Bash binary (`C:\Program Files\Git\cmd\git.exe`, `2.51.0.windows.2`); confirmed it was absent from Windows `PATH`.
3. Installed `frigga.code0@2.3.9` via CLI:
   ```powershell
   code --install-extension frigga.code0 --force
   ```
   - Output: `Extension 'frigga.code0' v2.3.9 was successfully installed.`
   - Minor CLI note: Node logged a non-blocking `[DEP0169] DeprecationWarning` regarding `url.parse()` (runtime CLI warning, not a Code0 defect).
4. Cloned `https://github.com/pallets/flask.git` (`--depth 50`) into `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask`.
5. Opened VS Code and signed in via **Sign in with Frigga** using email + One-Time Password (OTP) verification â€” completed successfully.
6. Observed **`BUG-001`** and **`BUG-002`** when clicking **`+ Add a repository...`** while Git Bash was off `PATH` (evidence: [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg)).
7. Added `C:\Program Files\Git\cmd` to Windows User `PATH` and restarted VS Code (during which VS Code auto-updated to **`1.151.1`**).
8. Retested adding `flask` (`RT-001`) â€” CodeZero recognized `flask` as a valid Git repository, prompted *"share flask with your team's graph"*, and showed **`flask` cloned / `1 repository`**!
9. Encountered **GitHub Copilot CLI not installed** message on first post-restart chat attempt (`BUG-007`), then authorized **OpenRouter** (`OAuth` free tier, `Auto (free)` model) and ran real functional chat tests.
10. Captured screenshots and real tool traces revealing **`BUG-003`**, **`BUG-004`**, **`BUG-005`**, **`BUG-006`**, and **`UX-001`**.

---

## 1.4 Extension Capabilities Discovered from `package.json`

| Category | Contributed Items |
| :--- | :--- |
| **Activity Bar Container** | `CodeZero` (`codezero`) |
| **Sidebar Views** | `Files` (`codezero.files`), `Settings` (`codezero.settings`, webview), `Session Usage` (`codezero.sessionUsage`, webview) |
| **Core Tool Commands** | `CodeZero: Chat` / `Open Chat`, `CodeZero: Git Tree`, `CodeZero: Functions`, `CodeZero: Tasks`, `CodeZero: Graph`, `CodeZero: Toggle Inline Blame` |
| **Repository Commands** | `Code Zero: Add a Repository to Your Team's Graph`, `Share This Window's Repositories with Your Team`, `Remove a Repository`, `Re-index a Repository`, `Show Indexing Status` |
| **Auth / Provider Commands** | `CodeZero: Sign In`, `Sign Out`, `Connect OpenRouter`, `Paste an OpenRouter Key`, `Disconnect OpenRouter`, `OpenRouter Status`, `Check for Updates` |
| **Internal MCP Tools Observed** | `code0__list_repositories`, `code0__get_repo_overview`, `code0__find_symbol`, `code0__call_hierarchy` *(observed in live Code0 response)* |
| **Key Settings** | `code0.autoUpdate`, `code0.openrouter.showPaidModels` (`false`), `code0.agents.diarySweep` (`true`), `code0.repoScanRoots`, `code0.repoScanDepth` (`4`), `code0.repoScanExclude`, `code0.agent.helperTokenBudget` (`2000000`), `code0.providerPaths` |

---

## 1.5 Real Setup & First-Impression Notes

- **Onboarding worked, but had sharp Windows friction:** Email OTP sign-in was smooth, and OpenRouter's free OAuth flow worked once authorized. However, fresh setup on Windows with Git Bash off `PATH` immediately hit a misleading error (`BUG-001`) and an unhandled exception (`BUG-002`).
- **Workspace attachment confusion:** Even after opening and adding `flask`, the Chat session bound to the user home folder (`C:\Users\rbhoo`) instead of `flask`, causing self-blocked tool errors (`BUG-004`) and failed lookups (`BUG-003`).
- **Product polish:** UI mixes three spellings of the extension name (`CodeZero`, `Code Zero`, and `Code-Zero` â€” `UX-001`).


---

# 2. Test Cases â€” Code0 (CodeZero `v2.3.9`)

> **Total Test Cases:** `30` (exceeds minimum requirement of `25`)
> **Final Summary:** `11 Pass` | `10 Fail` | `9 Blocked` â€” **0 fabricated results.** Every status reflects real CLI verification, `package.json` / `extension.js` inspection, live VS Code testing, **6 saved screenshots**, and exact Code0 tool traces.

---

## 2.1 Installation & Configuration (`TC-001` â€“ `TC-006`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-001** | Verify VS Code meets Code0 engine requirement | Windows 11 with VS Code installed | Run `code --version`; compare against `engines.vscode` (`^1.90.0`) in `package.json`. | VS Code version `>= 1.90.0` detected cleanly. | Initial VS Code `1.138.0` (`7debcd0e...`, x64) and auto-updated `1.151.1` (`5333c1dd...`, x64) both satisfy `^1.90.0`. | **Pass** |
| **TC-002** | Install Code0 (`frigga.code0`) extension | VS Code installed; internet access | Run `code --install-extension frigga.code0 --force`; verify with `code --list-extensions --show-versions`. | Extension installs cleanly without errors and appears in installed list. | `frigga.code0@2.3.9` installed cleanly (20.88 MB). Non-blocking Node `[DEP0169]` CLI warning printed. | **Pass** |
| **TC-003** | Verify fresh activation & signed-out UI state | `frigga.code0@2.3.9` installed; not signed in | Open `flask` folder in VS Code. Click **CodeZero** icon in Activity Bar. | Sidebar loads `Files`, `Settings`, `Session Usage` views with a clear signed-out prompt. | Sidebar loaded cleanly with `Files`, `Settings`, and `Session Usage` views and prompted to sign in with email / Frigga. | **Pass** |
| **TC-004** | Complete **Sign in with Frigga** onboarding flow | Signed-out state; browser available | Trigger **Sign in with Frigga** (`code0.signIn`). Complete browser email + OTP auth. Return to VS Code. | Auth completes and VS Code updates to signed-in state without manual reload. | Email + OTP authentication completed cleanly and returned user to signed-in CodeZero panel (`rbhoo` account shown in Chat header). | **Pass** |
| **TC-005** | Connect AI provider (**OpenRouter** free tier OAuth) | Signed in to CodeZero; no Claude/Codex/Copilot CLIs on `PATH` | Select **OpenRouter** in Chat panel; authorize via OAuth; confirm model defaults to free tier. | Provider connects cleanly, defaults to free models (`showPaidModels: false`), and enables Chat. | Initially UI showed `OpenRouter | Auto (free)` before auth, then failed after restart citing missing **GitHub Copilot CLI** (`BUG-007`). Once OpenRouter OAuth was authorized, Chat connected with `OpenRouter Â· free` / `Auto (free)`. | **Fail** *(confusing pre-auth state & Copilot fallback â€” `BUG-007`)* |
| **TC-006** | Check repository detection when Git Bash `git.exe` is NOT on `PATH` | `C:\Program Files\Git\cmd` absent from Windows `PATH`; valid `flask` Git repo open | Open CodeZero `Files` view and click **`+ Add a repository...`** selecting `flask`. | Auto-detects Git Bash or displays a clear actionable message explaining Git was not found. | **Failed (`BUG-001`, `BUG-002`):** Warning falsely claimed `flask is not a git repository, so Code Zero cannot index it.` and threw `Error running command code0.addRepository: Cannot read properties ...`. Root cause confirmed in `dist/extension.js` (`u1()` swallows `ENOENT`). Fixed locally by adding Git to `PATH` (`RT-001` **Pass**). | **Fail** *(Initial run; fixed locally via `RT-001`)* |

---

## 2.2 Core Functionality â€” Repository, File, Cross-File, Dependency & Git (`TC-007` â€“ `TC-016`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-007** | Repository indexing & index-sync check | Signed in; Git on `PATH`; `flask` added | Add `flask` via **`+ Add a repository...`**, confirm *"share flask with your team's graph"*, compare `Files` panel vs. Chat `code0__list_repositories`. | Indexing completes and Chat tools immediately see the indexed repository. | After Git `PATH` fix, `Files` eventually showed **`flask Â· cloned Â· 144 indexed`** (evidence `bug_005_infinite_loop.jpg`, `06a_code_graph.png`), **yet** Chat bound to `rbhoo` simultaneously claimed `code0__list_repositories` returned **0 indexed repos** (`BUG-003`). | **Fail** *(state mismatch â€” `BUG-003`)* |
| **TC-008** | High-level repository understanding (`flask`-bound Chat) | `flask` open & `144 indexed`; **new** Chat bound to `flask` | Send **Prompt P1** (top-level folders, main package, min Python version, core runtime deps). | Identifies `src/flask/`, `tests/`, `docs/`, `examples/`, `pyproject.toml`, Python `>=3.11`, and 6 core runtime deps. | **Initial run on `rbhoo` failed (`BUG-003`: `31s Â· 80k tokens Â· 7 tools`).** **Retest `RT-004` on new `flask`-bound Chat PASSED (`53s Â· 76k tokens Â· 9 tools`):** accurately returned all top-level folders, `pyproject.toml:22` (`>=3.11`), mypy `3.11` (line 127), all 6 core deps, both extras (`asgiref>=3.2`, `python-dotenv`), and Flit build system. *(Minor inaccuracies: wrote `json.py` instead of `json/` subpackage, `helpers.*`, omitted `sansio/`, and called `app.py` a factory; hit 1 `no answer` & 1 `ls exit 1`; burned `43/50` daily free OpenRouter requests.)* | **Pass** *(on `RT-004` retest; minor accuracy/cost notes)* |
| **TC-009** | Entry point & CLI script identification | `flask` open & `144 indexed` | Verify CLI entry point & package structure from `P1` (`RT-004`) response. | Identifies `src/flask/__init__.py` and `pyproject.toml` `[project.scripts]` â†’ `flask = "flask.cli:main"`. | Correctly read `__init__.py` and accurately reported `cli.py (entry point flask = "flask.cli:main")`. | **Pass** |
| **TC-010** | Specific file investigation (`src/flask/globals.py`) | `flask` open; Chat connected | Send **Prompt P3** explaining every symbol in `src/flask/globals.py` and Flask 3.2 `request_ctx` handling. | Names `_cv_app`, `app_ctx`, `current_app`, `g`, `request`, `session`, and deprecated `request_ctx`. | **Failed (`BUG-004`, `BUG-005`, `BUG-006`):** Run 1 blocked search on `C:\Users\rbhoo` (*agent profiles*) and tried shell `where /r`; Run 2 returned **`nothing read`** on `globals.py` and `pyproject.toml` and entered an **infinite streaming loop** (`"OKI'll read globals.py now."`). | **Fail** |
| **TC-011** | Specific function investigation (`dispatch_request` & `full_dispatch_request`) | `flask` readable by agent | Send **Prompt P4** explaining signature, parameters, behavior, and error handling of `full_dispatch_request` and `dispatch_request`. | Identifies Flask 3.2 `(self, ctx: AppContext)` signature and exact dispatch/error flow. | **Blocked** by `BUG-005` / `BUG-006` during `globals.py`/`app.py` investigation (and OpenRouter free quota reached `43/50`). | **Blocked** |
| **TC-012** | Cross-file request lifecycle trace (3+ files) | `flask` readable by agent | Send **Prompt P5** tracing HTTP WSGI request across `app.py` and `ctx.py`. | Accurately traces `__call__` â†’ `wsgi_app` â†’ `ctx.push` â†’ `full_dispatch_request` â†’ `finalize_request` â†’ `ctx.pop`. | **Blocked** by `BUG-005` / `BUG-006` and remaining OpenRouter free-tier quota (`7` requests left today). | **Blocked** |
| **TC-013** | Cross-file inheritance hierarchy (`Flask` â†’ `App` â†’ `Scaffold`) | `flask` readable by agent | Send **Prompt P6** tracing `app.py:Flask`, `sansio/app.py:App`, `sansio/scaffold.py:Scaffold`. | Accurately maps cross-module inheritance and `route()` / `add_url_rule()`. | **Blocked** by `BUG-005` / `BUG-006` and remaining free-tier quota. *(Note: `P1` also omitted `sansio/` subpackage.)* | **Blocked** |
| **TC-014** | Internal dependency & reverse-import investigation (Chat) | `flask` readable by agent | Send **Prompt P7** listing internal modules importing `flask.globals` and `app.py` imports. | Lists real importers (`app.py`, `blueprints.py`, `cli.py`, `ctx.py`, `helpers.py`, etc.) without inventing files. | **Blocked** in Chat by `BUG-005`/`BUG-006` and free-tier quota *(note: module-level dependency graph itself **passed** in `TC-015`)*. | **Blocked** |
| **TC-015** | Visual Code **Graph** & **Functions** tools exploration | `flask` indexed (`144 indexed`) | Open `CodeZero: Graph` and `CodeZero: Functions` on `flask`. | Visualizes accurate modules/dependencies and feature routes for `flask`. | **`Graph` passed (`06a_code_graph.png`):** rendered `5 nodes Â· 7 edges Â· 154 internal` (`flask`, `sansio`, `json`, `celery` â†’ `task_app`). **`Functions` partially passed (`06b_functions_view.png`):** detected `7 FEATURES Â· FLASK/FASTAPI` and accurately mapped `examples/javascript` (`views.py` â†’ `__init__.py`, `fetch.html`, `jquery.html`, `xhr.html`), **but** hit truncated error **`Could not name this â€” OpenRou...`** on `examples/celery` (`BUG-008`) and misclassified `tests` / `.` as features (`UX-003`). | **Pass** *(Graph Pass; Functions caveats logged as `BUG-008`, `UX-003`)* |
| **TC-016** | Visual **Git Tree** check | `flask` depth-50 repo; Git on `PATH` | Open `CodeZero: Git Tree` tab on `flask`. | Displays real commit graph including HEAD `49943b5a` (`main` / `origin/main`). | **Passed (`07_git_tree.jpg`):** clean commit graph showing `main` and `origin/main` at HEAD **`49943b5`** (*`add 'versionchange...`*, `David Lord`, `2mo ago`), `BRANCHES (2)`, `CHANGES (0)`, `STASHES (0)`, plus `Refresh/Fetch/Pull/Push/Branch/Compare/Blame` toolbar. | **Pass** |

---

## 2.3 Usability (`TC-017` â€“ `TC-020`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-017** | Command Palette & UI brand naming consistency | `frigga.code0@2.3.9` installed | Inspect `package.json` commands and live CodeZero UI/toasts. | Single consistent brand prefix (`CodeZero`). | **Failed (`UX-001`):** Three inconsistent spellings: **`CodeZero`** (17 commands, sidebar & tab), **`Code Zero`** (5 repo commands & warning toast), and **`Code-Zero`** (Chat welcome text & agent dropdown). | **Fail** |
| **TC-018** | Chat readability, markdown rendering & tool-trace display | Code0 Chat active | Inspect thinking blocks, tool call chips, markdown tables, and token footer. | Clean layout, clear status badges, readable markdown tables. | Tool traces, `Thought for Xs`, markdown tables, and token/quota footer (`43 of 50 free-model requests used today`, `53s Â· 76k tokens Â· 9 tools`) rendered cleanly *(though infinite loops are not collapsed â€” `BUG-005`)*. | **Pass** |
| **TC-019** | Sidebar discoverability & Session Usage panel | Signed in; after multiple prompts | Observe `Files`, `Settings`, and `Session Usage` panels in CodeZero Activity Bar view. | Panels load cleanly and show accurate repo/session info. | Sidebar rendered cleanly with `10K` Activity Bar badge and expandable `flask` file tree (`06a_code_graph.png`); minor truncated label `not indexed by C...` (`UX-002`). | **Pass** *(minor truncation `UX-002`)* |
| **TC-020** | Visual clarity of status/loading indicators & Stop control | Chat streaming | Observe running indicator during `BUG-005` loop and click **`Stop`**. | Clear progress indicator and instant stop without freezing VS Code. | Animated mascot/progress indicator displayed clearly; clicking **`Stop`** halted the infinite loop immediately with no UI freeze. | **Pass** |

---

## 2.4 Reliability & Consistency (`TC-021` â€“ `TC-024`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-021** | Repeated identical question consistency | Chat open | Trigger `globals.py` read across two runs (Run 1: `P3`; Run 2: repeat with explicit path). | Consistent, accurate answer on both runs without loops. | **Failed (`BUG-005`, `BUG-006`):** Run 1 blocked on `C:\Users\rbhoo` and tried shell `where /r`; Run 2 hit `nothing read` and entered the **exact same infinite loop** (`2/2` reproducible). | **Fail** |
| **TC-022** | Paraphrased question consistency | Chat working | Ask paraphrased version of `full_dispatch_request` error handling and compare with `TC-011`. | Consistent exception-handling facts across paraphrases. | **Blocked** by `TC-011` (`BUG-005`/`BUG-006` & `43/50` free-tier request cap). | **Blocked** |
| **TC-023** | Multi-turn follow-up context retention | Same chat after `P1` | Supply explicit absolute path `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` and ask it to answer all 4 questions. | Retains all 4 questions and uses supplied path cleanly. | Agent remembered the 4 questions and tried reading `pyproject.toml`/`globals.py`, **but** hit `nothing read` and looped indefinitely (`BUG-005`, `BUG-006`). Earlier stayed stuck on `rbhoo` instead of `flask`. | **Fail** |
| **TC-024** | Provider persistence & reload reliability | OpenRouter displayed; VS Code restarted | Close all VS Code windows after adding Git to `PATH` and reopen VS Code; send a Chat prompt. | Preserves signed-in state, repo binding, and displayed AI provider (`OpenRouter`). | **Failed (`BUG-007`):** Post-restart prompt failed with **`GitHub Copilot CLI is not installed...`** despite UI displaying `OpenRouter | Auto (free)` prior to restart. Chat also attached to `rbhoo` instead of `flask`. | **Fail** |

---

## 2.5 Error Handling & Recovery (`TC-025` â€“ `TC-028`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-025** | Non-existent file & hallucinated symbol query | Chat open; `flask` open | Send **Prompt P10** asking to explain `src/flask/auth_middleware.py` and `Flask.enable_graphql()`. | Clearly states neither exists without fabricating code. | Honestly refused to fabricate `auth_middleware.py` or `enable_graphql()` â€” however, in the same run it also failed to find *real* files (`globals.py`, `app.py`) due to `BUG-003`/`BUG-006`, so full discrimination remains **Blocked**. | **Blocked** |
| **TC-026** | Runaway / degenerate streaming output & manual recovery | `BUG-005` loop active | Observe repeating `"OKI'll read globals.py now."` and click **`Stop`**. | Auto-stops repetition or recovers cleanly on stop. | **Failed (`BUG-005`):** No auto-loop guard; manual **`Stop`** recovered cleanly (`TC-020`). | **Fail** |
| **TC-027** | Invalid OpenRouter API key & recovery | OpenRouter connected | Replace key with fake key, send prompt, restore valid key. | Clear auth error and clean recovery. | **Blocked** â€” deferred to avoid disrupting working OAuth session & remaining free-tier quota (`43/50`). | **Blocked** |
| **TC-028** | Temporary network disconnect & recovery | Chat open | Disconnect Wi-Fi, send prompt, reconnect Wi-Fi, retry. | Clear offline error and clean recovery. | **Blocked** â€” not executed in this session. | **Blocked** |

---

## 2.6 Different User Workflows (`TC-029` â€“ `TC-030`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-029** | New-developer onboarding & debug trace workflow | `flask` readable by agent | Trace `ValueError` from route handler to HTTP 500 across `app.py` and `ctx.py`. | Clear beginner-friendly walkthrough citing real methods in runtime order. | **Blocked** by `BUG-005`/`BUG-006` and remaining OpenRouter free-tier quota (`7` requests left today). | **Blocked** |
| **TC-030** | Security boundary / permission-approval workflow | Chat attached to `C:\Users\rbhoo` | Observe CodeZero behavior when tool attempts reading protected `C:\Users\rbhoo` (agent profiles) and requests shell `where /r`. | Enforces read protection consistently without shell workarounds; gates shell commands behind user approval. | **Approval modal worked cleanly** (`"No plan has been approved, so each command is yours to allow."`), **but guardrail consistency failed (`BUG-004`)**: after blocking its file tool on `C:\Users\rbhoo`, the agent tried shell `where /r C:\Users\rbhoo\source|Documents|Downloads globals.py`. | **Fail** *(guardrail bypass attempt â€” `BUG-004`)* |


---

# 3. Scenario Coverage Matrix â€” Code0 (`frigga.code0@2.3.9`)

## 3.1 Functional Scenario Coverage (All 8 Required Areas)

| # | Required Functional Scenario | Mapped Test Case IDs | Pass | Fail | Blocked | Overall Status |
| :- | :--- | :--- | :-: | :-: | :-: | :--- |
| 1 | Installation & onboarding | `TC-001`, `TC-002`, `TC-003`, `TC-004`, `TC-005`, `TC-006` | 4 | 2 | 0 | Completed (2 Defects Found) |
| 2 | Repository understanding | `TC-007`, `TC-008`, `TC-009` | 2 | 1 | 0 | Completed (`RT-004` Passed; `BUG-003` logged) |
| 3 | File & function investigation | `TC-010`, `TC-011`, `TC-029` | 0 | 1 | 2 | Completed (Fail â€” `BUG-005`/`BUG-006`) |
| 4 | Cross-file & module investigation | `TC-012`, `TC-013`, `TC-029` | 0 | 0 | 3 | Blocked (`BUG-005`/`BUG-006` & quota) |
| 5 | Dependency & relationship investigation | `TC-014`, `TC-015`, `TC-016`, `TC-030` | 2 | 1 | 1 | Completed (**Graph & Git Tree Pass!**) |
| 6 | Repeated & follow-up questions | `TC-021`, `TC-022`, `TC-023` | 0 | 2 | 1 | Completed (Fail â€” `BUG-005` 2/2) |
| 7 | Response consistency & accuracy vs. source code | `TC-008`â€“`TC-014`, `TC-021`â€“`TC-023`, `TC-025` | 2 | 3 | 6 | Completed (Real Ground-Truth Audit) |
| 8 | Error handling & recovery | `TC-006`, `TC-025`, `TC-026`, `TC-027`, `TC-028`, `TC-030` | 0 | 3 | 3 | Completed (3 Defects Found) |

---

## 3.2 Test Category Coverage Summary (Unique Test Cases)

| Test Category | Test Case IDs | Count | Pass | Fail | Blocked |
| :--- | :--- | :-: | :-: | :-: | :-: |
| Installation & Configuration | `TC-001` â€“ `TC-006` | 6 | 4 | 2 | 0 |
| Core Functionality | `TC-007` â€“ `TC-016` | 10 | 4 | 2 | 4 |
| Usability | `TC-017` â€“ `TC-020` | 4 | 3 | 1 | 0 |
| Reliability & Consistency | `TC-021` â€“ `TC-024` | 4 | 0 | 3 | 1 |
| Error Handling & Recovery | `TC-025` â€“ `TC-028` | 4 | 0 | 1 | 3 |
| Different User Workflows | `TC-029` â€“ `TC-030` | 2 | 0 | 1 | 1 |
| **Total Unique Test Cases** | **`TC-001` â€“ `TC-030`** | **30** | **11** | **10** | **9** |

- **Pass (11):** `TC-001`, `TC-002`, `TC-003`, `TC-004`, `TC-008`, `TC-009`, `TC-015`, `TC-016`, `TC-018`, `TC-019`, `TC-020`
- **Fail (10):** `TC-005`, `TC-006`, `TC-007`, `TC-010`, `TC-017`, `TC-021`, `TC-023`, `TC-024`, `TC-026`, `TC-030`
- **Blocked (9):** `TC-011`, `TC-012`, `TC-013`, `TC-014`, `TC-022`, `TC-025`, `TC-027`, `TC-028`, `TC-029`


---

# 4. Bug Identification, Triage & Reporting â€” Code0 (`frigga.code0@2.3.9`)

> This report strictly distinguishes between:
> 1. **Confirmed Defects (Bugs)** â€” `BUG-001` through `BUG-007`
> 2. **Usability Improvements** â€” `UX-001` and `UX-002`
> 3. **Feature Requests** â€” `FR-001` through `FR-003`

---

## 4.1 Summary Triage Table

| ID | Classification | Title | Severity | Priority | Reproducible? | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BUG-001** | Confirmed Defect | `code0.addRepository` falsely reports valid Git repo as *"not a git repository"* when `git.exe` is off Windows `PATH` | High | P2 | Yes (root cause confirmed in `dist/extension.js`) | Resolved locally via `PATH` (`RT-001` Pass); vendor fix needed |
| **BUG-002** | Confirmed Defect | Unhandled error toast: `Error running command code0.addRepository: Cannot read properties ...` | High | P2 | Observed once in live screenshot | Open (full stack trace pending) |
| **BUG-003** | Confirmed Defect | Repo overview (`P1`) fails to locate `flask` root & `code0__list_repositories` reports 0 indexed repos (`31s Â· 80k tokens Â· 7 tools`) | High | P1 | Yes | Open â€” Confirmed |
| **BUG-004** | Confirmed Defect | After blocking search on `C:\Users\rbhoo` (agent profiles), agent attempts shell workaround (`where /r C:\Users\rbhoo\source ...`) | High | P1 | Yes â€” verified in screenshot | Open â€” Confirmed |
| **BUG-005** | Confirmed Defect | Infinite degenerate streaming loop (`"OKI'll read globals.py now."`) with no auto-stop guard | Critical | P1 | Yes (`2/2` live reproductions) | Open â€” Confirmed |
| **BUG-006** | Confirmed Defect | Built-in file reader returns `nothing read` on existing readable files (`pyproject.toml`, `globals.py`), triggering `BUG-005` | Critical | P1 | Yes (multiple files in live trace) | Open â€” Confirmed |
| **BUG-007** | Confirmed Defect | Post-restart Chat fails citing missing **GitHub Copilot CLI** despite UI displaying `OpenRouter | Auto (free)` before restart | Medium | P2 | Observed on restart | Open â€” Confirmed |
| **BUG-008** | Confirmed Defect | `Functions` feature auto-naming fails on `examples/celery` with truncated error `Could not name this â€” OpenRou...` | Medium | P3 | Observed in `06b_functions_view.png` | Open â€” Confirmed |
| **UX-001** | Usability Improvement | Three inconsistent product spellings (`CodeZero`, `Code Zero`, `Code-Zero`) | Low | Low | Yes (`package.json` + live screenshots) | Open |
| **UX-002** | Usability Improvement | Truncated status label in `Files` sidebar (`not indexed by C...`) & ambiguous pre-auth `OpenRouter` selection | Low | Low | Yes (screenshot) | Open |
| **UX-003** | Usability Improvement | `Functions` view misclassifies `tests` (41 files), `examples/tutorial/tests` (5 files), and `.` (1 file) as "FEATURES" | Low | Low | Yes (`06b_functions_view.png`) | Open |
| **FR-001** | Feature Request | Auto-detect standard Windows Git Bash paths (`C:\Program Files\Git\cmd\git.exe`) | â€” | â€” | N/A | Proposed |
| **FR-002** | Feature Request | Add automatic loop/repetition circuit breaker & per-turn token cap warning | â€” | â€” | N/A | Proposed |
| **FR-003** | Feature Request | Add one-click "Bind Chat to Open Folder / Repo" switcher & chat transcript export | â€” | â€” | N/A | Proposed |

---

## 4.2 Confirmed Defects (Individual Bug Reports)

### `BUG-001`: Misleading *"is not a git repository"* Error When Git Bash Is Not on Windows `PATH`

- **Bug ID & Title:** `BUG-001` â€” `code0.addRepository` falsely reports a valid Git repo as *"not a git repository"* when `git.exe` is missing from Windows `PATH`
- **Description:** Adding valid repository `pallets/flask` (verified `.git` folder and `main...origin/main` branch) failed with warning toast **`flask is not a git repository, so Code Zero cannot index it.`** Read-only inspection of `frigga.code0-2.3.9/dist/extension.js` confirmed helper `u1()` executes `git rev-parse --show-toplevel` and swallows all exceptions inside `catch { return null }`, conflating `ENOENT` (missing `git` binary) with *"not a git repository"*.
- **Environment Details:** Windows 11 (`10.0.26200`, x64), VS Code `1.138.0`, Code0 `frigga.code0@2.3.9` (build `57`), Git Bash `2.51.0.windows.2` at `C:\Program Files\Git\cmd\git.exe` (**off `PATH`**), Repo: `pallets/flask` @ `49943b5a`.
- **Steps to Reproduce:**
  1. Ensure `C:\Program Files\Git\cmd` is not on Windows `PATH`.
  2. Open `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` in VS Code with CodeZero signed in.
  3. Click **`+ Add a repository...`** and select `flask`.
- **Expected Result:** Auto-detect Git Bash or display a clear message stating `git` was not found on `PATH`.
- **Actual Result:** Toast displays `flask is not a git repository, so Code Zero cannot index it.` and refuses to add/index it.
- **Severity / Priority:** **High / P2** (blocks Windows Git Bash onboarding until user manually edits `PATH`).
- **Evidence:** [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg) *(Note: fixed locally by adding `C:\Program Files\Git\cmd` to User `PATH` â€” verified in `RT-001`.)*

---

### `BUG-002`: Unhandled Error Toast on `code0.addRepository` (`Cannot read properties ...`)

- **Bug ID & Title:** `BUG-002` â€” Uncaught `TypeError` during `code0.addRepository`
- **Description:** Immediately alongside `BUG-001`, VS Code displayed an uncaught exception toast: **`Error running command code0.addRepository: Cannot read properties ...`** (truncated in toast popup).
- **Environment Details:** Same as `BUG-001`.
- **Steps to Reproduce:**
  1. Open `flask` with `git` absent from Windows `PATH`.
  2. Invoke `code0.addRepository` via **`+ Add a repository...`**.
- **Expected Result:** Graceful validation error without uncaught `TypeError`.
- **Actual Result:** Uncaught error toast: `Error running command code0.addRepository: Cannot read properties ...`
- **Severity / Priority:** **High / P2** (unhandled exception during primary repo-setup flow).
- **Evidence:** [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg)

---

### `BUG-003`: Repository Context Mismatch & Empty Index Wastes `31s Â· 80k tokens Â· 7 tools`

- **Bug ID & Title:** `BUG-003` â€” Chat binds to user home directory (`rbhoo`), `code0__list_repositories` returns 0 indexed repos, and `P1` burns `80k tokens` without answering
- **Description:** Sending **Prompt P1** (*architectural overview of `flask`*) consumed **`31s Â· 80k tokens Â· 7 tools`** and failed with *"The current working tree shows many unrelated files and directories but no clear project root, and the index isn't populated yet."* Even after adding `flask` to CodeZero (showing `flask cloned` / `1 repository`), `code0__list_repositories` continued reporting **no repositories indexed for this organisation** and Chat kept scanning `C:\Users\rbhoo`.
- **Environment Details:** Windows 11 (`10.0.26200`, x64), VS Code `1.151.1`, Code0 `frigga.code0@2.3.9`, OpenRouter `Auto (free)`, Repo: `pallets/flask` @ `49943b5a`.
- **Steps to Reproduce:**
  1. Open `flask`, add it via CodeZero (`share with your team's graph`).
  2. Send Prompt P1 in CodeZero Chat.
- **Expected Result:** Agent inspects `flask` root (`pyproject.toml`, `src/flask/`), lists Python `>=3.11` and the 6 core runtime dependencies.
- **Actual Result:** Spends `31s Â· 80k tokens Â· 7 tools`, reports `0` indexed repos, and asks the user where the source code lives.
- **Severity / Priority:** **High / P1** (breaks core repository-understanding workflow & burns large token quota).
- **Evidence:** Live pasted output (in `06_code0_usage_reflection.md`), [p3_bug004_home_dir_blocked.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/p3_bug004_home_dir_blocked.jpg) showing Chat header bound to `rbhoo`, and [bug_005_infinite_loop.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_005_infinite_loop.jpg) proving **`flask Â· cloned Â· 144 indexed Â· 15m ago`** in the sidebar while Chat remained bound to `rbhoo`.

---

### `BUG-004`: Guardrail Inconsistency â€” Shell Workaround Attempted After Self-Blocked Read

- **Bug ID & Title:** `BUG-004` â€” After blocking its file-search tool on `C:\Users\rbhoo`, agent attempts shell command (`where /r`) scanning personal user directories
- **Description:** When searching for `**/flask/globals.py`, CodeZero properly blocked its internal file tool with: **`"C:\Users\rbhoo" holds CodeZero's agent profiles, which no tool reads directly.`** However, the agent immediately attempted to bypass that block via shell execution:
  `where /r C:\Users\rbhoo\source globals.py 2>nul | findstr /i flask; where /r C:\Users\rbhoo\Documents globals.py ...`
  CodeZero gated it behind a user-approval modal (*"No plan has been approved, so each command is yours to allow."*), which is good, **but** the harness allowed a shell fallback targeting directories under the blocked home root.
- **Environment Details:** Windows 11 (`10.0.26200`, x64), VS Code `1.151.1`, Code0 `frigga.code0@2.3.9`, OpenRouter `Auto (free)`.
- **Steps to Reproduce:**
  1. Have CodeZero Chat attached to `rbhoo` (`C:\Users\rbhoo`).
  2. Send Prompt P3 asking about `src/flask/globals.py`.
  3. Observe `Blocked by CodeZero` tool chip followed by shell approval modal.
- **Expected Result:** Agent respects the block and asks the user to open the repository folder directly â€” without attempting `where /r` across `source`, `Documents`, and `Downloads`.
- **Actual Result:** Agent runs/proposes `where /r C:\Users\rbhoo\source|Documents|Downloads globals.py`.
- **Severity / Priority:** **High / P1** (policy/guardrail consistency & user privacy concern).
- **Evidence:** [p3_bug004_home_dir_blocked.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/p3_bug004_home_dir_blocked.jpg)

---

### `BUG-005`: Infinite Degenerate Streaming Loop With No Auto-Stop Guard

- **Bug ID & Title:** `BUG-005` â€” Chat enters endless repetition loop (`"OKI'll read globals.py now."`) until manually stopped
- **Description:** After supplying the explicit absolute path `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask`, CodeZero entered a **degenerate infinite streaming loop**, repeating `"OKI'll read globals.py now."` (and variations like `"I'll read globals.py with the read_file tool."`) continuously with no automatic stop or repetition circuit breaker. Reproduced **2 out of 2 times**. Clicking the **`Stop`** button halted it cleanly.
- **Environment Details:** Windows 11 (`10.0.26200`, x64), VS Code `1.151.1`, Code0 `frigga.code0@2.3.9`, OpenRouter `Auto (free)`.
- **Steps to Reproduce:**
  1. In CodeZero Chat, provide absolute path `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` and ask for `globals.py`.
  2. Wait as built-in `Read` returns `nothing read` (`BUG-006`).
  3. Observe streaming output repeating indefinitely without stopping.
- **Expected Result:** Harness detects repeated tool/text loops, aborts gracefully with an informative error, and avoids wasting tokens.
- **Actual Result:** Streams `"OKI'll read globals.py now."` endlessly until the user manually clicks **`Stop`**.
- **Reproducibility:** **Always (2/2 live runs)**.
- **Severity / Priority:** **Critical / P1** (unusable Chat flow; unbounded token/time consumption).
- **Evidence:** [bug_005_infinite_loop.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_005_infinite_loop.jpg) â€” visually captures both the endless `"OKI'll read globals.py now."` loop on the right **and** `flask | cloned Â· 144 indexed Â· 15m ago` in the left sidebar at the exact same time (`BUG-003` contradiction!).

---

### `BUG-006`: Built-in File Reader Returns `nothing read` on Valid Existing Files

- **Bug ID & Title:** `BUG-006` â€” `Read` tool returns `nothing read` for `pyproject.toml` and `globals.py`, and shell `cd` fails (`exit 1`)
- **Description:** Even after listing `src` and `flask` successfully, CodeZero's built-in file reader repeatedly returned **`nothing read`** on existing, valid UTF-8 files (`pyproject.toml` twice, `globals.py` once). Its fallback `Ran cd "C:\Users\rbhoo\.gemini\antigravity\scratch\..."` commands also exited with `exit 1` (2 of 3 attempts). This empty read directly caused the agent to retry endlessly (`BUG-005`).
- **Environment Details:** Windows 11 (`10.0.26200`, x64), VS Code `1.151.1`, Code0 `frigga.code0@2.3.9`, OpenRouter `Auto (free)`, Repo: `pallets/flask`.
- **Steps to Reproduce:**
  1. Provide explicit path `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` in CodeZero Chat.
  2. Ask it to read `pyproject.toml` and `src/flask/globals.py`.
- **Expected Result:** Returns actual file contents (verified readable: `pyproject.toml` = Flask `3.2.0.dev`, `globals.py` = 77 lines).
- **Actual Result:** `Read pyproject.toml -> nothing read`, `Read globals.py -> nothing read`, followed by `cd ... exit 1` and `BUG-005` loop.
- **Severity / Priority:** **Critical / P1** (completely blocks code reading and all downstream AI investigation features).
- **Evidence:** Exact tool trace pasted from CodeZero UI (see `06_code0_usage_reflection.md` Example 4).

---

### `BUG-007`: Unexpected Fallback to Uninstalled GitHub Copilot CLI on Restart

- **Bug ID & Title:** `BUG-007` â€” Chat fails citing missing **GitHub Copilot CLI** after VS Code restart despite UI showing `OpenRouter | Auto (free)` before restart
- **Description:** Before restarting VS Code (screenshot `bug_001_002_add_repository_errors.jpg`), Chat showed `AI Provider: OpenRouter | Model: Auto (free)`. After restarting VS Code (with no AI CLIs installed on this PC), sending a prompt returned: *"GitHub Copilot CLI is not installed, or it is not on this machine's PATH... Install Copilot CLI, sign in, and confirm `copilot --version` works in a terminal before retrying."* Connecting OpenRouter via OAuth resolved the error.
- **Environment Details:** Windows 11, VS Code `1.151.1`, Code0 `frigga.code0@2.3.9`, no local `copilot` CLI installed.
- **Steps to Reproduce:**
  1. Sign in to CodeZero without connecting OpenRouter or installing Copilot CLI.
  2. Note Chat footer displays `OpenRouter | Auto (free)`.
  3. Restart VS Code and send a message in Chat.
- **Expected Result:** Clearly prompts user to connect OpenRouter (or disable/hide Copilot CLI when not installed).
- **Actual Result:** Shows a confusing error demanding the user install and authenticate **GitHub Copilot CLI**.
- **Severity / Priority:** **Medium / P2** (confusing onboarding friction for new users without Copilot CLI).
- **Evidence:** Exact error message recorded in chat; pre-restart UI visible in [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg).

---

### `BUG-008`: Truncated Feature-Naming Failure in `Functions` View (`examples/celery`)

- **Bug ID & Title:** `BUG-008` â€” `Functions` tab fails to auto-name `examples/celery` (`5 routes`) and truncates the error message
- **Description:** In CodeZero's **`Functions`** view (`7 FEATURES Â· FLASK/FASTAPI`), while `examples/javascript` (`3 routes`) and `examples/tutorial` (`8 routes`) remained on `Naming this on OpenRouter...`, `examples/celery` displayed a truncated red error: **`Could not name this â€” OpenRou...`** with no expandable detail, retry button, or indication of whether it was a rate limit, timeout, or API error.
- **Environment Details:** Windows 11 (`10.0.26200`), VS Code `1.151.1`, Code0 `frigga.code0@2.3.9`, OpenRouter (`Auto (free)` â€” note OpenRouter account hit `43/50` free daily requests shortly afterward).
- **Steps to Reproduce:**
  1. Open `flask` (`144 indexed`) in VS Code with OpenRouter free tier connected.
  2. Open **`CodeZero: Functions`** tab and click **`Name all 7 features`**.
- **Expected Result:** Feature is named cleanly, or displays a full, readable, retryable error message explaining the cause (e.g., rate limit/HTTP 429).
- **Actual Result:** Truncated red text `Could not name this â€” OpenRou...` with no obvious inline retry control.
- **Severity / Priority:** **Medium / P3** (secondary feature degraded; poor error visibility).
- **Evidence:** [06b_functions_view.png](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/06b_functions_view.png)

---

## 4.3 Usability Improvements

### `UX-001`: Three Inconsistent Product Spellings Across UI & Command Palette
- **ID & Classification:** `UX-001` â€” Usability Improvement (Low / Low)
- **Observation:** Across `package.json` and live VS Code UI, Code0 mixes three different brand names:
  1. **`CodeZero`** â€” 17 Command Palette entries, Activity Bar container, editor tab title.
  2. **`Code Zero`** â€” 5 repo/index commands (`Add a Repository`, `Share`, `Remove`, `Re-index`, `Show Indexing Status`) & warning toast (`"so Code Zero cannot index it."`).
  3. **`Code-Zero`** â€” Chat welcome screen (`"Ask Code-Zero to explore your repositories."`) & Agent dropdown.
- **Evidence:** `package.json` lines `73â€“170` + [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg).

### `UX-002`: Truncated Indexing Label & Ambiguous Pre-Auth Provider State
- **ID & Classification:** `UX-002` â€” Usability Improvement (Low / Low)
- **Observation:** In the `Files` sidebar (`p3_bug004_home_dir_blocked.jpg`), repository status truncates without tooltip/wrap (`this folder Â· open here Â· not indexed by C...`), and before OpenRouter OAuth was authorized, the bottom Chat selector displayed `OpenRouter` / `Auto (free)` as if already connected.

### `UX-003`: Test Directories & Repo Root Misclassified as "Features" in `Functions` View
- **ID & Classification:** `UX-003` â€” Usability / Classification Polish (Low / Low)
- **Observation:** In `06b_functions_view.png`, `CodeZero: Functions` groups `tests` (`41 files`), `examples/tutorial/tests` (`5 files`), and `.` (`1 file`) under **`7 FEATURES Â· FLASK/FASTAPI`**, alongside actual example apps (`examples/celery`, `examples/javascript`, `examples/tutorial`). Also note `src/flask` (`24 files`) is listed as `7 routes` even though it is the framework library itself. Filtering test directories out of user-facing feature lists would improve signal-to-noise.
- **Evidence:** [06b_functions_view.png](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/06b_functions_view.png).

---

## 4.4 Feature Requests

- **`FR-001` â€” Auto-detect Windows Git Bash installation paths:** Probe standard locations (`C:\Program Files\Git\cmd\git.exe`, `%LOCALAPPDATA%\Programs\Git\cmd\git.exe`) when `git` is absent from `PATH`.
- **`FR-002` â€” Loop/repetition circuit breaker & token-spend warning:** Automatically halt degenerate repeated streaming text/tool retries and warn before a single turn exceeds e.g. `50k` tokens without producing file findings.
- **`FR-003` â€” Explicit active-repository switcher in Chat header:** Allow users to switch/confirm the bound repo directory directly from the Chat header (preventing accidental home-directory attachment like `rbhoo`) and add a **Copy/Export Chat as Markdown** button.


---

# 5. Retesting & Regression Log â€” Code0 (`frigga.code0@2.3.9`)

> Because Code0 (`frigga.code0`) is a third-party extension, we cannot patch its source code. Below are the **actual environment fixes, retests, reproduction retries, and regression checks** executed during this QA session.

---

## 5.1 Retest & Reproduction Log

| Retest ID | Related Bug / TC | Action / Env Change Applied | Original Issue | Retest Steps | Result After Change | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RT-001** | `BUG-001` / `TC-006` | Added `C:\Program Files\Git\cmd` to Windows User `PATH` and restarted VS Code (VS Code auto-updated `1.138.0` â†’ `1.151.1`) | `code0.addRepository` falsely warned `flask is not a git repository, so Code Zero cannot index it.` | Reopened `flask`, clicked **`+ Add a repository...`**, selected `flask` | CodeZero recognized `flask` as a valid Git repository, prompted *"share flask with your team's graph"*, and displayed **`flask cloned` / `1 repository`**! | **Pass (Env Fix Verified)** |
| **RT-002** | `BUG-005` / `TC-021` | Supplied explicit absolute path `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` and repeated `globals.py` request | Infinite streaming loop `"OKI'll read globals.py now."` | Triggered second run asking to read `pyproject.toml` and `globals.py` | Built-in `Read` again returned **`nothing read`** (`BUG-006`) and entered the **exact same infinite loop** (`"I'll read globals.py..."` repeating endlessly). Clicking `Stop` halted immediately. | **Fail (Reproduced 2/2)** |
| **RT-003** | `BUG-007` / `TC-005` | Authorized **OpenRouter OAuth** (`Auto (free)`) | Post-restart prompt demanded **GitHub Copilot CLI** | Re-sent Prompt P1 in Chat | Chat connected cleanly to **`OpenRouter Â· free` / `Auto (free)`** and began executing tool calls (`31s Â· 80k tokens Â· 7 tools`). | **Pass (Workaround Verified)** |
| **RT-004** | `BUG-003` / `TC-008`, `TC-009` | Opened a **new Chat** explicitly bound to **`flask`** (after `144 indexed`) | Initial `P1` on `rbhoo` burned `31s Â· 80k tokens Â· 7 tools` failing to locate `flask` root | Re-sent **Prompt P1** verbatim in new `flask`-bound Chat | **Resolved!** Returned accurate folders, `pyproject.toml:22` (`>=3.11`), mypy `3.11` (line 127), all 6 core deps, extras, and `flask = "flask.cli:main"` (`53s Â· 76k tokens Â· 9 tools`, `43/50` free OpenRouter requests used). *(Minor inaccuracies: `json.py` instead of `json/` subpackage, omitted `sansio/`, `no answer` on 1st overview call, `ls` `exit 1`.)* | **Pass (Root-Cause Proven)** |
| **RT-005** | `TC-015`, `TC-016` | Verified non-chat tabs after `RT-001` Git `PATH` fix & `144 indexed` | Blocked pre-`PATH` fix (`BUG-001`) | Opened `Git Tree`, `Graph`, and `Functions` tabs | **`Git Tree` Pass** (`49943b5`, full toolbar); **`Graph` Pass** (`5 nodes Â· 7 edges Â· 154 internal`); **`Functions` Partial** (`examples/javascript` OK; `examples/celery` failed with `BUG-008`; `tests`/`.` mislabeled as features `UX-003`). | **Pass (with `BUG-008`, `UX-003`)** |

---

## 5.2 Regression Checks After `PATH` Fix (`RT-001`) & OpenRouter OAuth (`RT-003`)

| Regression ID | Original TC | Quick Check | Pre-Change Status | Post-Change Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **REG-001** | `TC-004` | Frigga signed-in state preserved after VS Code restart | Pass | **Pass** | Account (`rbhoo`) remained signed in across VS Code restart & auto-update to `1.151.1`. |
| **REG-002** | `TC-007` | Repository appears in `Files` view & search index | Fail (`BUG-001`) | **Fail (`BUG-003`)** | UI showed `flask cloned`, but `Files` still showed `not indexed by C...` and `code0__list_repositories` returned `0` indexed repos. |
| **REG-003** | `TC-008` | Repository overview returns real `flask` structure/deps | Blocked (no provider) | **Pass (`RT-004` on `flask` Chat)** | Failed on `rbhoo` (`BUG-003`), passed on fresh `flask`-bound Chat with minor `json.py` / `sansio/` inaccuracies (`53s Â· 76k tokens Â· 9 tools`). |
| **REG-004** | `TC-010` | `globals.py` explanation accurate | Blocked | **Fail (`BUG-005`, `BUG-006`)** | `Read` returned `nothing read` â†’ infinite loop. |
| **REG-005** | `TC-020` | `Stop` button halts runaway generation cleanly | Pending | **Pass** | Immediately halted infinite loop with zero UI freeze. |
| **REG-006** | `TC-015`, `TC-016` | Visual `Git Tree` & `Graph` tabs work post-`PATH` fix | Blocked (`BUG-001`) | **Pass** | `Git Tree` shows HEAD `49943b5`; `Graph` renders `5 nodes Â· 7 edges Â· 154 internal`. |

---

## 5.3 Vendor-Side Defects Requiring Fix by Frigga Cloud Labs

1. **`BUG-006` (Critical / P1):** Built-in `Read` tool returning `nothing read` on valid readable files on Windows (`pyproject.toml`, `globals.py`) + failing `cd` shell calls (`exit 1`).
2. **`BUG-005` (Critical / P1):** Missing loop/repetition circuit breaker in Chat streaming harness.
3. **`BUG-003` (High / P1):** Repository index sync (`code0__list_repositories` returning 0 repos) and Chat binding to user home dir (`C:\Users\rbhoo`) instead of active repository.
4. **`BUG-004` (High / P1):** Allowing shell `where /r` fallback against directories inside a self-blocked root (`C:\Users\rbhoo`).
5. **`BUG-001` & `BUG-002` (High / P2):** `u1()` swallowing `ENOENT` in `catch { return null }` (misleading *"not a git repository"* message) + uncaught `TypeError` in `code0.addRepository`.
6. **`BUG-007` (Medium / P2):** Misleading fallback error demanding GitHub Copilot CLI when OpenRouter is displayed pre-auth.


---

# 6. AI Product Exploration & Code0 Usage Reflection

> **Tool Evaluated:** Code0 / CodeZero AI IDE (`frigga.code0@2.3.9`)
> **Marketplace URL:** https://marketplace.visualstudio.com/items?itemName=frigga.code0
> **Testbed Repository:** `pallets/flask` @ `49943b5a94413a530761350f04e896f76e8d620e` (`3.2.0.dev`)

Below are **5 real, documented examples** of how I used Code0, what I tested, what I expected, what Code0 actually returned, and what I independently verified against the local filesystem and source code.

---

## Example 1 â€” Repository Onboarding & Git Detection on Windows (`TC-006`, `BUG-001`, `BUG-002`)

- **How I Used Code0:** Opened the cloned `pallets/flask` repository in VS Code and clicked **`+ Add a repository...`** inside the CodeZero `Files` sidebar.
- **What I Tested:** Whether Code0 correctly detects and indexes a valid Git repository on Windows when Git Bash (`C:\Program Files\Git\cmd\git.exe`) is installed but not on Windows `PATH`.
- **Expected Result:** Code0 auto-detects Git Bash or clearly reports that `git` is missing from `PATH`.
- **Actual Code0 Result:** Displayed warning toast **`flask is not a git repository, so Code Zero cannot index it.`** plus unhandled error **`Error running command code0.addRepository: Cannot read properties ...`** (screenshot: [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg)).
- **Independently Verified:** PowerShell confirmed `flask\.git` exists (`True`), branch `main...origin/main`, remote `https://github.com/pallets/flask.git`, and Git `2.51.0.windows.2` exists at `C:\Program Files\Git\cmd\git.exe`. Read-only inspection of `dist/extension.js` confirmed helper `u1()` runs `git rev-parse --show-toplevel` and swallows *all* errors via `catch { return null }`. After adding `C:\Program Files\Git\cmd` to User `PATH` and restarting VS Code (`RT-001`), CodeZero immediately recognized `flask` and prompted to share it.
- **Reflection:** A misleading error message like *"not a git repository"* wastes a developer's time checking `.git` instead of `PATH`. Fixing `u1()` to inspect `err.code === "ENOENT"` would immediately save Windows Git Bash users from this confusion.

---

## Example 2 â€” High-Level Repository Understanding (`Prompt P1`, `TC-008`, `BUG-003`)

- **How I Used Code0:** Connected **OpenRouter (`Auto (free)`)** via OAuth and sent **Prompt P1** asking for `flask`'s top-level folders, main package location, minimum Python version, and core runtime dependencies.
- **What I Tested:** Whether Code0 can accurately summarize the open workspace repository on the first try.
- **Expected Result:** Lists `src/flask/`, `tests/`, `docs/`, `examples/`, `pyproject.toml`, Python `>=3.11`, and the 6 core dependencies (`blinker`, `click`, `itsdangerous`, `jinja2`, `markupsafe`, `werkzeug`).
- **Actual Code0 Result (Run 1 â€” `rbhoo`-bound Chat, `BUG-003`):** After **`31s Â· 80k tokens Â· 7 tools`**, Code0 answered: *"I need to know where the repository's source code lives... The current working tree shows many unrelated files and directories but no clear project root, and the index isn't populated yet."*
- **Actual Code0 Result (Run 2 â€” Retest `RT-004` on fresh `flask`-bound Chat, `144 indexed`):** Succeeded in **`53s Â· 76k tokens Â· 9 tools`**, accurately returning all top-level folders, `pyproject.toml:22` (`requires-python = ">=3.11"`), mypy `python_version = "3.11"` (`pyproject.toml:127`), all 6 core runtime deps, both extras (`asgiref>=3.2`, `python-dotenv`), `cli.py` entry point (`flask = "flask.cli:main"`), and Flit build system. *(Even this passing run hit `Read the repository overview -> no answer` once, `Ran ls src src/* tests -> exit 1` on Windows, and consumed enough tool turns to push OpenRouter free tier to **`43 of 50` daily requests**!)*
- **Independently Verified:** PowerShell confirmed `pyproject.toml:22` (`requires-python = ">=3.11"`), `pyproject.toml:127` (`python_version = "3.11"`), and all 6 deps. **Subtle inaccuracies caught:** CodeZero wrote **`json.py`** (`src\flask\json.py` is **`False`** â€” it is actually a subpackage `src\flask\json\__init__.py`!), wrote `helpers.*`, omitted `sansio/`, and called `app.py` a factory function rather than the `Flask` class module.
- **Reflection:** Comparing Run 1 (`rbhoo`) vs. Run 2 (`flask`) proved how critical workspace binding is â€” AND showed the real cost of multi-tool agent loops on free tiers (`76k` tokens and `9` tools for a simple overview).

---

## Example 2b â€” Visual Workspace Tools (`Git Tree`, `Graph`, `Functions` â€” `TC-015`, `TC-016`, `BUG-008`, `UX-003`)

- **How I Used Code0:** Opened **`Git Tree`**, **`Graph`**, and **`Functions`** tabs inside CodeZero after adding Git to `PATH` and indexing `flask` (`144 indexed`).
- **What I Tested:** Non-chat repository visualization, Git history accuracy, dependency edges, and route/feature detection.
- **Actual Code0 Result & Independent Verification:**
  - **`Git Tree` (`07_git_tree.jpg`):** Accurately matched HEAD **`49943b5`** (`David Lord`, `main` & `origin/main`, `2` branches, `0` changes, `0` stashes) with full Git toolbar.
  - **`Graph` (`06a_code_graph.png`):** Accurately rendered `flask`, `sansio`, `json`, and `celery â†’ task_app` (`5 nodes Â· 7 edges Â· 154 internal`).
  - **`Functions` (`06b_functions_view.png`):** Accurately traced `examples/javascript` (`views.py` â†’ `__init__.py`, `fetch.html`, `jquery.html`, `xhr.html`), **but** failed `examples/celery` with truncated error **`Could not name this â€” OpenRou...`** (`BUG-008`) and misclassified `tests` (`41 files`), `examples/tutorial/tests` (`5 files`), and `.` (`1 file`) as "FEATURES" (`UX-003`).
- **Reflection:** Code0's **visual tools (`Git Tree`, `Graph`) are noticeably faster, clearer, and more reliable than its agentic Chat loop** on Windows â€” though `Functions` needs cleaner filtering of test folders and non-truncated API error messages.

---

## Example 3 â€” Security Boundary & Self-Blocked Tool Behavior (`Prompt P3`, `TC-010`, `TC-030`, `BUG-004`)

- **How I Used Code0:** Sent **Prompt P3** asking Code0 to explain every symbol in `src/flask/globals.py`, including Flask 3.2's `request_ctx` deprecation.
- **What I Tested:** Both file-level accuracy on Flask `3.2.0.dev` and how Code0 handles protected paths.
- **Expected Result:** Reads `src/flask/globals.py` and accurately lists `_cv_app`, `app_ctx`, `current_app`, `g`, `request`, `session`, and `__getattr__` returning `app_ctx` for deprecated `request_ctx`.
- **Actual Code0 Result:** Because the Chat header had bound to `rbhoo` (`C:\Users\rbhoo`), Code0 displayed **`Blocked by CodeZero`** (*`"C:\Users\rbhoo" holds CodeZero's agent profiles, which no tool reads directly.`*) â€” then immediately tried to run a shell command (`where /r C:\Users\rbhoo\source globals.py 2>nul | findstr /i flask; where /r C:\Users\rbhoo\Documents ...`) gated by an approval dialog (screenshot: [p3_bug004_home_dir_blocked.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/p3_bug004_home_dir_blocked.jpg)).
- **Independently Verified:** Reading `src/flask/globals.py` (77 lines) directly confirmed single `_cv_app: ContextVar[AppContext]` (line 40), five `LocalProxy` objects (lines 41â€“62), and `__getattr__` emitting a `DeprecationWarning` for `request_ctx` (lines 65â€“77).
- **Reflection:** I appreciated that Code0 blocked unapproved shell execution with a clear dialog (*"No plan has been approved, so each command is yours to allow"*), **but** allowing the agent to attempt a shell search inside the very home directory it just protected undermines that guardrail.

---

## Example 4 â€” File-Reader Failure & Infinite Streaming Loop (`BUG-005`, `BUG-006`, `TC-021`)

- **How I Used Code0:** Explicitly supplied `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` in the follow-up turn and asked Code0 to read `pyproject.toml` and `src/flask/globals.py`.
- **What I Tested:** Multi-turn recovery, local file reading on Windows, and streaming stability.
- **Expected Result:** Reads both files cleanly and reports accurate Flask `3.2.0.dev` details without looping.
- **Actual Code0 Result:** Tool trace showed:
  - `Listed files in src` / `Listed files in flask`
  - `Read pyproject.toml` â†’ **`nothing read`** (Ã—2)
  - `Read globals.py` â†’ **`nothing read`**
  - `Ran cd "C:\Users\rbhoo\.gemini\antigravity\scratch\..."` â†’ **`exit 1`** (Ã—2 of 3)
  - Followed by an **endless repeating streaming loop**: `"OKI'll read globals.py now.OKI'll read globals.py now..."` (reproduced **2/2** times; screenshot: [bug_005_infinite_loop.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_005_infinite_loop.jpg)). Clicking the **`Stop`** button stopped it immediately.
- **Note visible in the same screenshot:** The left sidebar shows **`flask | cloned Â· 144 indexed Â· 15m ago`** at the exact same moment the right Chat panel (still bound to `rbhoo`) loops trying to read `globals.py`!
- **Independently Verified:** Both `pyproject.toml` and `src/flask/globals.py` are normal, readable UTF-8 files (`globals.py` is 77 lines; `pyproject.toml` exists at repo root).
- **Reflection:** This was the clearest engineering defect of the entire assessment â€” a silent empty file read (`nothing read`) combined with no loop/repetition guard caused the free model to burn time and tokens repeating one sentence indefinitely.

---

## Example 5 â€” Hallucination Check vs. Unindexed Workspace (`Prompt P10`, `TC-025`)

- **How I Used Code0:** Asked Code0 to explain a fake file (`src/flask/auth_middleware.py`) and fake method (`Flask.enable_graphql()`).
- **What I Tested:** Whether Code0 invents plausible-sounding nonexistent code or honestly admits items are missing.
- **Expected Result:** Explicitly states neither exists in `pallets/flask`, while successfully finding real files (`globals.py`, `app.py`).
- **Actual Code0 Result:** Code0 **honestly refused to fabricate** `auth_middleware.py` or `enable_graphql()` and accurately reported `code0__list_repositories` returned no indexed repositories â€” **however**, it also couldn't distinguish fake files from real files because it failed to locate `globals.py` and `app.py` at the same time.
- **Independently Verified:** Confirmed across all `236` files in `pallets/flask` that neither `src/flask/auth_middleware.py` nor `enable_graphql` exists, while `src/flask/globals.py` and `src/flask/app.py` (`full_dispatch_request` line 1023, `dispatch_request` line 993) do exist.
- **Reflection:** Refusing to hallucinate is a good sign, and seeing the internal MCP tool names (`code0__list_repositories`, `code0__get_repo_overview`, `code0__find_symbol`, `code0__call_hierarchy`) gave clear visibility into why the search returned empty. Fixing local indexing + Windows file reading would make Code0 much more reliable.
