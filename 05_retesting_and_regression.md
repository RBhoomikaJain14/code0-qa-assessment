# 5. Retesting & Regression Log — Code0 (`frigga.code0@2.3.9`)

> Because Code0 (`frigga.code0`) is a third-party extension, we cannot patch its source code. Below are the **actual environment fixes, retests, reproduction retries, and regression checks** executed during this QA session.

---

## 5.1 Retest & Reproduction Log

| Retest ID | Related Bug / TC | Action / Env Change Applied | Original Issue | Retest Steps | Result After Change | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RT-001** | `BUG-001` / `TC-006` | Added `C:\Program Files\Git\cmd` to Windows User `PATH` and restarted VS Code (VS Code auto-updated `1.138.0` → `1.151.1`) | `code0.addRepository` falsely warned `flask is not a git repository, so Code Zero cannot index it.` | Reopened `flask`, clicked **`+ Add a repository...`**, selected `flask` | CodeZero recognized `flask` as a valid Git repository, prompted *"share flask with your team's graph"*, and displayed **`flask cloned` / `1 repository`**! | **Pass (Env Fix Verified)** |
| **RT-002** | `BUG-005` / `TC-021` | Supplied explicit absolute path `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` and repeated `globals.py` request | Infinite streaming loop `"OKI'll read globals.py now."` | Triggered second run asking to read `pyproject.toml` and `globals.py` | Built-in `Read` again returned **`nothing read`** (`BUG-006`) and entered the **exact same infinite loop** (`"I'll read globals.py..."` repeating endlessly). Clicking `Stop` halted immediately. | **Fail (Reproduced 2/2)** |
| **RT-003** | `BUG-007` / `TC-005` | Authorized **OpenRouter OAuth** (`Auto (free)`) | Post-restart prompt demanded **GitHub Copilot CLI** | Re-sent Prompt P1 in Chat | Chat connected cleanly to **`OpenRouter · free` / `Auto (free)`** and began executing tool calls (`31s · 80k tokens · 7 tools`). | **Pass (Workaround Verified)** |
| **RT-004** | `BUG-003` / `TC-008`, `TC-009` | Opened a **new Chat** explicitly bound to **`flask`** (after `144 indexed`) | Initial `P1` on `rbhoo` burned `31s · 80k tokens · 7 tools` failing to locate `flask` root | Re-sent **Prompt P1** verbatim in new `flask`-bound Chat | **Resolved!** Returned accurate folders, `pyproject.toml:22` (`>=3.11`), mypy `3.11` (line 127), all 6 core deps, extras, and `flask = "flask.cli:main"` (`53s · 76k tokens · 9 tools`, `43/50` free OpenRouter requests used). *(Minor inaccuracies: `json.py` instead of `json/` subpackage, omitted `sansio/`, `no answer` on 1st overview call, `ls` `exit 1`.)* | **Pass (Root-Cause Proven)** |
| **RT-005** | `TC-015`, `TC-016` | Verified non-chat tabs after `RT-001` Git `PATH` fix & `144 indexed` | Blocked pre-`PATH` fix (`BUG-001`) | Opened `Git Tree`, `Graph`, and `Functions` tabs | **`Git Tree` Pass** (`49943b5`, full toolbar); **`Graph` Pass** (`5 nodes · 7 edges · 154 internal`); **`Functions` Partial** (`examples/javascript` OK; `examples/celery` failed with `BUG-008`; `tests`/`.` mislabeled as features `UX-003`). | **Pass (with `BUG-008`, `UX-003`)** |

---

## 5.2 Regression Checks After `PATH` Fix (`RT-001`) & OpenRouter OAuth (`RT-003`)

| Regression ID | Original TC | Quick Check | Pre-Change Status | Post-Change Status | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **REG-001** | `TC-004` | Frigga signed-in state preserved after VS Code restart | Pass | **Pass** | Account (`rbhoo`) remained signed in across VS Code restart & auto-update to `1.151.1`. |
| **REG-002** | `TC-007` | Repository appears in `Files` view & search index | Fail (`BUG-001`) | **Fail (`BUG-003`)** | UI showed `flask cloned`, but `Files` still showed `not indexed by C...` and `code0__list_repositories` returned `0` indexed repos. |
| **REG-003** | `TC-008` | Repository overview returns real `flask` structure/deps | Blocked (no provider) | **Pass (`RT-004` on `flask` Chat)** | Failed on `rbhoo` (`BUG-003`), passed on fresh `flask`-bound Chat with minor `json.py` / `sansio/` inaccuracies (`53s · 76k tokens · 9 tools`). |
| **REG-004** | `TC-010` | `globals.py` explanation accurate | Blocked | **Fail (`BUG-005`, `BUG-006`)** | `Read` returned `nothing read` → infinite loop. |
| **REG-005** | `TC-020` | `Stop` button halts runaway generation cleanly | Pending | **Pass** | Immediately halted infinite loop with zero UI freeze. |
| **REG-006** | `TC-015`, `TC-016` | Visual `Git Tree` & `Graph` tabs work post-`PATH` fix | Blocked (`BUG-001`) | **Pass** | `Git Tree` shows HEAD `49943b5`; `Graph` renders `5 nodes · 7 edges · 154 internal`. |

---

## 5.3 Vendor-Side Defects Requiring Fix by Frigga Cloud Labs

1. **`BUG-006` (Critical / P1):** Built-in `Read` tool returning `nothing read` on valid readable files on Windows (`pyproject.toml`, `globals.py`) + failing `cd` shell calls (`exit 1`).
2. **`BUG-005` (Critical / P1):** Missing loop/repetition circuit breaker in Chat streaming harness.
3. **`BUG-003` (High / P1):** Repository index sync (`code0__list_repositories` returning 0 repos) and Chat binding to user home dir (`C:\Users\rbhoo`) instead of active repository.
4. **`BUG-004` (High / P1):** Allowing shell `where /r` fallback against directories inside a self-blocked root (`C:\Users\rbhoo`).
5. **`BUG-001` & `BUG-002` (High / P2):** `u1()` swallowing `ENOENT` in `catch { return null }` (misleading *"not a git repository"* message) + uncaught `TypeError` in `code0.addRepository`.
6. **`BUG-007` (Medium / P2):** Misleading fallback error demanding GitHub Copilot CLI when OpenRouter is displayed pre-auth.
