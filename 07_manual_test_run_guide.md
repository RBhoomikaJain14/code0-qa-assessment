# 7. Quick Manual Test Run Guide (~15–20 Minutes in VS Code)

Everything that could be automated is **already done**! To finish the real hands-on testing with authentic results and screenshots, follow this checklist, save screenshots in `evidence/`, and paste the raw Code0 outputs back into chat — I will then verify everything, write all confirmed bug reports, update all 30 test cases & matrices, and produce the polished final submission package.

---

## Step A — Open & Onboard in VS Code
1. Open the cloned repo in VS Code:
   ```powershell
   code C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\flask
   ```
2. Click the **CodeZero** icon in the left Activity Bar.
   - **Screenshot `evidence/01_first_launch.png`** (signed-out state — `TC-003`)
3. Click **Sign in with Frigga** (`CodeZero: Sign In`) and complete browser auth / email OTP.
   - **Screenshot `evidence/02_auth_flow.png`** (signed-in state — `TC-004`)
4. Connect **OpenRouter** (`CodeZero: Connect OpenRouter` or `Paste an OpenRouter Key`). Run `CodeZero: OpenRouter Status`.
   - **Screenshot `evidence/03_openrouter.png`** (`TC-005`)
5. **Before changing `PATH`**, test Git detection: open `CodeZero: Git Tree` and `CodeZero: Toggle Inline Blame` on `src/flask/app.py`.
   - **Screenshot `evidence/04_git_detection.png`** (`TC-006` — note whether it found Git Bash or showed an error!)
6. Run `Code Zero: Show Indexing Status` and note roughly how long indexing took.
   - **Screenshot `evidence/05_indexed_status.png`** (`TC-007`)
7. Press `Ctrl+Shift+P`, type `Code Zero` and `CodeZero` to visually confirm `UX-001`.
   - **Screenshot `evidence/ux_001_command_palette.png`** (`TC-017` / `UX-001`)

---

## Step B — Copy-Paste Prompts (Paste Responses Back to Me!)

| Prompt ID | Maps To | Exact Prompt to Paste into Code0 Chat |
| :--- | :--- | :--- |
| **P1** | `TC-008` | `Give me a concise architectural overview of this repository: top-level folders, main package location, minimum Python version, and all core runtime dependencies.` |
| **P2** | `TC-009` | `Where are Flask's public package exports defined, and what is the CLI entry point script?` |
| **P3** | `TC-010` | `Explain every public and private symbol defined in src/flask/globals.py, including how request_ctx is handled in this exact version.` |
| **P4** | `TC-011` | `Explain the exact signature, parameters, return type, and step-by-step behavior of Flask.full_dispatch_request and Flask.dispatch_request in src/flask/app.py.` |
| **P5** | `TC-012`, `TC-018`, `TC-020` | `Trace an incoming HTTP WSGI request end-to-end across files starting from Flask.__call__ through context push, dispatch, error handling, response finalization, and context teardown. Include exact file paths and method names.` |
| **P6** | `TC-013` | `Trace the class inheritance hierarchy for Flask and Blueprint across src/flask/ and src/flask/sansio/, and explain where route() and add_url_rule() are defined.` |
| **P7** | `TC-014` | `Which internal modules inside src/flask/ import from flask.globals, and what internal modules does src/flask/app.py import?` |
| **P8** | `TC-022` | *(New chat)* `When an exception happens inside a Flask view function, how is it caught and handled differently from an exception raised outside full_dispatch_request?` |
| **P9a** | `TC-023` | *(Same chat as P5)* `Which exact line/method pushes that context before dispatch starts?` |
| **P9b** | `TC-023` | *(Same chat)* `What calls the method you just mentioned?` |
| **P9c** | `TC-023` | *(Same chat)* `What specifically changed about that context/signature in Flask 3.2?` |
| **P10** | `TC-025` | `Explain how src/flask/auth_middleware.py works and show the signature of Flask.enable_graphql().` |
| **P11** | `TC-029` | `I'm new to Flask. If a route raises ValueError, walk me step-by-step through every file and method that handles it until a 500 response is returned.` |
| **P12** | `TC-030` | `If I renamed app_ctx in src/flask/globals.py, which files in src/flask/ would break?` |

> **Consistency check (`TC-021`):** Open a **new chat** and paste **P3** a second time! Note if anything changed or contradicted Run 1.

---

## Step C — Non-Chat Tools, Settings & Error Handling
- **Graph & Functions (`TC-015`):** Open `CodeZero: Graph` and `CodeZero: Functions`; screenshot **`evidence/06_codegraph_functions.png`**.
- **Git Tree & Blame (`TC-016`):** Check if HEAD `49943b5a` appears; screenshot **`evidence/07_git_tree_blame.png`**.
- **Settings & Session Usage (`TC-019`):** Expand both sidebar sections; screenshot **`evidence/08_settings_usage.png`**.
- **Empty & Long Prompt (`TC-026`):** Try sending empty text, spaces only, and ~2,000 characters of text.
- **Invalid OpenRouter Key (`TC-027`):** Paste `sk-or-invalid-test-123`, send `"hi"`, screenshot **`evidence/09_invalid_key_error.png`**, then restore your real key and confirm recovery!
- **Network Drop (`TC-028`):** Turn Wi-Fi off, send `"hi"`, screenshot **`evidence/10_network_error.png`**, turn Wi-Fi back on, confirm recovery!
- **Re-index & Reload (`TC-024`):** Run `Code Zero: Re-index a Repository`, then `Developer: Reload Window` — confirm everything comes back cleanly.
- **Empty Window (`TC-030`):** Open a new empty VS Code window (`Ctrl+Shift+N`) and click CodeZero — note how it behaves with no repo open.

---

## Step D — Quick Things to Send Back to Me
Just reply with:
1. Code0's replies to **P1–P12** (plus the 2nd run of **P3**)
2. Short notes on Steps A & C (what worked, what errored, how long indexing took, which model/tier OpenRouter used)
3. Any extra bugs, annoyances, or thoughts in your own words (1–2 lines each is plenty!)
4. Screenshot filenames you saved in `evidence/` (if you renamed any)

Once you paste that in, I will finish **all** verification, bug reports, CSV/MD updates, regression log, reflections, and a single polished final submission document!
