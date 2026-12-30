# 1. Environment & Setup Report — Code0 (CodeZero) QA Assessment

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
| **AI Backend Used in Code0** | **OpenRouter** (OAuth connection) — Model: **`Auto (free)`** (`code0.openrouter.showPaidModels` = `false`); Agent: `Code-Zero` | Live VS Code Chat UI |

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
5. Opened VS Code and signed in via **Sign in with Frigga** using email + One-Time Password (OTP) verification — completed successfully.
6. Observed **`BUG-001`** and **`BUG-002`** when clicking **`+ Add a repository...`** while Git Bash was off `PATH` (evidence: [bug_001_002_add_repository_errors.jpg](file:///C:/Users/rbhoo/.gemini/antigravity/scratch/code0-qa/evidence/bug_001_002_add_repository_errors.jpg)).
7. Added `C:\Program Files\Git\cmd` to Windows User `PATH` and restarted VS Code (during which VS Code auto-updated to **`1.151.1`**).
8. Retested adding `flask` (`RT-001`) — CodeZero recognized `flask` as a valid Git repository, prompted *"share flask with your team's graph"*, and showed **`flask` cloned / `1 repository`**!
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
- **Product polish:** UI mixes three spellings of the extension name (`CodeZero`, `Code Zero`, and `Code-Zero` — `UX-001`).
