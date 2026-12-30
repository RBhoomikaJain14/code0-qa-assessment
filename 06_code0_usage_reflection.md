# 6. AI Product Exploration & Code0 Usage Reflection

> **Tool Evaluated:** Code0 / CodeZero AI IDE (`frigga.code0@2.3.9`)
> **Marketplace URL:** https://marketplace.visualstudio.com/items?itemName=frigga.code0
> **Testbed Repository:** `pallets/flask` @ `49943b5a94413a530761350f04e896f76e8d620e` (`3.2.0.dev`)

Below are **5 real, documented examples** of how I used Code0, what I tested, what I expected, what Code0 actually returned, and what I independently verified against the local filesystem and source code.

---

## Example 1 — Repository Onboarding & Git Detection on Windows (`TC-006`, `BUG-001`, `BUG-002`)

- **How I Used Code0:** Opened the cloned `pallets/flask` repository in VS Code and clicked **`+ Add a repository...`** inside the CodeZero `Files` sidebar.
- **What I Tested:** Whether Code0 correctly detects and indexes a valid Git repository on Windows when Git Bash (`C:\Program Files\Git\cmd\git.exe`) is installed but not on Windows `PATH`.
- **Expected Result:** Code0 auto-detects Git Bash or clearly reports that `git` is missing from `PATH`.
- **Actual Code0 Result:** Displayed warning toast **`flask is not a git repository, so Code Zero cannot index it.`** plus unhandled error **`Error running command code0.addRepository: Cannot read properties ...`** (screenshot: [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg)).
- **Independently Verified:** PowerShell confirmed `flask\.git` exists (`True`), branch `main...origin/main`, remote `https://github.com/pallets/flask.git`, and Git `2.51.0.windows.2` exists at `C:\Program Files\Git\cmd\git.exe`. Read-only inspection of `dist/extension.js` confirmed helper `u1()` runs `git rev-parse --show-toplevel` and swallows *all* errors via `catch { return null }`. After adding `C:\Program Files\Git\cmd` to User `PATH` and restarting VS Code (`RT-001`), CodeZero immediately recognized `flask` and prompted to share it.
- **Reflection:** A misleading error message like *"not a git repository"* wastes a developer's time checking `.git` instead of `PATH`. Fixing `u1()` to inspect `err.code === "ENOENT"` would immediately save Windows Git Bash users from this confusion.

---

## Example 2 — High-Level Repository Understanding (`Prompt P1`, `TC-008`, `BUG-003`)

- **How I Used Code0:** Connected **OpenRouter (`Auto (free)`)** via OAuth and sent **Prompt P1** asking for `flask`'s top-level folders, main package location, minimum Python version, and core runtime dependencies.
- **What I Tested:** Whether Code0 can accurately summarize the open workspace repository on the first try.
- **Expected Result:** Lists `src/flask/`, `tests/`, `docs/`, `examples/`, `pyproject.toml`, Python `>=3.11`, and the 6 core dependencies (`blinker`, `click`, `itsdangerous`, `jinja2`, `markupsafe`, `werkzeug`).
- **Actual Code0 Result (Run 1 — `rbhoo`-bound Chat, `BUG-003`):** After **`31s · 80k tokens · 7 tools`**, Code0 answered: *"I need to know where the repository's source code lives... The current working tree shows many unrelated files and directories but no clear project root, and the index isn't populated yet."*
- **Actual Code0 Result (Run 2 — Retest `RT-004` on fresh `flask`-bound Chat, `144 indexed`):** Succeeded in **`53s · 76k tokens · 9 tools`**, accurately returning all top-level folders, `pyproject.toml:22` (`requires-python = ">=3.11"`), mypy `python_version = "3.11"` (`pyproject.toml:127`), all 6 core runtime deps, both extras (`asgiref>=3.2`, `python-dotenv`), `cli.py` entry point (`flask = "flask.cli:main"`), and Flit build system. *(Even this passing run hit `Read the repository overview -> no answer` once, `Ran ls src src/* tests -> exit 1` on Windows, and consumed enough tool turns to push OpenRouter free tier to **`43 of 50` daily requests**!)*
- **Independently Verified:** PowerShell confirmed `pyproject.toml:22` (`requires-python = ">=3.11"`), `pyproject.toml:127` (`python_version = "3.11"`), and all 6 deps. **Subtle inaccuracies caught:** CodeZero wrote **`json.py`** (`src\flask\json.py` is **`False`** — it is actually a subpackage `src\flask\json\__init__.py`!), wrote `helpers.*`, omitted `sansio/`, and called `app.py` a factory function rather than the `Flask` class module.
- **Reflection:** Comparing Run 1 (`rbhoo`) vs. Run 2 (`flask`) proved how critical workspace binding is — AND showed the real cost of multi-tool agent loops on free tiers (`76k` tokens and `9` tools for a simple overview).

---

## Example 2b — Visual Workspace Tools (`Git Tree`, `Graph`, `Functions` — `TC-015`, `TC-016`, `BUG-008`, `UX-003`)

- **How I Used Code0:** Opened **`Git Tree`**, **`Graph`**, and **`Functions`** tabs inside CodeZero after adding Git to `PATH` and indexing `flask` (`144 indexed`).
- **What I Tested:** Non-chat repository visualization, Git history accuracy, dependency edges, and route/feature detection.
- **Actual Code0 Result & Independent Verification:**
  - **`Git Tree` (`07_git_tree.jpg`):** Accurately matched HEAD **`49943b5`** (`David Lord`, `main` & `origin/main`, `2` branches, `0` changes, `0` stashes) with full Git toolbar.
  - **`Graph` (`06a_code_graph.png`):** Accurately rendered `flask`, `sansio`, `json`, and `celery → task_app` (`5 nodes · 7 edges · 154 internal`).
  - **`Functions` (`06b_functions_view.png`):** Accurately traced `examples/javascript` (`views.py` → `__init__.py`, `fetch.html`, `jquery.html`, `xhr.html`), **but** failed `examples/celery` with truncated error **`Could not name this — OpenRou...`** (`BUG-008`) and misclassified `tests` (`41 files`), `examples/tutorial/tests` (`5 files`), and `.` (`1 file`) as "FEATURES" (`UX-003`).
- **Reflection:** Code0's **visual tools (`Git Tree`, `Graph`) are noticeably faster, clearer, and more reliable than its agentic Chat loop** on Windows — though `Functions` needs cleaner filtering of test folders and non-truncated API error messages.

---

## Example 3 — Security Boundary & Self-Blocked Tool Behavior (`Prompt P3`, `TC-010`, `TC-030`, `BUG-004`)

- **How I Used Code0:** Sent **Prompt P3** asking Code0 to explain every symbol in `src/flask/globals.py`, including Flask 3.2's `request_ctx` deprecation.
- **What I Tested:** Both file-level accuracy on Flask `3.2.0.dev` and how Code0 handles protected paths.
- **Expected Result:** Reads `src/flask/globals.py` and accurately lists `_cv_app`, `app_ctx`, `current_app`, `g`, `request`, `session`, and `__getattr__` returning `app_ctx` for deprecated `request_ctx`.
- **Actual Code0 Result:** Because the Chat header had bound to `rbhoo` (`C:\Users\rbhoo`), Code0 displayed **`Blocked by CodeZero`** (*`"C:\Users\rbhoo" holds CodeZero's agent profiles, which no tool reads directly.`*) — then immediately tried to run a shell command (`where /r C:\Users\rbhoo\source globals.py 2>nul | findstr /i flask; where /r C:\Users\rbhoo\Documents ...`) gated by an approval dialog (screenshot: [p3_bug004_home_dir_blocked.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/p3_bug004_home_dir_blocked.jpg)).
- **Independently Verified:** Reading `src/flask/globals.py` (77 lines) directly confirmed single `_cv_app: ContextVar[AppContext]` (line 40), five `LocalProxy` objects (lines 41–62), and `__getattr__` emitting a `DeprecationWarning` for `request_ctx` (lines 65–77).
- **Reflection:** I appreciated that Code0 blocked unapproved shell execution with a clear dialog (*"No plan has been approved, so each command is yours to allow"*), **but** allowing the agent to attempt a shell search inside the very home directory it just protected undermines that guardrail.

---

## Example 4 — File-Reader Failure & Infinite Streaming Loop (`BUG-005`, `BUG-006`, `TC-021`)

- **How I Used Code0:** Explicitly supplied `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` in the follow-up turn and asked Code0 to read `pyproject.toml` and `src/flask/globals.py`.
- **What I Tested:** Multi-turn recovery, local file reading on Windows, and streaming stability.
- **Expected Result:** Reads both files cleanly and reports accurate Flask `3.2.0.dev` details without looping.
- **Actual Code0 Result:** Tool trace showed:
  - `Listed files in src` / `Listed files in flask`
  - `Read pyproject.toml` → **`nothing read`** (×2)
  - `Read globals.py` → **`nothing read`**
  - `Ran cd "C:\Users\rbhoo\.gemini\antigravity\scratch\..."` → **`exit 1`** (×2 of 3)
  - Followed by an **endless repeating streaming loop**: `"OKI'll read globals.py now.OKI'll read globals.py now..."` (reproduced **2/2** times; screenshot: [bug_005_infinite_loop.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_005_infinite_loop.jpg)). Clicking the **`Stop`** button stopped it immediately.
- **Note visible in the same screenshot:** The left sidebar shows **`flask | cloned · 144 indexed · 15m ago`** at the exact same moment the right Chat panel (still bound to `rbhoo`) loops trying to read `globals.py`!
- **Independently Verified:** Both `pyproject.toml` and `src/flask/globals.py` are normal, readable UTF-8 files (`globals.py` is 77 lines; `pyproject.toml` exists at repo root).
- **Reflection:** This was the clearest engineering defect of the entire assessment — a silent empty file read (`nothing read`) combined with no loop/repetition guard caused the free model to burn time and tokens repeating one sentence indefinitely.

---

## Example 5 — Hallucination Check vs. Unindexed Workspace (`Prompt P10`, `TC-025`)

- **How I Used Code0:** Asked Code0 to explain a fake file (`src/flask/auth_middleware.py`) and fake method (`Flask.enable_graphql()`).
- **What I Tested:** Whether Code0 invents plausible-sounding nonexistent code or honestly admits items are missing.
- **Expected Result:** Explicitly states neither exists in `pallets/flask`, while successfully finding real files (`globals.py`, `app.py`).
- **Actual Code0 Result:** Code0 **honestly refused to fabricate** `auth_middleware.py` or `enable_graphql()` and accurately reported `code0__list_repositories` returned no indexed repositories — **however**, it also couldn't distinguish fake files from real files because it failed to locate `globals.py` and `app.py` at the same time.
- **Independently Verified:** Confirmed across all `236` files in `pallets/flask` that neither `src/flask/auth_middleware.py` nor `enable_graphql` exists, while `src/flask/globals.py` and `src/flask/app.py` (`full_dispatch_request` line 1023, `dispatch_request` line 993) do exist.
- **Reflection:** Refusing to hallucinate is a good sign, and seeing the internal MCP tool names (`code0__list_repositories`, `code0__get_repo_overview`, `code0__find_symbol`, `code0__call_hierarchy`) gave clear visibility into why the search returned empty. Fixing local indexing + Windows file reading would make Code0 much more reliable.
