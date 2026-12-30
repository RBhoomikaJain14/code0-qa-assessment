import base64
import pathlib
import re
import subprocess

OUT = pathlib.Path(r"C:\Users\rbhoo\.gemini\antigravity\scratch\code0-qa\SUBMISSION")
EV = OUT / "evidence"


def img_uri(name: str) -> str:
    p = EV / name
    mime = "jpeg" if p.suffix.lower() in (".jpg", ".jpeg") else "png"
    return f"data:image/{mime};base64," + base64.b64encode(p.read_bytes()).decode("ascii")


html_text = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Code0 QA Testing Report</title>
<style>
  @page {{ size: A4; margin: 18mm 16mm 18mm 16mm; }}
  body {{
    font-family: Arial, Helvetica, sans-serif;
    color: #222;
    font-size: 9.6pt;
    line-height: 1.45;
    margin: 0;
  }}
  .header {{
    border-bottom: 1.5px solid #222;
    padding-bottom: 8px;
    margin-bottom: 14px;
  }}
  .header h1 {{
    font-size: 16.5pt;
    margin: 0 0 5px 0;
    font-weight: bold;
    color: #111;
  }}
  .header p {{
    margin: 2px 0;
    font-size: 9.2pt;
    color: #333;
  }}
  h2 {{
    font-size: 12pt;
    color: #111;
    margin: 18px 0 6px 0;
    border-bottom: 1px solid #999;
    padding-bottom: 2px;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 10pt;
    color: #111;
    margin: 11px 0 3px 0;
    page-break-after: avoid;
  }}
  p {{ margin: 4px 0 6px 0; }}
  ul, ol {{ margin: 3px 0 7px 20px; padding: 0; }}
  li {{ margin: 3px 0; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0 11px 0;
    font-size: 8.7pt;
  }}
  th {{
    background: #f0f0f0;
    color: #111;
    font-weight: bold;
    text-align: left;
    border: 1px solid #999;
    padding: 5px 7px;
  }}
  td {{
    border: 1px solid #bbb;
    padding: 5px 7px;
    vertical-align: top;
  }}
  .bug {{
    border: 1px solid #bbb;
    padding: 7px 10px;
    margin: 8px 0;
    page-break-inside: avoid;
  }}
  .bug p {{
    margin: 2px 0;
    font-size: 8.8pt;
  }}
  figure {{
    margin: 8px 0 11px 0;
    text-align: center;
    page-break-inside: avoid;
  }}
  figure img {{
    max-width: 96%;
    max-height: 290px;
    border: 1px solid #bbb;
  }}
  figcaption {{
    font-size: 8pt;
    color: #555;
    margin-top: 3px;
  }}
  code {{
    font-family: Consolas, "Courier New", monospace;
    font-size: 8.5pt;
    background: #f3f3f3;
    padding: 0 3px;
  }}
  a {{ color: #1155cc; }}
  .small {{ font-size: 8.4pt; color: #555; }}
</style>
</head>
<body>

<div class="header">
  <h1>Code0 (CodeZero) VS Code Extension &ndash; QA Testing Report</h1>
  <p><strong>Extension Tested:</strong> frigga.code0 v2.3.9 (<a href="https://marketplace.visualstudio.com/items?itemName=frigga.code0">VS Code Marketplace</a>)</p>
  <p><strong>GitHub Repository:</strong> <a href="https://github.com/pallets/flask">https://github.com/pallets/flask</a> (branch <code>main</code>, commit <code>49943b5a</code>)</p>
  <p><strong>Test Cases &amp; Bug Log File:</strong> <code>Code0_QA_TestCases_and_BugReports.xlsx</code></p>
  <p><strong>Date:</strong> December 30, 2026</p>
</div>

<h2>Overview</h2>
<p>This report documents functional, accuracy, reliability, and usability testing of the <strong>CodeZero AI IDE (Code0)</strong> VS Code extension (<code>frigga.code0</code> v2.3.9). I used the public <code>pallets/flask</code> repository purely as a testing environment to evaluate Code0, not to QA Flask itself.</p>
<p>Out of <strong>30 test cases</strong>, <strong>11 passed</strong>, <strong>10 failed</strong>, and <strong>9 were blocked</strong> (mostly due to the file-reading and looping bugs and the free OpenRouter request limit). I logged <strong>8 bugs</strong>, <strong>3 usability improvements</strong>, and <strong>3 feature requests</strong>.</p>
<p>What worked well: installation, Frigga email OTP login, the <strong>Git Tree</strong> tab, the module <strong>Graph</strong> tab, the <strong>Stop</strong> button, and the shell-command approval popup. The main issues were on Windows: a misleading error when Git Bash is not on <code>PATH</code>, chat attaching to my home folder instead of the repo, the built-in reader returning <code>nothing read</code>, and an endless repeating text loop with no auto-stop.</p>

<h2>1. Environment and Setup</h2>
<table>
  <tr><th style="width:27%;">Item</th><th>Details</th></tr>
  <tr><td>Operating System</td><td>Windows 11 Home Single Language, 10.0.26200 (Build 26200), 64-bit</td></tr>
  <tr><td>VS Code Version</td><td>1.138.0 at start; auto-updated to 1.151.1 (x64) during testing</td></tr>
  <tr><td>Code0 Extension</td><td><code>frigga.code0</code> (CodeZero AI IDE) v2.3.9, build 57, 20.88 MB</td></tr>
  <tr><td>Git</td><td>Git Bash 2.51.0.windows.2 at <code>C:\\Program Files\\Git\\cmd\\git.exe</code> (not on PATH at first; added during retesting)</td></tr>
  <tr><td>Python</td><td>Python 3.13.3</td></tr>
  <tr><td>Other AI Tools / CLIs</td><td>None (no Copilot, Claude Code, Codex, Cursor, gh, or Node on PATH)</td></tr>
  <tr><td>AI Provider</td><td>OpenRouter (free OAuth login), Auto (free) model, paid models turned off</td></tr>
  <tr><td>Repository Used</td><td><a href="https://github.com/pallets/flask">https://github.com/pallets/flask</a> (cloned with <code>--depth 50</code>, 236 files, Flask 3.2.0.dev)</td></tr>
</table>

<p><strong>Setup steps performed:</strong></p>
<ol>
  <li>Checked OS, VS Code, and Git Bash versions. Found that <code>git.exe</code> was installed through Git Bash but missing from Windows <code>PATH</code>.</li>
  <li>Installed <code>frigga.code0@2.3.9</code> with <code>code --install-extension frigga.code0 --force</code>.</li>
  <li>Cloned <code>pallets/flask</code> locally and opened it in VS Code.</li>
  <li>Signed in to Code0 using email and OTP verification in the browser.</li>
  <li>Connected OpenRouter (free tier OAuth) for chat testing and checked the Git Tree, Graph, and Functions views.</li>
</ol>
<p class="small">Note: I chose <code>pallets/flask</code> because it is a clean multi-module Python repo with clear dependencies in <code>pyproject.toml</code> and recent Flask 3.2 changes (such as merging <code>RequestContext</code> into <code>AppContext</code>), which makes it easy to check whether Code0 actually reads the local files.</p>

<h2>2. Scenario Coverage Matrix</h2>
<table>
  <tr><th style="width:4%;">#</th><th style="width:28%;">Scenario Area</th><th style="width:19%;">Test Cases</th><th style="width:6%;">Pass</th><th style="width:6%;">Fail</th><th style="width:8%;">Blocked</th><th>Result Notes</th></tr>
  <tr><td>1</td><td>Installation and onboarding</td><td>TC-001 to TC-006</td><td>4</td><td>2</td><td>0</td><td>Install and OTP passed; hit BUG-001, BUG-002, BUG-007</td></tr>
  <tr><td>2</td><td>Repository understanding</td><td>TC-007 to TC-009</td><td>2</td><td>1</td><td>0</td><td>Passed in new flask chat (RT-004); failed on rbhoo chat</td></tr>
  <tr><td>3</td><td>File and function investigation</td><td>TC-010, TC-011, TC-029</td><td>0</td><td>1</td><td>2</td><td>Hit nothing read and loop (BUG-005, BUG-006)</td></tr>
  <tr><td>4</td><td>Cross-file and module investigation</td><td>TC-012, TC-013, TC-029</td><td>0</td><td>0</td><td>3</td><td>Blocked by BUG-005/006 and OpenRouter quota</td></tr>
  <tr><td>5</td><td>Dependency and relationships</td><td>TC-014 to TC-016, TC-030</td><td>2</td><td>1</td><td>1</td><td>Graph and Git Tree passed; Functions hit BUG-008</td></tr>
  <tr><td>6</td><td>Repeated and follow-up questions</td><td>TC-021 to TC-023</td><td>0</td><td>2</td><td>1</td><td>Loop reproduced 2 out of 2 times</td></tr>
  <tr><td>7</td><td>Consistency and accuracy</td><td>TC-008 to TC-014, TC-021 to TC-023, TC-025</td><td>2</td><td>3</td><td>6</td><td>Caught json.py vs json/ folder and missing sansio/</td></tr>
  <tr><td>8</td><td>Error handling and recovery</td><td>TC-006, TC-025 to TC-028, TC-030</td><td>0</td><td>3</td><td>3</td><td>Stop button worked; missing loop guard and Git check</td></tr>
</table>
<p class="small">All 30 individual test cases (ID, Scenario, Preconditions, Steps, Expected Result, Actual Result, Status) are listed in <code>Code0_QA_TestCases_and_BugReports.xlsx</code> under the <strong>Test Cases</strong> sheet.</p>

<h2>3. Bug Reports (Confirmed Defects)</h2>

<div class="bug">
  <p><strong>BUG-001: Misleading &quot;not a git repository&quot; warning when Git Bash is not on Windows PATH</strong> &nbsp; (Severity: High | Priority: P2)</p>
  <p><strong>Description:</strong> Clicking <code>+ Add a repository...</code> on the valid <code>flask</code> repo showed a warning saying it is not a Git repository. Looking at <code>dist/extension.js</code>, helper function <code>u1()</code> runs <code>git rev-parse --show-toplevel</code> inside a generic <code>catch {{ return null }}</code>, so a missing Git binary (<code>ENOENT</code>) shows the same error as a non-Git folder.</p>
  <p><strong>Environment:</strong> Windows 11 (10.0.26200), VS Code 1.138.0, Code0 2.3.9, Git Bash 2.51.0 (off PATH), <code>pallets/flask</code>.</p>
  <p><strong>Steps:</strong> 1) Keep <code>C:\\Program Files\\Git\\cmd</code> off PATH. 2) Open <code>flask</code> in VS Code. 3) Click <code>+ Add a repository...</code> in CodeZero Files and pick <code>flask</code>.</p>
  <p><strong>Expected:</strong> Auto-detect Git Bash or clearly tell the user Git was not found on PATH.</p>
  <p><strong>Actual:</strong> Shows <em>&quot;flask is not a git repository, so Code Zero cannot index it.&quot;</em> and refuses to add it.</p>
  <p><strong>Status:</strong> Workaround verified by adding Git to User PATH (RT-001 Pass). Extension still needs a fix.</p>
</div>

<div class="bug">
  <p><strong>BUG-002: Unhandled error toast during Add Repository</strong> &nbsp; (Severity: High | Priority: P2)</p>
  <p><strong>Description:</strong> Alongside BUG-001, VS Code showed an uncaught error toast from <code>code0.addRepository</code>.</p>
  <p><strong>Environment:</strong> Same as BUG-001.</p>
  <p><strong>Steps:</strong> Open <code>flask</code> with Git off PATH and click <code>+ Add a repository...</code>.</p>
  <p><strong>Expected:</strong> Show a clean message with no uncaught runtime exception.</p>
  <p><strong>Actual:</strong> Toast reads <em>&quot;Error running command code0.addRepository: Cannot read properties ...&quot;</em> (truncated).</p>
  <p><strong>Status:</strong> Open.</p>
</div>

<figure>
  <img src="{img_uri('bug_001_002_add_repository_errors.jpg')}" alt="BUG-001 and BUG-002">
  <figcaption>Screenshot 1: BUG-001 warning toast, BUG-002 TypeError toast, mixed CodeZero/Code Zero/Code-Zero naming (UX-001), and OpenRouter shown before login.</figcaption>
</figure>

<div class="bug">
  <p><strong>BUG-003: Chat stays bound to home folder (<code>rbhoo</code>) and reports 0 indexed repos despite 144 indexed</strong> &nbsp; (Severity: High | Priority: P1)</p>
  <p><strong>Description:</strong> After restarting VS Code, Chat stayed attached to <code>C:\\Users\\rbhoo</code> instead of <code>flask</code>. Even while the Files sidebar showed <code>flask &middot; cloned &middot; 144 indexed &middot; 15m ago</code>, Chat reported <code>code0__list_repositories</code> returned no indexed repos and spent 31s, 80k tokens, and 7 tools asking where the source code was.</p>
  <p><strong>Environment:</strong> Windows 11, VS Code 1.151.1, Code0 2.3.9, OpenRouter Auto (free).</p>
  <p><strong>Steps:</strong> 1) Add <code>flask</code> so Files shows 144 indexed. 2) Send the repo overview prompt in the existing Chat showing <code>rbhoo</code>.</p>
  <p><strong>Expected:</strong> Chat attaches to the open <code>flask</code> repo and reads <code>pyproject.toml</code> and <code>src/flask/</code>.</p>
  <p><strong>Actual:</strong> Claims index is empty and asks the user where the source folder is.</p>
  <p><strong>Status:</strong> Open. Starting a brand-new Chat bound to <code>flask</code> worked (RT-004 Pass).</p>
</div>

<div class="bug">
  <p><strong>BUG-004: Agent tries shell workaround after blocking its own read on <code>C:\\Users\\rbhoo</code></strong> &nbsp; (Severity: High | Priority: P1)</p>
  <p><strong>Description:</strong> Searching for <code>globals.py</code> in the <code>rbhoo</code> chat triggered a self-block saying <em>&quot;C:\\Users\\rbhoo holds CodeZero's agent profiles, which no tool reads directly.&quot;</em> Right after that, the agent tried running a shell command (<code>where /r</code>) to scan <code>source</code>, <code>Documents</code>, and <code>Downloads</code> under the same folder. Code0 did prompt for approval first, which is good, but it should not try scanning personal folders after blocking itself.</p>
  <p><strong>Environment:</strong> Windows 11, VS Code 1.151.1, Code0 2.3.9, OpenRouter Auto (free).</p>
  <p><strong>Steps:</strong> In a Chat attached to <code>rbhoo</code>, ask Code0 to explain <code>src/flask/globals.py</code>.</p>
  <p><strong>Expected:</strong> Ask the user to open the repository folder instead of scanning user directories.</p>
  <p><strong>Actual:</strong> Prompts to allow <code>where /r C:\\Users\\rbhoo\\source globals.py 2&gt;nul | findstr /i flask; ...</code>.</p>
  <p><strong>Status:</strong> Open.</p>
</div>

<figure>
  <img src="{img_uri('p3_bug004_home_dir_blocked.jpg')}" alt="BUG-004">
  <figcaption>Screenshot 2: Chat bound to rbhoo, Blocked by CodeZero notice, where /r approval popup (BUG-004), truncated label (UX-002), and VS Code 1.151.1 Release Notes tab.</figcaption>
</figure>

<div class="bug">
  <p><strong>BUG-005: Infinite repeating text loop with no auto-stop</strong> &nbsp; (Severity: Critical | Priority: P1)</p>
  <p><strong>Description:</strong> After giving the full path <code>C:\\Users\\rbhoo\\.gemini\\antigravity\\scratch\\code0-qa\\flask</code> and asking for <code>globals.py</code>, Code0 repeated <code>OKI'll read globals.py now.</code> continuously without stopping. I reproduced this 2 out of 2 times. Clicking Stop halted it immediately.</p>
  <p><strong>Environment:</strong> Windows 11, VS Code 1.151.1, Code0 2.3.9, OpenRouter Auto (free).</p>
  <p><strong>Steps:</strong> 1) Send the full path to <code>flask</code> in Chat and ask to read <code>globals.py</code>. 2) Built-in Read returns <code>nothing read</code> (BUG-006). 3) Output repeats endlessly.</p>
  <p><strong>Expected:</strong> Detect repeated text/tool retries and stop automatically with an error message.</p>
  <p><strong>Actual:</strong> Keeps repeating until the user clicks Stop.</p>
  <p><strong>Status:</strong> Open (reproduced 2/2).</p>
</div>

<div class="bug">
  <p><strong>BUG-006: Built-in file reader returns <code>nothing read</code> on valid files</strong> &nbsp; (Severity: Critical | Priority: P1)</p>
  <p><strong>Description:</strong> Even after listing <code>src/</code> and <code>flask/</code>, the built-in reader returned <code>nothing read</code> for <code>pyproject.toml</code> (twice) and <code>globals.py</code>, and 2 of 3 fallback <code>cd</code> commands exited with code 1. This caused the loop in BUG-005.</p>
  <p><strong>Environment:</strong> Windows 11, VS Code 1.151.1, Code0 2.3.9, OpenRouter Auto (free).</p>
  <p><strong>Steps:</strong> Give the full path to <code>flask</code> in the <code>rbhoo</code> Chat and ask it to read <code>pyproject.toml</code> and <code>src/flask/globals.py</code>.</p>
  <p><strong>Expected:</strong> Return the file contents (both are normal UTF-8 files).</p>
  <p><strong>Actual:</strong> Tool trace shows <code>Read pyproject.toml &mdash; nothing read</code> and <code>Read globals.py &mdash; nothing read</code>.</p>
  <p><strong>Status:</strong> Open.</p>
</div>

<figure>
  <img src="{img_uri('bug_005_infinite_loop.jpg')}" alt="BUG-005">
  <figcaption>Screenshot 3: Infinite repeating loop on the right (BUG-005) while the sidebar shows flask cloned and 144 indexed (BUG-003).</figcaption>
</figure>

<div class="bug">
  <p><strong>BUG-007: Post-restart prompt asks for GitHub Copilot CLI despite OpenRouter being shown</strong> &nbsp; (Severity: Medium | Priority: P2)</p>
  <p><strong>Description:</strong> Before restarting VS Code, the Chat footer displayed <code>AI Provider: OpenRouter | Model: Auto (free)</code>. After restart (with no AI CLIs installed), sending a prompt told me to install GitHub Copilot CLI and verify <code>copilot --version</code>. Completing OpenRouter OAuth fixed it.</p>
  <p><strong>Expected:</strong> Ask the user to connect OpenRouter instead of requiring an uninstalled CLI.</p>
  <p><strong>Status:</strong> Workaround verified (RT-003 Pass).</p>
</div>

<div class="bug">
  <p><strong>BUG-008: Functions view fails to name <code>examples/celery</code> and truncates the error</strong> &nbsp; (Severity: Medium | Priority: P3)</p>
  <p><strong>Description:</strong> Inside the Functions tab (<code>7 FEATURES &middot; FLASK/FASTAPI</code>), <code>examples/celery</code> showed a truncated red message: <em>&quot;Could not name this &mdash; OpenRou...&quot;</em> with no way to read the full error or retry.</p>
  <p><strong>Environment:</strong> Windows 11, VS Code 1.151.1, Code0 2.3.9, OpenRouter Auto (free; near 43/50 daily cap).</p>
  <p><strong>Expected:</strong> Name the feature or show the full error cause with a retry option.</p>
  <p><strong>Status:</strong> Open.</p>
</div>

<figure>
  <img src="{img_uri('06b_functions_view.png')}" alt="BUG-008">
  <figcaption>Screenshot 4: Functions tab showing the truncated error on examples/celery (BUG-008) and test folders listed as features (UX-003).</figcaption>
</figure>

<h2>4. Usability Improvements and Feature Requests</h2>
<table>
  <tr><th style="width:10%;">ID</th><th style="width:22%;">Type</th><th>Details</th></tr>
  <tr><td>UX-001</td><td>Usability Improvement</td><td>Product name is spelled three ways across commands and UI: <strong>CodeZero</strong> (17 commands, sidebar, tab), <strong>Code Zero</strong> (5 repo commands, warning toast), and <strong>Code-Zero</strong> (chat welcome text, agent dropdown).</td></tr>
  <tr><td>UX-002</td><td>Usability Improvement</td><td>Sidebar status truncates without tooltip (<code>not indexed by C...</code>), and Chat displays <code>OpenRouter | Auto (free)</code> before OAuth is actually connected.</td></tr>
  <tr><td>UX-003</td><td>Usability Improvement</td><td>Functions tab lists test folders (<code>tests</code> 41 files, <code>examples/tutorial/tests</code> 5 files) and root (<code>.</code> 1 file) as &quot;features&quot;, and labels library <code>src/flask</code> as 7 routes.</td></tr>
  <tr><td>FR-001</td><td>Feature Request</td><td>Check common Windows Git Bash paths (<code>C:\\Program Files\\Git\\cmd\\git.exe</code>) automatically when <code>git</code> is not on PATH.</td></tr>
  <tr><td>FR-002</td><td>Feature Request</td><td>Add an automatic loop detector and token-spend warning before a single turn uses 76k&ndash;80k tokens or hits free-tier caps.</td></tr>
  <tr><td>FR-003</td><td>Feature Request</td><td>Add a repo switcher right in the Chat header (to avoid home-folder binding) and an option to export chat as Markdown.</td></tr>
</table>

<h2>5. Retesting and Regression</h2>
<table>
  <tr><th style="width:9%;">ID</th><th style="width:18%;">Related Issue</th><th>Change Applied &amp; Result</th><th style="width:15%;">Status</th></tr>
  <tr><td>RT-001</td><td>BUG-001 / TC-006</td><td>Added <code>C:\\Program Files\\Git\\cmd</code> to User PATH and restarted VS Code. <code>+ Add a repository...</code> then recognized <code>flask</code>, prompted to share it, and indexed 144 files.</td><td>Pass</td></tr>
  <tr><td>RT-002</td><td>BUG-005 / TC-021</td><td>Repeated the <code>globals.py</code> read with the full path. Hit <code>nothing read</code> and the same infinite loop again; Stop halted it immediately.</td><td>Fail (2/2)</td></tr>
  <tr><td>RT-003</td><td>BUG-007 / TC-005</td><td>Completed OpenRouter OAuth login. Chat stopped asking for GitHub Copilot CLI and connected to Auto (free).</td><td>Pass</td></tr>
  <tr><td>RT-004</td><td>BUG-003 / TC-008, TC-009</td><td>Opened a brand-new Chat bound directly to <code>flask</code> and re-sent Prompt P1. Got accurate folders, Python <code>&gt;=3.11</code>, all 6 runtime deps, extras, and <code>flask.cli:main</code> (53s, 76k tokens, 9 tools).</td><td>Pass</td></tr>
  <tr><td>RT-005</td><td>TC-015, TC-016</td><td>Opened Git Tree, Graph, and Functions after Git PATH fix and indexing. Git Tree and Graph passed; Functions had BUG-008 and UX-003.</td><td>Pass (with notes)</td></tr>
</table>
<p><strong>Regression summary:</strong> Frigga login stayed signed in after restart and VS Code's auto-update to 1.151.1 (REG-001, Pass). The Stop button halted the runaway loop without freezing VS Code (REG-005, Pass). Git Tree and Graph both worked after the PATH fix (REG-006, Pass). The <code>rbhoo</code> Chat index mismatch (REG-002) and <code>globals.py</code> read failure (REG-004) remained broken.</p>

<h2>6. Code0 Usage Reflection</h2>
<p>Here are five examples of how I used Code0 on <code>pallets/flask</code> and what I verified myself:</p>
<ol>
  <li><strong>Windows Git detection (TC-006, BUG-001):</strong> I tried adding the cloned <code>flask</code> repo while Git Bash was not on PATH. Code0 warned it was not a Git repo. I confirmed <code>.git</code> was present in PowerShell and checked <code>dist/extension.js</code>, where <code>u1()</code> catches every error and returns <code>null</code>. Once I added Git Bash to PATH, it added <code>flask</code> right away.</li>
  <li><strong>Repository overview on <code>rbhoo</code> vs. <code>flask</code> chat (TC-008, TC-009, RT-004):</strong> In the default <code>rbhoo</code> chat, asking for an overview spent 31s, 80k tokens, and 7 tools without finding the repo. In a fresh chat bound to <code>flask</code>, it accurately returned top-level folders, <code>pyproject.toml:22</code> (<code>&gt;=3.11</code>), mypy line 127, all 6 core dependencies, optional extras, and <code>flask = &quot;flask.cli:main&quot;</code>. When I verified against the repo, I still caught small mistakes: it wrote <code>json.py</code> (actually a <code>src/flask/json/</code> folder), wrote <code>helpers.*</code>, left out <code>sansio/</code>, and hit <code>exit 1</code> running Linux <code>ls</code> on Windows. That single prompt also used 53s, 76k tokens, and 9 tools, pushing my OpenRouter free limit to <strong>43 of 50 requests</strong>.</li>
  <li><strong>Protected home folder and approval dialog (TC-010, TC-030, BUG-004):</strong> Asking about <code>globals.py</code> in the <code>rbhoo</code> chat made Code0 block its file tool because agent profiles live in <code>C:\\Users\\rbhoo</code>. It then tried running <code>where /r</code> on my personal folders. Pausing for approval before running the command is a good safeguard, though it should not attempt a shell workaround after blocking itself.</li>
  <li><strong>File reading and infinite loop (TC-021, BUG-005, BUG-006):</strong> Even with the exact path to <code>flask</code>, the built-in reader returned <code>nothing read</code> for both <code>pyproject.toml</code> and <code>globals.py</code> (normal UTF-8 files). That caused the model to repeat <em>&quot;OKI'll read globals.py now.&quot;</em> forever until I clicked Stop.</li>
  <li><strong>Git Tree, Graph, and Functions views (TC-015, TC-016):</strong> Once Git was on PATH and <code>flask</code> finished indexing (144 files), these visual tabs were the strongest part of Code0. <strong>Git Tree</strong> matched my exact HEAD commit (<code>49943b5</code> by David Lord), and <strong>Graph</strong> showed real links between <code>flask</code>, <code>sansio</code>, <code>json</code>, and <code>celery</code>. <strong>Functions</strong> mapped <code>examples/javascript</code> well, though it failed to name <code>examples/celery</code> (BUG-008) and listed test folders as features (UX-003).</li>
</ol>
<p class="small">I also tested a fake file and method (Prompt P10: <code>src/flask/auth_middleware.py</code> and <code>Flask.enable_graphql()</code>). Code0 did not make up fake code, which is good, though in that same <code>rbhoo</code> run it also failed to find real files.</p>

<h2>7. Additional Screenshots</h2>
<figure>
  <img src="{img_uri('07_git_tree.jpg')}" alt="Git Tree">
  <figcaption>Screenshot 5 (TC-016 Pass): Git Tree showing main and origin/main at commit 49943b5 (David Lord) with working Git toolbar.</figcaption>
</figure>
<figure>
  <img src="{img_uri('06a_code_graph.png')}" alt="Code Graph">
  <figcaption>Screenshot 6 (TC-015 Pass): Module dependency Graph for flask (144 indexed, 5 nodes, 7 edges, 154 internal edges).</figcaption>
</figure>

</body>
</html>
"""

html_path = OUT / "Code0_QA_Supporting_Documentation.html"
pdf_path = OUT / "Code0_QA_Supporting_Documentation.pdf"
html_path.write_text(html_text, encoding="utf-8")

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
res = subprocess.run(
    [chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
     f"--print-to-pdf={pdf_path}", "--no-pdf-header-footer", html_path.as_uri()],
    capture_output=True, text=True, timeout=60
)
pages = len(re.findall(rb"/Type\s*/Page(?!s)", pdf_path.read_bytes()))
print("Chrome exit:", res.returncode, "| PDF size:", pdf_path.stat().st_size // 1024, "KB | Pages:", pages)
