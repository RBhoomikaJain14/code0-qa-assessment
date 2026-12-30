# Code0 (CodeZero AI IDE) QA Assessment — Complete Submission Summary

**Extension Evaluated:** [CodeZero AI IDE (`frigga.code0`) v2.3.9](https://marketplace.visualstudio.com/items?itemName=frigga.code0)  
**Testbed Repository:** [`pallets/flask`](https://github.com/pallets/flask) @ commit `49943b5a94413a530761350f04e896f76e8d620e` (`main`, Flask `3.2.0.dev`)  
**Environment:** Windows 11 Home (`10.0.26200`, x64) | VS Code `1.138.0` → auto-updated mid-session to `1.151.1` | Git Bash `2.51.0.windows.2` | Python `3.13.3` | AI Provider: OpenRouter (`Auto (free)`)

---

## Executive Summary

| Metric | Result |
| :--- | :--- |
| **Total Test Cases** | **30** (exceeds minimum of `25`) |
| **Pass / Fail / Blocked** | **11 Pass** · **10 Fail** · **9 Blocked** |
| **Confirmed Defects (Bugs)** | **8** (`BUG-001` – `BUG-008`, incl. 2 Critical P1, 4 High, 2 Medium) |
| **Usability Improvements** | **3** (`UX-001` – `UX-003`) |
| **Feature Requests** | **3** (`FR-001` – `FR-003`) |
| **Retests Executed** | **`RT-001` Pass** (Git `PATH` fix), **`RT-002` Fail** (`BUG-005` 2/2 repro), **`RT-003` Pass** (OpenRouter OAuth), **`RT-004` Pass** (fresh `flask`-bound Chat), **`RT-005` Pass w/ caveats** (`Git Tree`, `Graph`, `Functions`) |
| **Evidence Screenshots** | **6 authentic screenshots** saved in `evidence/` |
| **Usage Reflection Examples** | **5+ real documented examples** with independent Flask source verification |

**Key Conclusion:** Once Git Bash is added to `PATH` and a fresh Chat is explicitly bound to `flask`, **Code0's visual tools (`Git Tree`, `Graph`) and repo overview (`P1`) work well** (with minor inaccuracies like `json.py` vs. `json/` subpackage and high free-tier token cost: `76k` tokens / `9` tools / `43/50` daily requests). However, on Windows 11, **critical issues remain**: `u1()` swallowing `ENOENT` (`BUG-001`), uncaught `code0.addRepository` `TypeError` (`BUG-002`), Chat silently binding to `C:\Users\rbhoo` (`BUG-003`) and attempting shell `where /r` after self-blocking (`BUG-004`), built-in `Read` returning `nothing read` (`BUG-006`) triggering a reproducible infinite streaming loop (`BUG-005`), misleading Copilot CLI error (`BUG-007`), and truncated `Functions` error (`BUG-008`).

---

## Deliverable Files Index

| # | Deliverable | File |
| :- | :--- | :--- |
| ★ | **Single Combined Submission Report (PDF/Doc-ready)** | [COMPLETE_SUBMISSION_REPORT.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/COMPLETE_SUBMISSION_REPORT.md) |
| 1 | Environment & Setup Report (+ GitHub repo link) | [01_environment_and_setup_report.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/01_environment_and_setup_report.md) |
| 2 | 30 Meaningful Test Cases (Markdown + CSV) | [02_test_cases.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/02_test_cases.md) · [02_test_cases.csv](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/02_test_cases.csv) |
| 3 | Scenario Coverage Matrix | [03_scenario_coverage_matrix.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/03_scenario_coverage_matrix.md) |
| 4 | Individual Bug Reports (+ UX Improvements & Feature Requests) | [04_bug_reports.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/04_bug_reports.md) |
| 5 | Retesting & Regression Log | [05_retesting_and_regression.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/05_retesting_and_regression.md) |
| 6 | Code0 Usage Reflection (Verified Examples) | [06_code0_usage_reflection.md](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/06_code0_usage_reflection.md) |
| 7 | Evidence Folder (6 Screenshots) | [evidence/](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/) |

### Saved Evidence Screenshots (`evidence/`)
1. [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg) — `BUG-001`, `BUG-002`, `UX-001`, pre-auth `OpenRouter` UI.
2. [p3_bug004_home_dir_blocked.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/p3_bug004_home_dir_blocked.jpg) — `rbhoo` binding, `Blocked by CodeZero`, `where /r` approval modal (`BUG-004`), `UX-002`, VS Code `1.151.1` Release Notes.
3. [bug_005_infinite_loop.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_005_infinite_loop.jpg) — Infinite `"OKI'll read globals.py now."` loop (`BUG-005`) right alongside **`flask · cloned · 144 indexed · 15m ago`** (`BUG-003`).
4. [07_git_tree.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/07_git_tree.jpg) — `Git Tree` passing (`TC-016`, HEAD `49943b5`).
5. [06a_code_graph.png](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/06a_code_graph.png) — `Graph` passing (`TC-015`, `5 nodes · 7 edges · 154 internal`).
6. [06b_functions_view.png](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/06b_functions_view.png) — `Functions` mapping `examples/javascript`, failing `examples/celery` (`BUG-008`), mislabeling `tests`/`.` (`UX-003`).
