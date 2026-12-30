# 4. Bug Identification, Triage & Reporting — Code0 (`frigga.code0@2.3.9`)

> This report strictly distinguishes between:
> 1. **Confirmed Defects (Bugs)** — `BUG-001` through `BUG-007`
> 2. **Usability Improvements** — `UX-001` and `UX-002`
> 3. **Feature Requests** — `FR-001` through `FR-003`

---

## 4.1 Summary Triage Table

| ID | Classification | Title | Severity | Priority | Reproducible? | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BUG-001** | Confirmed Defect | `code0.addRepository` falsely reports valid Git repo as *"not a git repository"* when `git.exe` is off Windows `PATH` | High | P2 | Yes (root cause confirmed in `dist/extension.js`) | Resolved locally via `PATH` (`RT-001` Pass); vendor fix needed |
| **BUG-002** | Confirmed Defect | Unhandled error toast: `Error running command code0.addRepository: Cannot read properties ...` | High | P2 | Observed once in live screenshot | Open (full stack trace pending) |
| **BUG-003** | Confirmed Defect | Repo overview (`P1`) fails to locate `flask` root & `code0__list_repositories` reports 0 indexed repos (`31s · 80k tokens · 7 tools`) | High | P1 | Yes | Open — Confirmed |
| **BUG-004** | Confirmed Defect | After blocking search on `C:\Users\rbhoo` (agent profiles), agent attempts shell workaround (`where /r C:\Users\rbhoo\source ...`) | High | P1 | Yes — verified in screenshot | Open — Confirmed |
| **BUG-005** | Confirmed Defect | Infinite degenerate streaming loop (`"OKI'll read globals.py now."`) with no auto-stop guard | Critical | P1 | Yes (`2/2` live reproductions) | Open — Confirmed |
| **BUG-006** | Confirmed Defect | Built-in file reader returns `nothing read` on existing readable files (`pyproject.toml`, `globals.py`), triggering `BUG-005` | Critical | P1 | Yes (multiple files in live trace) | Open — Confirmed |
| **BUG-007** | Confirmed Defect | Post-restart Chat fails citing missing **GitHub Copilot CLI** despite UI displaying `OpenRouter | Auto (free)` before restart | Medium | P2 | Observed on restart | Open — Confirmed |
| **BUG-008** | Confirmed Defect | `Functions` feature auto-naming fails on `examples/celery` with truncated error `Could not name this — OpenRou...` | Medium | P3 | Observed in `06b_functions_view.png` | Open — Confirmed |
| **UX-001** | Usability Improvement | Three inconsistent product spellings (`CodeZero`, `Code Zero`, `Code-Zero`) | Low | Low | Yes (`package.json` + live screenshots) | Open |
| **UX-002** | Usability Improvement | Truncated status label in `Files` sidebar (`not indexed by C...`) & ambiguous pre-auth `OpenRouter` selection | Low | Low | Yes (screenshot) | Open |
| **UX-003** | Usability Improvement | `Functions` view misclassifies `tests` (41 files), `examples/tutorial/tests` (5 files), and `.` (1 file) as "FEATURES" | Low | Low | Yes (`06b_functions_view.png`) | Open |
| **FR-001** | Feature Request | Auto-detect standard Windows Git Bash paths (`C:\Program Files\Git\cmd\git.exe`) | — | — | N/A | Proposed |
| **FR-002** | Feature Request | Add automatic loop/repetition circuit breaker & per-turn token cap warning | — | — | N/A | Proposed |
| **FR-003** | Feature Request | Add one-click "Bind Chat to Open Folder / Repo" switcher & chat transcript export | — | — | N/A | Proposed |

---

## 4.2 Confirmed Defects (Individual Bug Reports)

### `BUG-001`: Misleading *"is not a git repository"* Error When Git Bash Is Not on Windows `PATH`

- **Bug ID & Title:** `BUG-001` — `code0.addRepository` falsely reports a valid Git repo as *"not a git repository"* when `git.exe` is missing from Windows `PATH`
- **Description:** Adding valid repository `pallets/flask` (verified `.git` folder and `main...origin/main` branch) failed with warning toast **`flask is not a git repository, so Code Zero cannot index it.`** Read-only inspection of `frigga.code0-2.3.9/dist/extension.js` confirmed helper `u1()` executes `git rev-parse --show-toplevel` and swallows all exceptions inside `catch { return null }`, conflating `ENOENT` (missing `git` binary) with *"not a git repository"*.
- **Environment Details:** Windows 11 (`10.0.26200`, x64), VS Code `1.138.0`, Code0 `frigga.code0@2.3.9` (build `57`), Git Bash `2.51.0.windows.2` at `C:\Program Files\Git\cmd\git.exe` (**off `PATH`**), Repo: `pallets/flask` @ `49943b5a`.
- **Steps to Reproduce:**
  1. Ensure `C:\Program Files\Git\cmd` is not on Windows `PATH`.
  2. Open `C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask` in VS Code with CodeZero signed in.
  3. Click **`+ Add a repository...`** and select `flask`.
- **Expected Result:** Auto-detect Git Bash or display a clear message stating `git` was not found on `PATH`.
- **Actual Result:** Toast displays `flask is not a git repository, so Code Zero cannot index it.` and refuses to add/index it.
- **Severity / Priority:** **High / P2** (blocks Windows Git Bash onboarding until user manually edits `PATH`).
- **Evidence:** [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg) *(Note: fixed locally by adding `C:\Program Files\Git\cmd` to User `PATH` — verified in `RT-001`.)*

---

### `BUG-002`: Unhandled Error Toast on `code0.addRepository` (`Cannot read properties ...`)

- **Bug ID & Title:** `BUG-002` — Uncaught `TypeError` during `code0.addRepository`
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

### `BUG-003`: Repository Context Mismatch & Empty Index Wastes `31s · 80k tokens · 7 tools`

- **Bug ID & Title:** `BUG-003` — Chat binds to user home directory (`rbhoo`), `code0__list_repositories` returns 0 indexed repos, and `P1` burns `80k tokens` without answering
- **Description:** Sending **Prompt P1** (*architectural overview of `flask`*) consumed **`31s · 80k tokens · 7 tools`** and failed with *"The current working tree shows many unrelated files and directories but no clear project root, and the index isn't populated yet."* Even after adding `flask` to CodeZero (showing `flask cloned` / `1 repository`), `code0__list_repositories` continued reporting **no repositories indexed for this organisation** and Chat kept scanning `C:\Users\rbhoo`.
- **Environment Details:** Windows 11 (`10.0.26200`, x64), VS Code `1.151.1`, Code0 `frigga.code0@2.3.9`, OpenRouter `Auto (free)`, Repo: `pallets/flask` @ `49943b5a`.
- **Steps to Reproduce:**
  1. Open `flask`, add it via CodeZero (`share with your team's graph`).
  2. Send Prompt P1 in CodeZero Chat.
- **Expected Result:** Agent inspects `flask` root (`pyproject.toml`, `src/flask/`), lists Python `>=3.11` and the 6 core runtime dependencies.
- **Actual Result:** Spends `31s · 80k tokens · 7 tools`, reports `0` indexed repos, and asks the user where the source code lives.
- **Severity / Priority:** **High / P1** (breaks core repository-understanding workflow & burns large token quota).
- **Evidence:** Live pasted output (in `06_code0_usage_reflection.md`), [p3_bug004_home_dir_blocked.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/p3_bug004_home_dir_blocked.jpg) showing Chat header bound to `rbhoo`, and [bug_005_infinite_loop.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_005_infinite_loop.jpg) proving **`flask · cloned · 144 indexed · 15m ago`** in the sidebar while Chat remained bound to `rbhoo`.

---

### `BUG-004`: Guardrail Inconsistency — Shell Workaround Attempted After Self-Blocked Read

- **Bug ID & Title:** `BUG-004` — After blocking its file-search tool on `C:\Users\rbhoo`, agent attempts shell command (`where /r`) scanning personal user directories
- **Description:** When searching for `**/flask/globals.py`, CodeZero properly blocked its internal file tool with: **`"C:\Users\rbhoo" holds CodeZero's agent profiles, which no tool reads directly.`** However, the agent immediately attempted to bypass that block via shell execution:
  `where /r C:\Users\rbhoo\source globals.py 2>nul | findstr /i flask; where /r C:\Users\rbhoo\Documents globals.py ...`
  CodeZero gated it behind a user-approval modal (*"No plan has been approved, so each command is yours to allow."*), which is good, **but** the harness allowed a shell fallback targeting directories under the blocked home root.
- **Environment Details:** Windows 11 (`10.0.26200`, x64), VS Code `1.151.1`, Code0 `frigga.code0@2.3.9`, OpenRouter `Auto (free)`.
- **Steps to Reproduce:**
  1. Have CodeZero Chat attached to `rbhoo` (`C:\Users\rbhoo`).
  2. Send Prompt P3 asking about `src/flask/globals.py`.
  3. Observe `Blocked by CodeZero` tool chip followed by shell approval modal.
- **Expected Result:** Agent respects the block and asks the user to open the repository folder directly — without attempting `where /r` across `source`, `Documents`, and `Downloads`.
- **Actual Result:** Agent runs/proposes `where /r C:\Users\rbhoo\source|Documents|Downloads globals.py`.
- **Severity / Priority:** **High / P1** (policy/guardrail consistency & user privacy concern).
- **Evidence:** [p3_bug004_home_dir_blocked.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/p3_bug004_home_dir_blocked.jpg)

---

### `BUG-005`: Infinite Degenerate Streaming Loop With No Auto-Stop Guard

- **Bug ID & Title:** `BUG-005` — Chat enters endless repetition loop (`"OKI'll read globals.py now."`) until manually stopped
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
- **Evidence:** [bug_005_infinite_loop.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_005_infinite_loop.jpg) — visually captures both the endless `"OKI'll read globals.py now."` loop on the right **and** `flask | cloned · 144 indexed · 15m ago` in the left sidebar at the exact same time (`BUG-003` contradiction!).

---

### `BUG-006`: Built-in File Reader Returns `nothing read` on Valid Existing Files

- **Bug ID & Title:** `BUG-006` — `Read` tool returns `nothing read` for `pyproject.toml` and `globals.py`, and shell `cd` fails (`exit 1`)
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

- **Bug ID & Title:** `BUG-007` — Chat fails citing missing **GitHub Copilot CLI** after VS Code restart despite UI showing `OpenRouter | Auto (free)` before restart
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

- **Bug ID & Title:** `BUG-008` — `Functions` tab fails to auto-name `examples/celery` (`5 routes`) and truncates the error message
- **Description:** In CodeZero's **`Functions`** view (`7 FEATURES · FLASK/FASTAPI`), while `examples/javascript` (`3 routes`) and `examples/tutorial` (`8 routes`) remained on `Naming this on OpenRouter...`, `examples/celery` displayed a truncated red error: **`Could not name this — OpenRou...`** with no expandable detail, retry button, or indication of whether it was a rate limit, timeout, or API error.
- **Environment Details:** Windows 11 (`10.0.26200`), VS Code `1.151.1`, Code0 `frigga.code0@2.3.9`, OpenRouter (`Auto (free)` — note OpenRouter account hit `43/50` free daily requests shortly afterward).
- **Steps to Reproduce:**
  1. Open `flask` (`144 indexed`) in VS Code with OpenRouter free tier connected.
  2. Open **`CodeZero: Functions`** tab and click **`Name all 7 features`**.
- **Expected Result:** Feature is named cleanly, or displays a full, readable, retryable error message explaining the cause (e.g., rate limit/HTTP 429).
- **Actual Result:** Truncated red text `Could not name this — OpenRou...` with no obvious inline retry control.
- **Severity / Priority:** **Medium / P3** (secondary feature degraded; poor error visibility).
- **Evidence:** [06b_functions_view.png](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/06b_functions_view.png)

---

## 4.3 Usability Improvements

### `UX-001`: Three Inconsistent Product Spellings Across UI & Command Palette
- **ID & Classification:** `UX-001` — Usability Improvement (Low / Low)
- **Observation:** Across `package.json` and live VS Code UI, Code0 mixes three different brand names:
  1. **`CodeZero`** — 17 Command Palette entries, Activity Bar container, editor tab title.
  2. **`Code Zero`** — 5 repo/index commands (`Add a Repository`, `Share`, `Remove`, `Re-index`, `Show Indexing Status`) & warning toast (`"so Code Zero cannot index it."`).
  3. **`Code-Zero`** — Chat welcome screen (`"Ask Code-Zero to explore your repositories."`) & Agent dropdown.
- **Evidence:** `package.json` lines `73–170` + [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg).

### `UX-002`: Truncated Indexing Label & Ambiguous Pre-Auth Provider State
- **ID & Classification:** `UX-002` — Usability Improvement (Low / Low)
- **Observation:** In the `Files` sidebar (`p3_bug004_home_dir_blocked.jpg`), repository status truncates without tooltip/wrap (`this folder · open here · not indexed by C...`), and before OpenRouter OAuth was authorized, the bottom Chat selector displayed `OpenRouter` / `Auto (free)` as if already connected.

### `UX-003`: Test Directories & Repo Root Misclassified as "Features" in `Functions` View
- **ID & Classification:** `UX-003` — Usability / Classification Polish (Low / Low)
- **Observation:** In `06b_functions_view.png`, `CodeZero: Functions` groups `tests` (`41 files`), `examples/tutorial/tests` (`5 files`), and `.` (`1 file`) under **`7 FEATURES · FLASK/FASTAPI`**, alongside actual example apps (`examples/celery`, `examples/javascript`, `examples/tutorial`). Also note `src/flask` (`24 files`) is listed as `7 routes` even though it is the framework library itself. Filtering test directories out of user-facing feature lists would improve signal-to-noise.
- **Evidence:** [06b_functions_view.png](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/06b_functions_view.png).

---

## 4.4 Feature Requests

- **`FR-001` — Auto-detect Windows Git Bash installation paths:** Probe standard locations (`C:\Program Files\Git\cmd\git.exe`, `%LOCALAPPDATA%\Programs\Git\cmd\git.exe`) when `git` is absent from `PATH`.
- **`FR-002` — Loop/repetition circuit breaker & token-spend warning:** Automatically halt degenerate repeated streaming text/tool retries and warn before a single turn exceeds e.g. `50k` tokens without producing file findings.
- **`FR-003` — Explicit active-repository switcher in Chat header:** Allow users to switch/confirm the bound repo directory directly from the Chat header (preventing accidental home-directory attachment like `rbhoo`) and add a **Copy/Export Chat as Markdown** button.
