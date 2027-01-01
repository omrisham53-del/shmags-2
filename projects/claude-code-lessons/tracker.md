# Claude Code Lessons Tracker

**Last Updated:** January 1, 2027

Backlog of lessons/ideas from the 6-hour Claude Code manual, plus meta-lessons that surface organically during regular work sessions (auto-fed by `/save-context`). Add new rows as lessons come up; work them in any order across sessions.

Row colors are HTML, so they only render as color in **VS Code Markdown Preview** (Ctrl+Shift+V) -- viewed as raw text or on GitHub it still reads fine, just without the background tint.

---

## Backlog

<table>
<thead>
<tr>
<th>Date Added</th>
<th>Lesson / Idea</th>
<th>Implies</th>
<th>Status</th>
<th>Notes</th>
</tr>
</thead>
<tbody>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-06</td>
<td>Dry-run the documented first-time-user path literally. Reading the code cannot find this class of bug</td>
<td>Standing practice before shipping anything other people install</td>
<td><strong>Done</strong></td>
<td>Running the chess pipeline as a stranger would (clean <code>git archive</code> copy outside the repo, a different chess.com account, driven through the wizard) found five real bugs that nine sessions of reading and refactoring had all missed. The worst: <code>run_session.py</code> never called <code>clock.py</code>, so a new user got zero rows in the <code>moves</code> table and the entire clock-analysis stage silently produced nothing, for a feature the landing page sells as core. Second time this project has proved the point, after the 2026-12-04 <code>--limit 0</code> bug surfaced the same way. The pattern is to simulate the documented path literally, not an expert's shortcut through it.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-06</td>
<td>A docstring referencing a file that does not exist is a real signal, not a typo</td>
<td>Grep for referenced-but-absent filenames when auditing for shipping readiness</td>
<td><strong>Done</strong></td>
<td><code>drills.py</code> said "see <code>explain_drills.py</code>" and that file had never been created. The code documented an automation nobody had built, and the gap stayed invisible for weeks because a manual workaround (me writing the explanations in-session) hid it. Omri assumed the automation existed, reasonably, because the output did.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-06</td>
<td>Quoted bash heredocs are not literal in this Git Bash setup</td>
<td>Use the Write tool for patch scripts, not <code>python - &lt;&lt;'PY'</code></td>
<td><strong>Done</strong></td>
<td>A <code>\n</code> written inside <code>&lt;&lt;'PY'</code> reaches Python as a real newline, so patch scripts both corrupt what they write (unterminated string literals) and fail to match what they read, with no useful error in either direction. Apostrophes in prose content break them outright. Cost real time this session before the cause was identified. Saved as the <code>windows_bash_heredoc_escapes</code> memory, which also records that <code>scripts/chess/</code> is CRLF while newer files are LF.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-06</td>
<td>When the user asks you to explain a question you posed, the question was probably framed from your model rather than theirs</td>
<td>Answer the mechanism first, then build</td>
<td><strong>Done</strong></td>
<td>Omri was given a three-option choice about drill explanations and replied asking me to explain the question, stating his own assumption: that I generate them from Stockfish analysis. That assumption was half right in the half that mattered (they are engine-grounded, but no code produced them). Explaining the real mechanism collapsed an ambiguous multiple-choice into one clear build, which he had effectively already specified. A question that needs explaining is a signal the options came from my framing, not his.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-11-24</td>
<td>A Claude Artifact exported as a single self-hosted HTML file (downloaded and uploaded to GitHub by hand, e.g. for a Vercel deploy) is not plain HTML -- it's a bundler wrapper around three script tags (<code>__bundler/manifest</code>: every resource as gzip+base64 keyed by UUID; <code>__bundler/ext_resources</code>: a small friendly-id-to-UUID map that becomes <code>window.__resources</code>; <code>__bundler/template</code>: the static shell, rarely needs touching). It can be decoded, edited, and re-packed programmatically without a browser or the original Artifact session</td>
<td>Reusable technique</td>
<td><strong>Done</strong></td>
<td>Surfaced while fixing Omri's real portfolio (portfolio-2.0), which turned out to be exactly this kind of export, uploaded with a literal <code>index.html.html</code> filename bug that likely broke Vercel's homepage detection entirely. Decoded all 25 manifest resources, found the two actual content files (a 10KB <code>shared.jsx</code> content object and a 23KB <code>portfolio-b.jsx</code> page component, sitting alongside 100KB-3MB framework bundles), edited them directly, then re-gzipped/re-encoded only the changed manifest entries -- verified line-by-line that nothing else in the file moved. Used the same mechanism to add a brand-new downloadable resource (a reference-letter PDF) by adding one new UUID + one new ext_resources entry. Full method saved as <code>artifact_bundle_editing</code> memory.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-11-02</td>
<td><code>git log origin/&lt;branch&gt;</code> reads a <strong>local cached remote-tracking ref, not the remote</strong> -- so without a <code>git fetch</code> first it can report "in sync" while the branch is many commits behind, and that false reading turned a working automation into a bogus bug report</td>
<td>Always <code>git fetch</code> before any claim about sync state</td>
<td><strong>Done</strong></td>
<td>Omri opened the session asking whether context had been saved for work he'd left ~12 days earlier. Checked <code>git status</code> (clean) and <code>git log --oneline -1 origin/master</code>, which returned the Oct 21 commit, and reported master as "in sync with origin" plus a flag that the chess Rating Log had stopped updating -- framed as the same silent-failure pattern debugged on 2026-07-13/07-14. Both conclusions were wrong from one root cause: no <code>git fetch</code> had run, so <code>origin/master</code> was this machine's stale Oct 21 cache and local master was actually <strong>17 commits behind</strong>. Querying the live trigger (<code>RemoteTrigger action:"get"</code> then <code>get_run_log</code>) showed the routine had fired Oct 22, 25, 28, 31 and Nov 1, succeeded every run, and appended a row each time including the all-zero ones -- the M6 "always append" fix working exactly as intended. Two automated weekly-review reports (Oct 23, Oct 30) had also been committed and never read; both correctly flagged the HoTake outcome gap. Cost: one wrong diagnosis delivered to Omri with confidence, nearly sending a healthy routine for repair. The fix is mechanical and worth making reflexive -- <code>git fetch</code> first, then compare with <code>git rev-list --left-right --count master...origin/master</code>, and only then say anything about what is or isn't saved. Also note the automation-silently-dead hypothesis was cheap to disprove directly via the trigger API, which is the right first move rather than reasoning from absent commits.</td>
</tr>

<tr style="background-color:#eaeaea;">
<td>2026-10-19</td>
<td>Scheduled cloud routine prompts live ONLY in the claude.ai routines UI and exist nowhere in the repo, so their logic can't be audited, diffed, or recovered -- deleting a routine destroys its behaviour permanently</td>
<td>Repo convention + mirror the prompts</td>
<td><strong>Not Started</strong></td>
<td>Surfaced while auditing the two chess routines: Omri asked what they actually did and the repo couldn't answer. Grep found only the trigger IDs (in <code>decisions/log.md</code> and <code>projects/chess/README.md</code>), no prompt text. Had to reconstruct behaviour from the README description plus <code>git log</code> of the commits they made. Affects every routine, not just chess -- the Friday <code>/weekly-review</code> routine has the same exposure. Suggested fix: a <code>.claude/routines/</code> folder holding one markdown file per routine (prompt + cron + trigger ID), updated whenever a routine changes. Omri is handling this in a separate session; it blocks retiring the bi-weekly chess routine (see <code>projects/chess/learning-system-plan.md</code> M6).</td>
</tr>

<tr style="background-color:#eaeaea;">
<td>2026-10-19</td>
<td><code>CronList</code> only lists cron jobs created via <code>CronCreate</code> in the current session -- it does NOT list scheduled cloud routines, so it returns "No scheduled jobs" even when routines are actively running and committing</td>
<td>Gotcha to remember</td>
<td><strong>Not Started</strong></td>
<td>Hit this directly: called <code>CronList</code> to audit the two chess routines (both demonstrably alive, both had committed within the last 3 days) and got an empty result. The honest way to audit an existing cloud routine from a fresh session is <code>git log</code> on the files it writes, plus whatever description exists in the repo. Compounds the row above -- with no prompt mirroring and no listing tool, a running routine is effectively a black box from inside Claude Code.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-14</td>
<td>save-context should also capture Claude Code meta-lessons (not just project decisions) and feed them here automatically at the end of every session</td>
<td>Skill/Command edit</td>
<td><strong>Done</strong></td>
<td>Added a "Claude Code meta-lessons" extraction category + a tracker-append step to both <code>.claude/skills/save-context.md</code> and <code>.claude/commands/save-context.md</code></td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-14</td>
<td>Want an "AI kill list" -- specific words, phrases, and structural patterns that read as AI slop, banned from all content/output/conversations, not just a vague "sound natural" instruction</td>
<td>CLAUDE.md rule</td>
<td><strong>Done</strong></td>
<td>Expanded <code>.claude/rules/communication-style.md</code>'s old 4-line "Writing Rules" into a full "AI Kill List" section (buzzwords/filler, structural tics, openers/closers), seeded with common AI-tell patterns Omri can edit/trim/add to. Applies everywhere including academic docs, not just casual register. Living list -- keep adding items as they surface.</td>
</tr>

<tr style="background-color:#eaeaea;">
<td>2026-07-14</td>
<td>Nate (course) keeps his AI kill list + general preferences at the GLOBAL Claude Code level (outside any single project) so they apply across all his projects, not just one. Omri currently only uses Claude Code for SHMAGS 2, so project-level (current setup) is correct for now -- but once a second project starts, the kill list + tone/formatting prefs from <code>.claude/rules/communication-style.md</code> should move/copy to a global config so both projects inherit them.</td>
<td>Folder structure / Settings config</td>
<td><strong>Not Started</strong></td>
<td>Mechanism confirmed: Claude Code supports a user-level <code>CLAUDE.md</code> at <code>C:\Users\User\.claude\CLAUDE.md</code> (does not exist yet -- checked 2026-07-14, only settings.json etc. live there). When actioned: move the tone/formatting/AI-kill-list portions of communication-style.md there (not SHMAGS-2-specific business/EA context, which should stay project-local). Trigger: whenever Omri starts a second Claude Code project.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-14</td>
<td>Course covers .env files for keeping secrets (API keys, passwords) out of GitHub. Prompted a full audit of SHMAGS 2 for leaked secrets -- don't just assume .gitignore is correct, actually verify.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Audited and confirmed clean: <code>.env</code> (holds ANTHROPIC_API_KEY) is gitignored and was never committed; scanned all 225 tracked files + full git history for API key/AWS key/GitHub token/private-key patterns, zero real hits (one false positive: "AKIA" substring inside base64 binary data in an old eval artifact). Urban Analytics and Economics Final folders aren't git repos at all, so nothing from them is exposed anywhere. Work-PC situation is separate/already handled (Claude Code online-only, anonymized uploads, no local repo involved).</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-14</td>
<td>Installed the googleworkspace/cli (<code>gws</code>) tool to give Claude Code direct terminal access to Drive/Gmail/Calendar/Sheets/Docs/Slides/Tasks/Chat, on top of the existing Gmail-only MCP connector.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Installed via npm (<code>gws 0.22.5</code>). Installed Google Cloud SDK (winget, <code>Google.CloudSDK</code>) to manage the GCP side. Created new GCP project <code>omri-gws-cli</code>, enabled 44 Workspace APIs. Learned OAuth client creation is NEVER automatable via gcloud, even with the SDK installed -- always requires manual clicks in Cloud Console (consent screen + Desktop OAuth client), regardless of which setup path is chosen. Downloaded <code>client_secret.json</code> to <code>C:\Users\User\.config\gws\client_secret.json</code>, logged in as omrisham53@gmail.com (had to add self as a Test User under Audience since the consent screen defaults to Testing mode -- even the project owner isn't auto-whitelisted). Verified working with a live Drive files list call. gws is now usable from Bash/PowerShell directly.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-14</td>
<td>gws OAuth consent screen is in Testing mode, which caps refresh tokens at 7 days -- re-login (<code>gws auth login</code>) will be needed roughly weekly until/unless the app is published to Production.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Fixed 2026-07-17: no full Google verification needed for personal single-user use -- just clicked <strong>Publish App</strong> in Cloud Console (OAuth consent screen -> moves Testing -> In Production), which lifts the 7-day cap since the app owner/sole user just clicks through the one-time "unverified app" warning. Re-ran <code>gws auth login</code> after publishing (old token still carried the 7-day expiry, had to get a fresh one). Verified live with <code>gws gmail users getProfile</code>. No more weekly re-login needed.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-14</td>
<td>VS Code has useful default-behavior settings worth tuning: whether new Claude Code sessions open as terminal vs. panel view, and whether .md files default to rendered Preview vs. raw source editor.</td>
<td>Settings config</td>
<td><strong>Done</strong></td>
<td>Added <code>claudeCode.useTerminal</code> and <code>workbench.editorAssociations</code> (<code>"*.md": "vscode.markdown.preview.editor"</code>) to the global VS Code <code>settings.json</code> (<code>%APPDATA%\Code\User\settings.json</code>). Omri doesn't edit markdown by hand, so applied globally rather than scoped to one file; to edit a file when needed, right-click tab -&gt; Reopen Editor With -&gt; Text Editor.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-14</td>
<td>gws can build a full, styled Google Slides deck (diagrams, icons, charts, terminal mockups, custom color system) directly from a plain-English brief -- not just read/write data in existing files.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Built a 9-slide visual deck for Itai entirely through <code>gws slides presentations batchUpdate</code> (native shapes/lines/text boxes, no manual Slides editing). Gotcha: object IDs in createShape/createLine/createSlide requests must be 5+ characters or the whole batchUpdate call fails validation. Workflow: generate batch JSON with a small Python helper script, apply via gws, pull thumbnails back via <code>getThumbnail</code> to visually verify and catch layout collisions before calling it done. Reusable pattern for any future deck request.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-14</td>
<td>General principle: OS-level installs and credential storage are portable across AI tools; anything scoped to one tool's own session is not. Checked whether switching from Claude Code to a different tool (e.g. Codex) would mean reconnecting gws from scratch.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Confirmed gws's OAuth credentials live at <code>C:\Users\User\.config\gws\</code> (encrypted file + OS keyring), and both <code>gws</code> (npm) and <code>gcloud</code> (winget) are registered on the permanent Windows user-level PATH (verified straight from the registry, not just the current shell). None of that state lives inside Claude Code or this repo's <code>.env</code> -- any new tool that can run shell commands opens a fresh process, reads the same PATH, and finds gws already authenticated. The only session-scoped thing was manually exporting the Cloud SDK path inside already-running Bash calls, which a brand-new terminal never hits. Takeaway for future tool setups: prefer real OS-level installs + OS-level credential storage over anything sandboxed to one tool's session, so switching tools later never requires redoing auth.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-17</td>
<td>Portal-gated document sites (e.g. environdec.com's EPD/PCR library) often expose a direct file-download API endpoint discoverable via WebFetch on the library page, even when the site's own UI walks you through account registration first.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Used this to source real EPD + PCR PDFs for the LCA final assignment directly via <code>curl</code> against <code>api.prod.environdec.com/.../Documents</code> -- skipped the manual portal signup the assignment brief walked through entirely. Reusable pattern for future academic research on similar registries.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-17</td>
<td>The Read tool's PDF extraction pulls the underlying embedded text, not a rendered image -- so hidden white-on-white or off-page prompt-injection text (the AI-trap pattern from HW3 in May) would surface in the extracted content exactly like visible text.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Confirmed this is a reliable way to scan a document for that specific trap type, not just a formality -- reading a PDF with Read IS the trap check, no separate step needed. Used to clear 4 LCA source PDFs this session.</td>
</tr>

<tr style="background-color:#eaeaea;">
<td>2026-07-17</td>
<td>The Bash tool's sandboxed shell can report the wrong timezone for "what time is it" (returned JST instead of Israel time this session) -- don't trust the sandbox system clock for the user's local time, ask directly instead.</td>
<td>Habit-workflow</td>
<td><strong>Not Started</strong></td>
<td>Worked around it this session by just asking Omri directly. No fix needed, just a standing habit to remember.</td>
</tr>

<tr style="background-color:#eaeaea;">
<td>2026-07-17</td>
<td>gcloud CLI (installed 2026-07-14 per that session's decision log entry, confirmed on the permanent Windows PATH) was not found in this session's Bash or PowerShell when trying to check the gws OAuth consent screen's publishing status.</td>
<td>Habit-workflow</td>
<td><strong>Not Started</strong></td>
<td>Worked around it by just doing the fix manually in Cloud Console instead (which was needed anyway, per the standing "OAuth changes require manual clicks" lesson). Open question whether this is a one-off session quirk or a real PATH-persistence gap worth investigating if it recurs.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-21</td>
<td>Editing a .docx with python-docx fails with a <code>PermissionError</code> if the file is currently open in Word -- the <code>~$filename.docx</code> companion file is the tell.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Hit this mid-session writing script edits into an open <code>script.docx</code>. Fix: check for the <code>~$</code> lock file (or just try the write and catch the <code>PermissionError</code>) and ask the user to close the file rather than forcing it. Retried successfully once Omri closed Word -- no data lost.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-21</td>
<td>gws gmail +send's <code>-a</code>/<code>--attach</code> rejects any file path that resolves outside the current working directory, even a legitimate absolute path to a real file.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Had to <code>cp</code> the target file (from an unrelated folder outside the repo) into the repo's cwd before attaching, then <code>rm</code> it right after sending so it doesn't linger as an untracked file. Reusable pattern: always stage external attachments into cwd first when using <code>gws gmail +send</code>.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-21</td>
<td>Edge headless (<code>--headless=new</code>) was unreliable in this sandboxed Bash environment for capturing a real webpage screenshot -- silent failures and profile-lock collisions across repeated calls even with a fresh <code>--user-data-dir</code>; switching to Chrome headless with a fresh <code>--user-data-dir</code> per call worked reliably on the first try.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Also: screenshot output height caps around ~1200-1250px regardless of a taller <code>--window-size</code> request, so capturing a full article requires cropping the region of interest with PIL afterward rather than one tall screenshot. Used to capture the real Calcalist article headline for a presentation deck instead of a mockup.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-21</td>
<td>python-pptx can build a fully custom deck locally, and gws can convert it to a native (editable) Google Slides file on upload by setting the target mimeType in <code>--json</code> metadata alongside <code>--upload</code>/<code>--upload-content-type</code> set to the source PPTX mimetype.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td><code>gws drive files create --upload deck.pptx --upload-content-type application/vnd.openxmlformats-officedocument.presentationml.presentation --json '{"mimeType":"application/vnd.google-apps.presentation",...}'</code> triggers Drive's real conversion, not just an uploaded static file. To iterate, <code>gws drive files update --upload</code> on the same fileId overwrites content in place, keeping the same shareable link. Complements the 2026-07-14 batchUpdate-based deck lesson -- this path is better when layouts need pixel-precise custom positioning (color-coded cards, big stat callouts, embedded real images/charts) that's easier to lay out in python-pptx than via repeated batchUpdate calls. Verified rendering via <code>getThumbnail</code> per slide before delivering, same as the 07-14 pattern.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-21</td>
<td>Building a submission-ready .docx from a markdown draft is reliable via a custom python-docx script tailored to the doc's own structure, but the conversion should be visually verified, not just trusted from the generation code.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Verification pipeline: render the .docx to PDF via Word COM automation (<code>win32com.client.Dispatch('Word.Application')</code>, <code>doc.SaveAs(pdf_path, FileFormat=17)</code>), then rasterize pages with PyMuPDF (<code>fitz</code>) since poppler/pdftoppm isn't installed in this environment and the Read tool's built-in PDF-page rendering depends on it. This caught a real leftover em dash on the cover page that reviewing the conversion script alone would have missed. Used for the Final LCA assignment; script at <code>research/academic/final-lca-assignment/md_to_docx.py</code>.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-21</td>
<td>The dataviz skill is framed around interactive HTML/web charts, but its core method (pick the form by job, fixed categorical hue order per role and never cycled, one-axis rule, legend placement, no rainbow) applies directly to static matplotlib charts embedded in an academic Word/PDF document too.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Used the skill's reference palette for the LCA assignment's charts: a fixed blue/green categorical pair for Interbeton/JSW across every comparison chart, and a highlight-vs-context two-color scheme (orange vs. muted gray) for the market-cap charts.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-21</td>
<td>Matplotlib pie-chart leader-line labels need explicit anti-overlap placement for small/adjacent wedges: assign each label an evenly spaced target position (top-to-bottom per left/right side) rather than placing it proportional to the wedge's own angle.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Without this, labels for thin slices sitting close together in angle (e.g. two companies each under 3% of the total) visually collide. Fixed overlapping company-name labels in two market-cap pie charts for the LCA assignment this way.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-22</td>
<td>Before drafting a status/data-request message about a living artifact (a model, a spreadsheet), open the actual file and read its own status markers rather than trusting the project notes. Reading the tax model's cell fill colors via openpyxl (yellow = awaiting data, orange = to verify, green/peach = settled) revealed the notes had drifted: electric steam was dropped and fuel prices were already sourced. The live file is the source of truth; notes go stale.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Caught two would-be errors in the Rafi email (asking for data we already had / for a technology no longer in the model). openpyxl exposes both cell values and fill fgColor.rgb, so a color-coded legend in a workbook is machine-readable, not just visual.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-24</td>
<td>A skill file can exist in <code>.claude/skills/</code> with correct frontmatter (e.g. <code>grill-me.md</code>) yet not appear in a given session's "available skills" system-reminder listing.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Wanted to run the Through the Gap brainstorm via the grill-me skill's discovery-interview process, but it wasn't in this session's skill listing. Rather than risk an invalid <code>Skill</code> tool call, found the file directly with Glob, read its instructions, and followed the same one-question-at-a-time/checkpoint-to-file method manually without invoking the Skill tool. Worked fine -- a skill's *content* is just a markdown file you can read and follow even if the harness didn't surface it as invocable that session.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-25</td>
<td><code>gws calendar +insert</code> (the simple helper) has no recurrence option -- creating a recurring weekly event requires the raw <code>gws calendar events insert --json</code> command with an explicit <code>recurrence: ["RRULE:FREQ=WEEKLY;BYDAY=..."]</code> field, and that raw command also needs <code>--params '{"calendarId":"primary"}'</code> explicitly (unlike the helper, which defaults it).</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Used <code>--dry-run</code> first to validate the request body before actually inserting. Created two real recurring events this way (Window Winners Tuesday/Friday work blocks) on Omri's primary calendar.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-25</td>
<td>CSS custom properties (<code>var(--x)</code>) do NOT resolve inside SVG presentation attributes (<code>fill=</code>, <code>stroke=</code>, <code>font-family=</code>) -- they only work in a CSS/<code>style</code> context. Using them as attribute values fails silently and falls back to defaults.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Caught while building the Itai Vol.2 HTML deck -- every inline-SVG illustration rendered black because colors were set as <code>fill="var(--ember)"</code>. Fix: use literal hex/values (or inline <code>style="fill:var(--x)"</code>) in SVG attributes; keep <code>var()</code> for the stylesheet only. Verified with a grep for <code>="var(--</code> after replacing.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-25</td>
<td>An SVG <code>&lt;pattern patternUnits="userSpaceOnUse"&gt;</code> tiles from the SVG coordinate origin (0,0), NOT from the position of the element it fills. A checkerboard/grid rect placed at arbitrary coords renders off-phase.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Chess pieces "sat between squares" because the board rect was at x28/y38 (28 mod 18 = 10px off the tile grid). Fix: align the filled rect's origin to a multiple of the tile size so the squares line up, then place pieces on true cell centers.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-25</td>
<td>Public sharing of claude.ai Artifacts is blocked on Omri's account ("This version can't be shared publicly", persists after republishing a fresh version). An artifact URL can't be opened by anyone but Omri.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Blocked delivery of the Vol.2 deck to Itai. Workaround: email the underlying self-contained HTML file as an attachment (works offline in any browser), not the artifact link -- also honors Omri's "no Google Slides" preference for the Itai decks. gws quirk: stage the file into cwd before <code>+send -a</code>. Saved as the <code>artifact_sharing_blocked</code> memory.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-25</td>
<td>gws Gmail message search/read syntax: list is <code>gws gmail users messages list --params '{"userId":"me","q":"...","maxResults":N}'</code> (there is no <code>--q</code> flag, and <code>gws gmail messages list</code> is invalid); read a message with <code>gws gmail +read --id &lt;ID&gt; --headers</code>. Helpers: <code>+send / +read / +triage / +reply / +forward</code>.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Used to find Itai's email address (itaikrymolowski@gmail.com) from prior sent mail before sending the Vol.2 deck. Reinforces the known <code>+send -a</code> cwd-staging quirk for attachments.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-26</td>
<td>LibreOffice (soffice) is broken in this cloud sandbox -- it fails to load even a trivial 3-cell xlsx, not just complex ones -- so there is no live Excel recalculation available here. When a formula's correctness needs verifying, replicate the calculation logic independently in Python rather than trusting an unverifiable recalc.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Confirmed by testing on both the real tax-incentive model and a freshly-created 3-cell test file, ruling out the model file itself as the cause. Independent Python replication of the model's NPV/payback logic caught the additionality finding and verified the payback formulas were correct before trusting them.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-26</td>
<td>Excel array-formula matrix trick for cumulative sums: SEQUENCE(n) already returns a column vector by default, so wrapping it in TRANSPOSE() flips it to a row and breaks the implicit broadcast against a row vector (needed to build a triangular matrix via MMULT for a cumulative-crossover calculation). Use SEQUENCE(n,1) directly instead of TRANSPOSE(SEQUENCE(n)).</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>The Claude Excel extension building the payback-period formula caught and fixed this itself (diagnosed rather than patched blind), confirming with LET/SEQUENCE/MMULT/dynamic arrays all being available in that Excel version.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-07-26</td>
<td>reportlab's ListFlowable with bulletType='bullet' does not decode an HTML entity (e.g. &amp;bull;) passed as the 'start' parameter -- it renders as literal text smashed into the list item. Pass bulletText='&bull;' directly on the Paragraph object instead for reliably-rendered bullet lists.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Caught by rendering the PDF to an image with PyMuPDF and visually inspecting it before delivering -- the literal "&amp;bull;" text was overlapping the first word of every bullet. Fixed by switching to per-Paragraph bulletText and verifying the re-render.</td>
</tr>

<tr style="background-color:#eaeaea;">
<td>2026-07-26</td>
<td>This cloud/web Claude Code session only has Gmail and Notion connectors available (checked via ListConnectors) -- no Google Drive, unlike the local work-PC setup which has the gws CLI for full Workspace access. Uploading a file to Drive from this cloud session isn't directly possible; the workaround is emailing it via Gmail (one-click Save to Drive from there) or connecting a dedicated Drive connector.</td>
<td>Settings config</td>
<td><strong>Not Started</strong></td>
<td>Flagged to Omri rather than assumed; he hasn't yet chosen email-to-self vs. connecting Drive properly for this session.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-08-03</td>
<td>Excel's own AutoCorrect silently converts <code>--</code> (double hyphen) into a real em dash (—) when a cell is edited further -- the repo-wide no-em-dash convention of writing <code>--</code> as a substitute backfires specifically in .xlsx deliverables, since the file itself ships clean but violates the rule the moment Omri edits it in Excel.</td>
<td>CLAUDE.md rule</td>
<td><strong>Done</strong></td>
<td>Caught on <code>chiller-market-sizing.xlsx</code> -- verified the delivered file had zero em/en dash characters (grepped every cell), so the conversion happened client-side during Omri's own editing. Added an Excel-specific exception to the Kill List in <code>.claude/rules/communication-style.md</code>: use <code>:</code> for header/label separators or <code>&nbsp;-&nbsp;</code> (single hyphen, spaced) for inline asides in any future xlsx build, never <code>--</code>.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-08-08</td>
<td>Once Omri hand-edits a file I generated, that file becomes the source of truth -- regenerating from the source script/markdown silently destroys his work. Always diff first, then patch his file rather than rebuilding it. Assume his verbal list of edits is incomplete.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Near miss on the Final Sustainability Project docx. He mentioned filling in the instructor names; diffing turned up <strong>four further changes he never mentioned</strong> (two wording fixes, a retitled section, a deleted paragraph). Regenerating to add the appendix would have reverted all of it, likely unnoticed until after submission. Fix applied both ways: appended to his file, synced <code>draft.md</code> backwards, reproduced his logo + instructor names inside the generator, and added a warning header to <code>md_to_docx.py</code>. Saved as the <code>feedback_regenerating_edited_files</code> memory.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-08-08</td>
<td>Backticks inside a <code>bash -c</code> / heredoc command trigger shell command substitution and silently delete the enclosed text. Hit twice in one session, both times swallowing Hebrew filenames wrapped in markdown code ticks.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>First occurrence blanked a Hebrew report name mid-sentence in <code>today.md</code>; second aborted a tracker edit outright. Neither raised a visible error beyond a stray "command not found". Rule going forward: for any text containing backticks, use the <strong>Edit tool</strong>, or a <code>python - &lt;&lt;'PY'</code> heredoc with a <em>quoted</em> delimiter, never inline <code>python -c "..."</code>.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-08-08</td>
<td>Visual verification needs enough resolution to actually verify. Rasterizing a Hebrew PDF at ~105 dpi made correct RTL text look reversed and nearly produced a false bug report.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Concluded twice that the RTL layout was broken; re-rendering the same page at 230 dpi showed it was correct all along. Reliable cross-check: extract the PDF text layer (<code>page.get_text()</code>) to a UTF-8 file -- if the stored string reads correctly the document is fine and the apparent mirroring is a preview artifact. Folded into the <code>hebrew_academic_rendering</code> memory along with the note that poppler/<code>pdftoppm</code> is absent, so PyMuPDF is the only rasterization path.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-08-08</td>
<td>Doing a skill's job from memory instead of invoking the skill loses the parts of it that aren't top of mind. Freelancing <code>/save-context</code> covered 3 of its 5 steps.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Omri noticed and asked directly. I had updated <code>decisions/log.md</code>, <code>today.md</code> and pushed, plus project trackers the command doesn't even specify -- but skipped the memory-file update and this very lessons tracker, and produced no structured report. The command's value is that it is a checklist that does not forget. Rule: when a skill exists for the task, invoke it rather than reproducing it from memory, even when the work feels already done.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-10-19</td>
<td>A Claude Code session running elsewhere (Omri called it "the online version") made a real decision (drop Ireland, book two Portugal anchors) and left zero trace in this repo -- no commit, no branch, nothing to pull. It only surfaced because Omri mentioned it out loud days later. A second instance (a "court postponement" session) left only an automated date-bump commit, nothing substantive.</td>
<td>Harness-quirk</td>
<td><strong>Done</strong></td>
<td>Root cause found in <code>.claude/hooks/merge-to-master.sh</code> (the Stop hook that auto-merges remote-session branches into master): it only merges commits that are already ahead on <strong>origin's</strong> copy of the session branch. A remote session that edits a file but never runs <code>git commit</code> -- or commits locally but the commit never reaches origin before the ephemeral sandbox is torn down -- produces an "ahead=0" read with no warning at all. Fixed by making the hook autosave: every Stop event now commits any uncommitted changes itself (<code>git add -A</code> + commit if the tree is dirty) and explicitly pushes the current branch before checking what's ahead, so a forgotten commit can no longer be the failure point. Residual risk: this still can't save work if the sandbox dies mid-turn before Stop fires, and it does nothing for a plain claude.ai chat with no repo connection at all -- Omri wasn't sure which surface he'd used, so can't rule that out for these two incidents. Logged in <code>decisions/log.md</code> 2026-10-19 and noted in CLAUDE.md.</td>
</tr>

<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-10-19</td>
<td>A skill only registers if it is a FOLDER containing SKILL.md. A flat <code>.claude/skills/foo.md</code> does not register even with valid YAML frontmatter -- confirmed this session: assignment/, dnd-session-prep/ and skill-creator/ (all with SKILL.md) were available, while grill-me.md and job-tracker.md (flat, both with correct frontmatter) were not. Refines the 2026-05-26 lesson: frontmatter is necessary but not sufficient, the layout is the real requirement.</td>
<td>Skill (new or edit)</td>
<td><strong>Not Started</strong></td>
<td>Fix is trivial: <code>grill-me.md</code> -> <code>grill-me/SKILL.md</code>, same for job-tracker. Cost of not fixing it: /grill-me cannot be invoked via the Skill tool, it has to be read and followed by hand (which is what happened this session).</td>
</tr>

<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-10-19</td>
<td>Genuinely global preferences (the AI Kill List, communication style, who Omri is) are trapped in SHMAGS 2's project CLAUDE.md, so they silently do not apply in any other repo. They belong in user-level <code>~/.claude/CLAUDE.md</code> so every project inherits them.</td>
<td>CLAUDE.md rule</td>
<td><strong>Not Started</strong></td>
<td>Surfaced while planning the HoTake hackathon repo, which has to live outside SHMAGS 2 as a public repo. Same logic applies to any skill worth having everywhere (<code>~/.claude/skills/</code>).</td>
</tr>

<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-10-19</td>
<td>Memory is keyed per project directory path (<code>~/.claude/projects/&lt;slug&gt;/memory/</code>), so opening a new project folder starts with empty memory. Mitigation: run Claude Code from the new repo with SHMAGS 2 added as an additional working directory, rather than copying memories around.</td>
<td>Habit-workflow</td>
<td><strong>Not Started</strong></td>
<td>Relevant to every future out-of-repo project (HoTake, portfolio, Economics Final).</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-13</td>
<td><strong>Playwright 1.64 and Chromium are installed on this machine and usable for any page, not just the chess drill board.</strong> That means real page loads, client-side-rendered content, and screenshots are available as a general capability. Verified live job postings, read a Canva design the editor would not expose as text, and tested URLs that block fetch tools.</td>
<td>Capability</td>
<td><strong>Done</strong></td>
<td>Built <code>scripts/verify_posting.py</code> off the back of it. Installed originally for the M3 drill-board testing (2026-10-21) and then forgotten about as a general tool.</td>
</tr>

<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-12-13</td>
<td><strong>Check what tooling is actually available before declaring something impossible.</strong> Told Omri the Probably Good advising form could not be read because it is a JavaScript-rendered Airtable embed, and asked him to paste the questions. Playwright was installed the whole time and would very likely have rendered it. Discovered the capability an hour later, for an unrelated reason.</td>
<td>Habit-workflow</td>
<td><strong>Not Started</strong></td>
<td>The honest failure was not the missing capability, it was not checking. Worth a standing habit: before saying "no tool can do this", enumerate what is installed.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-13</td>
<td><strong>Backticks inside <code>python -c "..."</code> run through Bash get command-substituted and silently delete the quoted text.</strong> Mangled four spans of a committed markdown file into empty strings, which only surfaced because the harness echoed the diff back. Related to the known heredoc-escape gotcha but a distinct mechanism.</td>
<td>Gotcha</td>
<td><strong>Done</strong></td>
<td>Fix: write edit scripts with the Write tool and run them as files, which is already the rule from <code>windows_bash_heredoc_escapes</code>. Extend that rule to cover any inline <code>-c</code> string containing backticks or <code>$</code>.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-13</td>
<td><strong>A search-result snippet is not evidence that a job posting exists.</strong> Snippets carry neither the posting's date nor its status. Three of the first batch surfaced to Omri were dead, three years stale, or not actually open, and he had to check each himself.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Fixed properly rather than promised: <code>scripts/verify_posting.py</code> separates DEAD (4xx or an expiry banner) from STALE (page states its own age, over 90 days) from SUSPECT. The STALE check exists because some Israeli boards serve three-year-old listings at HTTP 200 with no banner. Saved as the <code>feedback_verify_postings</code> memory.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-14</td>
<td><strong>Do not strip a token out of prose with a regex.</strong> Removing the M0-M6 milestone labels with a blind pattern left wreckage across nine files: "Batch driver for works through games", "Gated on verdict", "Resolved the same way resolved it". The diff stat looked harmless (23 insertions, 25 deletions) because a trailing-whitespace cleanup in the same pass inflated the line counts and hid the real damage.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Reverted and redone as explicit per-sentence rewrites. Two habits worth keeping: when a bulk edit touches prose, rewrite the sentence rather than deleting the token; and read <code>git diff -w</code> content, not the stat line, before trusting a mechanical edit.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-15</td>
<td><strong>A script is not automation. If something should happen every time X happens, it needs a hook.</strong> Omri asked for the portfolio CV update to be automated. A one-command script was built, which removed the fiddly part but still depended on someone remembering to run it, which was the actual failure being fixed. He had to ask a second time before the trigger got built.</td>
<td>Settings config</td>
<td><strong>Done</strong></td>
<td><code>.claude/hooks/sync-portfolio-cv.py</code> added as a second <code>Stop</code> hook beside <code>merge-to-master.sh</code>. Hashes the newest export, exits silently when unchanged, swaps and pushes otherwise. The general rule: when the ask is "every time we do X", stop at a script only if the trigger is genuinely impossible.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-15</td>
<td><strong>Make a hook testable with env overrides before wiring it in.</strong> Proving the sync hook worked meant publishing a CV to a live public site, which is not something to test by trying it.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Added <code>CV_SYNC_GLOB</code>, <code>CV_SYNC_PORTFOLIO</code>, <code>CV_SYNC_STATE</code> and <code>CV_SYNC_DRY_RUN</code>, then ran all four branches against a scratch copy carrying a deliberately stale CV. Real repo confirmed untouched with <code>git status</code> afterwards. Worth doing for any hook with an outward-facing side effect.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-15</td>
<td><strong>A "confirmed working" claim in a commit message needs to name who confirmed it and how.</strong> Commit <code>a616257</code> (2026-11-24) changed the portfolio's LinkedIn URL and described it as matching "Omri's confirmed-working link". It was backwards, and the portfolio served a dead profile link for three weeks while its URL went into job applications. LinkedIn returns HTTP 999 to automated checks, so no later session could have caught it by testing.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Fixed, and the working form recorded in the <code>cv_canva_english</code> memory. The rule generalises: when a fact can only be verified by a human, write down that a human verified it, or the claim decays into an unfalsifiable assertion that outranks later evidence.</td>
</tr>

<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-12-15</td>
<td><strong>jq is not installed in this Git Bash environment</strong>, so the standard hook-validation step from the <code>update-config</code> skill fails with exit 127.</td>
<td>Other</td>
<td><strong>Not Started</strong></td>
<td>Worked around by validating <code>settings.json</code> with a short Python script instead, which also printed every hook per event so nothing silently got dropped in the merge. Installing jq would make the documented path work, but the Python check is arguably better output anyway.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-27</td>
<td><strong>A Canva design can be read without an export by swapping the share URL to <code>/view</code>.</strong> A <code>canva.link/&lt;id&gt;</code> share link redirects to <code>/edit</code>, which sits behind a Cloudflare challenge and a login, so Playwright gets "Just a moment..." and WebFetch gets nothing.</td>
<td>Tooling</td>
<td><strong>Done</strong></td>
<td>Take the design URL the redirect lands on and replace the trailing <code>/edit?...</code> with <code>/view</code>, then render with Playwright. Loads publicly and yields the full text. Used to review a CV that had not been exported yet. Recorded in the <code>cv_canva_english</code> memory.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-27</td>
<td><strong>PDF text extraction silently removes hyphens at line breaks, which can make a correct URL look wrong.</strong> An exported CV appeared to carry the dead <code>omrishamgar-7112b32b6</code> LinkedIn URL when the real string was the working <code>omri-shamgar-7112b32b6</code>, wrapped across two lines.</td>
<td>Tooling</td>
<td><strong>Done</strong></td>
<td>Dehyphenation heuristics treat a trailing hyphen at a line break as soft and drop it, which is right for prose and wrong for URLs. Check <code>page.get_text("dict")</code> spans rather than concatenated text. Cost a false alarm on a link that had already caused a real three-week outage on the portfolio, so the instinct to check was right and the method was not.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-27</td>
<td><strong>The gws CLI needs every path parameter inside <code>--params</code> JSON, and Hebrew output needs <code>PYTHONIOENCODING=utf-8</code>.</strong> There is no <code>--q</code> flag; <code>userId</code> must be passed explicitly; and <code>metadataHeaders</code> is accepted but ignored.</td>
<td>Tooling</td>
<td><strong>Done</strong></td>
<td><code>gws gmail users messages list --params '{"userId":"me","q":"...","maxResults":80}'</code>. Message bodies need the charset read off the part's own Content-Type, since Israeli senders use windows-1255 and decoding as UTF-8 returns mojibake. Without <code>PYTHONIOENCODING=utf-8</code> the console encoder is cp1255 and throws on emoji. Reusable script pattern kept in the session scratchpad.</td>
</tr>

<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-12-27</td>
<td><strong>The laptop's clock was still on Thailand time (+0700) after returning to Israel</strong>, so every local timestamp in <code>ls</code>, <code>stat</code> and <code>date</code> read seven hours ahead and a file saved minutes earlier looked like it came from the future.</td>
<td>Other</td>
<td><strong>Not Started</strong></td>
<td>Caught by cross-checking a Downloads mtime against Gmail's <code>internalDate</code>, which disagreed by exactly seven hours. Omri fixed it later the same day. Worth a standing habit: when local file times and server-side times disagree by a round number of hours, suspect the timezone before suspecting the data. Note <code>TZ=Asia/Jerusalem</code> silently falls back to GMT in this Git Bash because the tzdata entry is absent.</td>
</tr>

<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-12-27</td>
<td><strong>A repo-level sync hook cannot see a capture surface that is not the repo.</strong> Three weekly reviews flagged <code>scripts/sync_jobs.py</code> as unused cruft, when it is actually the missing link between Omri's phone-captured Notion job board and the desktop.</td>
<td>Workflow</td>
<td><strong>Not Started</strong></td>
<td>Needs a <code>NOTION_TOKEN</code> in <code>.env</code> plus the integration added through the board's Connections menu. Also needs an append-only mode written before <code>pull</code> is ever safe, since <code>write_tracker()</code> regenerates <code>tracker.md</code> from scratch and would destroy the prose notes. Generalisable: before calling an unused script cruft, ask what gap it was built to close and whether that gap still exists. Recorded in the <code>notion_job_board</code> memory.</td>
</tr>

</tbody>
<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-12-27</td>
<td>A read-modify-write on a repo file can silently lose an edit when another process is writing the same file in the same session. Two sequential python edits to today.md: the first added an entry to Today's Completed, then the file was rewritten concurrently with the day's other work, and the second edit read the new version and wrote it back, dropping the first entry with no error anywhere.</td>
<td>Workflow</td>
<td><strong>Not Started</strong></td>
<td>Caught only because git diff was reviewed before committing and showed content nobody in this session had written. Habit to adopt: after any scripted edit to a shared file such as today.md or a tracker, grep the file for the string just inserted rather than trusting the success message, and read git diff before commit rather than after. The Edit tool would have failed loudly here instead of overwriting, so prefer it over whole-file rewrites on files a hook may touch.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-12-28</td>
<td>A Google account password change revokes OAuth refresh tokens for every connected app at once. The Gmail MCP connector returned only a generic "token expired", which I reported at face value and told Omri to reconnect. It kept failing. Omri asked whether his password change could be the cause, and the gws CLI answered it in one call: invalid_grant, Token has been expired or revoked.</td>
<td>Auth</td>
<td><strong>Done</strong></td>
<td>When one auth path fails with a vague message and a second independent path to the same account exists, test the second one before advising a fix. A generic expiry message and a revocation look identical from the connector and need completely different responses. Reconnecting the connector alone would never have fixed the CLI.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-12-28</td>
<td>The gws CLI is an npm shim, so Python subprocess cannot launch it on Windows without shell=True; bare subprocess.run(["gws", ...]) raises FileNotFoundError WinError 2. Separately, Gmail attachment IDs are very long and an attachmentId truncated for display returns a 400 "Invalid attachment token".</td>
<td>Tooling</td>
<td><strong>Done</strong></td>
<td>Both cost a round trip today. Use shell=True for npm-installed CLIs on Windows. Never truncate an identifier that will later be passed back to an API, even in debug output, because the truncated value gets copied.</td>
</tr>

<tr style="background-color:#eaeaea;">
<td>2026-12-28</td>
<td>Canva /view pages do not reach networkidle reliably. The 2026-12-27 lesson said to render with Playwright, and that worked once, then timed out at 70s on the next run.</td>
<td>Tooling</td>
<td><strong>Not Started</strong></td>
<td>Use wait_until="domcontentloaded" plus a poll for known page text, rather than networkidle, on any heavy SPA. Script kept in the session scratchpad; worth promoting to scripts/ if Canva checks keep recurring.</td>
</tr>

<tr style="background-color:#eaeaea;">
<td>2026-12-28</td>
<td>Git Bash /tmp and Windows Python /tmp are different directories. A curl writing to /tmp/file followed by Python reading /tmp/file fails with FileNotFoundError, and a Python open('/tmp/x','w') followed by a bash read does too. Hit twice today.</td>
<td>Tooling</td>
<td><strong>Not Started</strong></td>
<td>Always use an explicit absolute path, such as the session scratchpad, when a bash command and a Python script share a file.</td>
</tr>

<tr style="background-color:#eaeaea;">
<td>2026-12-28</td>
<td>Files written with io.open(path, 'w') on Windows get CRLF, so a bash while-read loop over such a file carries a trailing carriage return into the variable and breaks the next command. Surfaced as a Python SyntaxError on an "unterminated string literal".</td>
<td>Tooling</td>
<td><strong>Not Started</strong></td>
<td>Do the whole job in one script rather than piping identifiers from Python into a bash loop. Related to the existing heredoc-escapes entry, which also bit today: a quoted heredoc ate the backslashes in a Windows path patch, and the fix was again to use the Write tool for the patch script.</td>
</tr>

<tr style="background-color:#d4f4dd;">
<td>2026-12-28</td>
<td>Dry-run modes must not write state. The portfolio CV sync hook recorded the export as synced during a dry run, which would have made the next real run short-circuit and leave the live site stale forever with no error anywhere.</td>
<td>Design</td>
<td><strong>Done</strong></td>
<td>Generalises beyond this hook: any no-op or rehearsal mode has to skip every side effect, not just the visible one. Found only because a dry run was executed before the real run, which is now the habit worth keeping for anything that pushes.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-30</td>
<td>A style rule written only in English does not catch violations in another language. The banned contrast construction was in the Kill List and in memory, and I still used it three times in Hebrew (זה לא X, זה Y) and twice in the imperative form (A, not B), because my self-check was scanning for the English phrasings.</td>
<td>Writing</td>
<td><strong>Done</strong></td>
<td>Rule now lists the Hebrew forms explicitly and the imperative order, plus a test for when the construction is legitimate: does the negated half carry information. Worth generalising: when a style rule exists and output is produced in another language, the rule needs that language's forms written out.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-30</td>
<td>Preparing something the user will say in their own voice, I supplied the opinion instead of asking for it. Omri corrected two of them in one session, and both of his were better than mine.</td>
<td>Workflow</td>
<td><strong>Done</strong></td>
<td>Saved as the feedback_dont_invent_his_view memory. Supply research, verification and structure; ask which parts struck him and build around that.</td>
</tr>

</table>

---

## Status Legend

<table>
<tbody>
<tr style="background-color:#eaeaea;"><td><strong>Not Started</strong></td><td>captured, not yet worked -- this is what to scan for first</td></tr>
<tr style="background-color:#fff3cd;"><td><strong>In Progress</strong></td><td>actively being implemented this session</td></tr>
<tr style="background-color:#d4f4dd;"><td><strong>Done</strong></td><td>implemented and verified</td></tr>
<tr style="background-color:#e0e0e0;"><td><strong><em>Skipped</em></strong></td><td>considered, decided not to apply here (reason in Notes)</td></tr>
<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-11-13</td>
<td>A skill file placed flat in <code>.claude/skills/&lt;name&gt;.md</code> does not register as a skill even with valid YAML frontmatter. The working layout is <code>.claude/skills/&lt;name&gt;/SKILL.md</code>. The 2026-05-26 lesson ("skills need frontmatter") was true but incomplete.</td>
<td>Skill/config pattern</td>
<td><strong>Done</strong></td>
<td>Moved grill-me, save-context and job-tracker into folders; all three then appeared in the available-skills list. Also a reminder to check a file's actual contents before reporting it as broken: the weekly review wrongly flagged grill-me as having no frontmatter.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-11-13</td>
<td>The Gmail connector has two gotchas: (1) <code>category:primary</code> is ignored, and the Primary tab is the label <code>CATEGORY_PERSONAL</code>, so use <code>in:inbox -category:updates -category:promotions -category:social -category:forums</code>; (2) the tool silently drops messages Gmail flags as spam, suspicious, confidential or encrypted, with no count, so a security or key-expiry notice can be invisible to Claude while visible to the user.</td>
<td>Harness quirk</td>
<td><strong>Done</strong></td>
<td>Cost several rounds of searching for the Anthropic Console key-expiry email; resolved by Omri pasting the text. Also: ask before searching a user's mailbox for something they only mentioned in passing.</td>
</tr>

<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-11-13</td>
<td>Cloud sessions cannot reach the Windows memory folder (<code>C:\Users\User\.claude\projects\...\memory\</code>), so memory updates and the MEMORY.md cross-check in /weekly-review and /save-context are skipped from the cloud. Memory-worthy items from cloud sessions should go into repo files instead.</td>
<td>Harness quirk</td>
<td><strong>Not Started</strong></td>
<td>Decide whether the memory step should be removed from the cloud path of both commands or mirrored into a repo folder.</td>
</tr>

<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>2026-12-04</td>
<td>Subagents launched on Fable (<code>model: "fable"</code> on the Agent tool) fail immediately with an API error, "You're out of usage credits", even when the plan's own usage bars show plenty of headroom. Fable appears to bill against the separate "Usage credits" pay-as-you-go balance in Settings &rarr; Usage, not the flat-rate plan allowance. Retrying does not help.</td>
<td>Harness quirk</td>
<td><strong>Not Started</strong></td>
<td>Hit while trying to delegate the Blunderbook landing-page design pass; the agent died before doing any work and the pass was done on Opus in-session instead. Open decision for Omri: whether to load usage credits if he wants Fable available. Saved as the <code>fable_separate_credits</code> memory so it is not rediscovered the hard way.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-04</td>
<td>For parallelising work, background subagents are the low-risk middle ground, not multiple simultaneous chat sessions. Separate sessions on <em>different</em> projects are safe; two live sessions editing the <em>same</em> files risk overwriting each other and creating git conflicts (this repo already has a documented history of cross-session sync failures). A background Agent call keeps one conversation authoritative while work proceeds in parallel, and takes an optional <code>model</code> parameter so a single task can run on a different model than the main session.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>Omri asked directly about running parallel sessions to stop waiting. Used successfully this session to draft the setup manual in the background while the questionnaire design was discussed in the foreground.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2026-12-04</td>
<td>Validate the <em>approach</em> with the user before delegating a large deliverable to a background agent. A delegated agent will faithfully execute a brief that is itself built on an unvalidated assumption, and the whole output then gets discarded on the first review.</td>
<td>Habit-workflow</td>
<td><strong>Done</strong></td>
<td>A background agent wrote an accurate, well-researched 230-line setup manual that was deleted wholesale minutes later: on review Omri rejected the underlying install flow (git clone, hand-edited JSON) as too complicated, which changed every step. The fix was a product change (an <code>engine/</code> folder plus an interactive <code>setup_wizard.py</code>), not a writing change. Cheap to have asked first.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2027-01-01</td>
<td>A SKILL.md <code>description</code> field cannot contain a bare colon followed by a space anywhere in the text, only at the key's own <code>description:</code>. Claude Code's own skill loader tolerates it, but a stricter frontmatter parser (the skill-browser view Omri was using) fails outright with "Nested mappings are not allowed in compact mappings", and reads at first like missing frontmatter rather than a buried mid-string colon.</td>
<td>Gotcha</td>
<td><strong>Done</strong></td>
<td>Found in a newly-built skill (<code>system-review</code>) and, on sweeping every other SKILL.md for the same pattern, in a pre-existing one (<code>dnd-session-prep</code>) that had been broken for any strict parser the whole time without anyone noticing, since Claude Code's own loader never complained. Fixed both by rephrasing to remove the colon rather than quoting the field (descriptions often carry embedded double quotes and apostrophes, which makes YAML quoting fragile). Saved as the <code>reference_yaml_frontmatter_colon_gotcha</code> memory with a one-line check: colon-space count in the description line should be exactly 1.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2027-01-01</td>
<td><code>RemoteTrigger</code> (<code>action: list/get/update</code>) can inspect and edit Omri's live scheduled cloud routines directly, not just the repo's own command files. Two things this makes visible that a file-only audit cannot: a routine's stored prompt is a frozen snapshot from creation/update time, not a live read of the matching on-disk command, so it can silently drift once the on-disk file changes or a path it references gets moved; and a routine's prompt can hold an embedded credential pasted directly into the instructions, which never touches the repo and so never shows up in any grep or git-history check.</td>
<td>Capability / Harness quirk</td>
<td><strong>Done</strong></td>
<td>Found both in the same pass, prompted by Gmail's disconnect-impact dialog naming automations outside the repo: the live <code>weekly-review</code> routine still read a path (<code>projects/university/tracker.md</code>) just archived earlier the same session, fixed via <code>action: update</code>; and a disabled-but-undeleted "Daily Dashboard" routine held a plaintext Notion token from May 2026, which Omri rotated and then deleted the routine entirely (disabling alone does not remove an embedded credential). Saved as the <code>reference_remote_trigger_routines</code> memory and written into <code>system-review</code>'s own integrations-audit step, since this is exactly the kind of blind spot that skill exists to catch.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2027-01-01</td>
<td>An MCP connector reporting "requires re-authorization (token expired)" is not fixed by refreshing its tool list -- that only re-fetches the connector's available actions, not the underlying sign-in session. Confirmed directly: refreshed the tool list, retried a read call, same error. The actual fix is Disconnect then reconnect from the connector's own settings page, which forces a fresh OAuth sign-in.</td>
<td>Auth</td>
<td><strong>Done</strong></td>
<td>Hit on the Gmail connector. Verified the distinction mattered: after Omri disconnected and reconnected (not just refreshed), both a read call (<code>list_labels</code>) and a real send (<code>send_message</code>) succeeded immediately. Saved as the <code>feedback_gmail_mcp_vs_gws</code> memory.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2027-01-01</td>
<td>skill-creator's default process assumes formal test cases and quantitative pass/fail evals for every new skill, but that only fits a fixed, objectively-checkable output (a file transform, a data extraction). A skill whose output is judgment calls (diagnosing root causes, proposing a reorganization) has no such checkable target, and building evals for it would measure the wrong thing.</td>
<td>Skill/config pattern</td>
<td><strong>Done</strong></td>
<td>Asked Omri directly rather than defaulting to the skill-creator process as written; he chose to skip formal evals for the new <code>system-review</code> skill and refine it the way <code>/weekly-review</code> was refined, from real quarterly use. Saved as the <code>feedback_skip_evals_for_judgment_skills</code> memory -- check this before building any future skill's test harness.</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>2027-01-01</td>
<td>The AI Kill List applies to instructional text written for a future session of Claude itself (a skill or command file), not only to chat replies and user-facing documents. A section heading in the newly-built <code>system-review</code> skill read as a catchy slogan rather than plain instruction, and Omri's question was sharper than "fix that line": whether writing in that register when self-authoring instructions predicts it leaking into direct conversation too.</td>
<td>Writing</td>
<td><strong>Done</strong></td>
<td>Reworded the flagged phrasing and added a line to <code>system-review</code>'s own Style section making this explicit for any future output that skill produces. Saved as the <code>feedback_kill_list_applies_to_self_written_text</code> memory. Honest answer given at the time: no confirmed instance of it happening in direct chat that session, but that is not evidence the habit is contained to skill-writing -- worth Omri continuing to flag it wherever he notices it.</td>
</tr>

</tbody>
</table>

## Categories (for the "Implies" column)
Skill (new or edit) / Command / CLAUDE.md rule / Settings config / Folder structure / Habit-workflow / Other

---

## Row Template (copy-paste, pick the color matching Status)

```html
<tr style="background-color:#eaeaea;"> <!-- Not Started -->
<td>YYYY-MM-DD</td>
<td>Lesson text</td>
<td>Category</td>
<td><strong>Not Started</strong></td>
<td>Notes</td>
</tr>

<tr style="background-color:#fff3cd;"> <!-- In Progress -->
<td>YYYY-MM-DD</td>
<td>Lesson text</td>
<td>Category</td>
<td><strong>In Progress</strong></td>
<td>Notes</td>
</tr>

<tr style="background-color:#d4f4dd;"> <!-- Done -->
<td>YYYY-MM-DD</td>
<td>Lesson text</td>
<td>Category</td>
<td><strong>Done</strong></td>
<td>Notes</td>
</tr>

<tr style="background-color:#e0e0e0;"> <!-- Skipped -->
<td>YYYY-MM-DD</td>
<td>Lesson text</td>
<td>Category</td>
<td><strong><em>Skipped</em></strong></td>
<td>Notes</td>
</tr>
```
