<p align="center">
  <a name="astra-autoroute" href="https://trollmego.github.io/astra-autoroute/"><img src="assets/hero.svg" width="100%" alt="Astra AutoRoute for Codex"></a>
</p>

<p align="center">
  <strong>Astra AutoRoute for Codex</strong> turns your request into a clear prompt and picks an effort level.<br>
  See the plan before work starts and track token use in a private dashboard.
</p>

<p align="center">
  <a href="skills/astra-autoroute/SKILL.md"><img alt="Read the Codex skill" src="https://img.shields.io/badge/Codex-read%20the%20skill-0F766E?style=flat-square"></a>
  <a href="#routing-guide"><img alt="Six reasoning levels" src="https://img.shields.io/badge/reasoning-Low%20to%20Ultra-6554C0?style=flat-square"></a>
  <a href="https://trollmego.github.io/astra-autoroute/#download"><img alt="Check and download the release ZIP" src="https://img.shields.io/badge/download-checked%20ZIP-2563EB?style=flat-square"></a>
  <a href="https://github.com/Trollmego/astra-autoroute/releases/download/v1.1.0/scan-report.txt"><img alt="ClamAV detected 0 threats in v1.1.0. Read the scan report." src="https://img.shields.io/badge/ClamAV-0%20threats%20detected-167045?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-475569?style=flat-square"></a>
</p>

<p align="center">
  Scan results cover the <a href="https://trollmego.github.io/astra-autoroute/#download">v1.1.0 release ZIP</a> and all files inside.
  <a href="https://github.com/Trollmego/astra-autoroute/releases/download/v1.1.0/scan-report.txt">Scan report and SHA-256</a><br>
  <strong>English</strong> · <a href="guides/ar.md">العربية</a> · <a href="guides/es.md">Español</a> · <a href="guides/zh-CN.md">简体中文</a>
</p>

<p align="center">
  <a href="#without-autoroute-vs-with-autoroute">Compare</a> · <a href="#whats-new-in-11">New in 1.1</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="#quick-start">Quick start</a> · <a href="#demo">Demo</a> ·
  <a href="#install">Install</a> · <a href="#windows">Windows</a> · <a href="#macos">macOS</a> ·
  <a href="#try-it">Try it</a> ·
  <a href="#automatic-mode">Automatic mode</a> ·
  <a href="#routing-guide">How it works</a> ·
  <a href="#profiles">Profiles</a> · <a href="#local-dashboard">Dashboard</a> ·
  <a href="#troubleshooting">Help</a> · <a href="#references-and-feedback">Docs</a>
</p>

## Without AutoRoute vs With AutoRoute

> Add CSV export. Keep the same columns.

Here’s how Codex might start the same task.

| Without AutoRoute | With AutoRoute |
| --- | --- |
| I’ll check how the table works and add a CSV download. | **Selected reasoning level: Medium (worker target).**<br>**Refined prompt:** Add a CSV download. Check that the column names and order stay the same. |

**What if you only meant the visible columns?** You can spot the difference in the first reply and correct it early.

[Try this example in your browser — no install needed](https://trollmego.github.io/astra-autoroute/#simulator) · [Install the skill](#quick-start)

## Quick start

Paste this into a Codex chat that supports skills.

```text
$skill-installer install https://github.com/Trollmego/astra-autoroute/tree/main/skills/astra-autoroute
```

Open a **new chat** and try `$astra-autoroute Explain what git status --short shows. Do not run any commands.` Look for **Low**, a short restatement and an explanation.

[Windows](#windows) · [Mac](#macos) · [Other options](#install) · [Use AutoRoute on every task](#automatic-mode) · [Website and video](https://trollmego.github.io/astra-autoroute/)

## What's new in 1.1

[Try a task in your browser](https://trollmego.github.io/astra-autoroute/#simulator) · [Watch six short demos](https://trollmego.github.io/astra-autoroute/#clips) · [See all changes](CHANGELOG.md)

### Choose how Codex works

Add options before your request. They apply to one task. You can combine them.

```text
$astra-autoroute @medium @protect @compact Add CSV export. Keep the column order.
```

| Option | What it does |
| --- | --- |
| `@low`, `@medium`, `@high`, `@xhigh`, `@max`, `@ultra` | Ask for a specific effort level. Your main chat settings stay the same. |
| `@budget=800` | Ask Codex to aim for 800 tokens across the task. This is a goal. Codex cannot enforce a hard limit. |
| `@confidence` | Show how sure Codex is about the choice and give a short reason. This is a judgment, not a measured score. |
| `@protect` | List what must stay the same and check it at the end. |
| `@compact` | Keep the summary to one short sentence. |
| `@lang=es` | Show the summary in Spanish. Try `@lang=ar` for Arabic if your chat allows it. |
| `@compare` | Show a short copy of your original request beside the summary. Leave out secrets. |
| `@profile=docs` | Keep names and code examples exact when editing a guide. |
| `@profile=investigate` | Start by looking for evidence before changing anything. |

**When the task changes**, Codex checks the level again. A bug that affects several services may need more work. A quick spelling fix afterwards can go back to Low. If a missing detail changes the answer, Codex asks first. You can [share a community profile](skills/astra-autoroute/references/profiles.md).

### Try it in VS Code

1. Install the skill first. Download the [VS Code extension](https://github.com/Trollmego/astra-autoroute/releases/download/v1.1.0/astra-autoroute-1.1.0.vsix).
2. Open Extensions, select **… → Install from VSIX** and choose the file.
3. Open the Command Palette and run **Astra AutoRoute: Prepare Request**. Enter a task and choose a profile and level.
4. Review the suggestion. Select **Copy request** and paste it into Codex.

The extension and [simulator](https://trollmego.github.io/astra-autoroute/#simulator) use simple English keywords on your device. They do not send your task anywhere. Codex may choose a different level when it sees your project.

### Setup and updates

The [checked ZIP](https://trollmego.github.io/astra-autoroute/#download) includes a setup wizard for Windows and Mac. It needs Python 3.10 or newer. Open **Setup-Windows.cmd** or **Setup-Mac.command**. On Mac you can also run `bash Setup-Mac.command` in Terminal from the extracted folder.

The wizard asks GitHub for the latest version when it opens. It compares the release with the setup package. It works offline if that check fails. Choose **1** to install, **2** to verify or **3** to uninstall. It never installs an update without you.

**Moving from 1.0?** Move your old skill folder outside the skills directory as a backup. Install 1.1 and start a new chat. Your existing automatic mode instructions can stay.

**One-click uninstall** is available through `Uninstall-Windows.cmd` or `Uninstall-Mac.command`. Use the matching package. It moves the unchanged user-wide copy to a backup and stops if the files differ. Remove any automatic mode instructions you added yourself.

## Demo

See how Codex handles a typo, a CSV export and a duplicate payment. [Read the examples](#try-it) or [play the demo with pause and replay controls](https://trollmego.github.io/astra-autoroute/steps.html).

<p align="center">
  <a href="https://trollmego.github.io/astra-autoroute/steps.html"><img src="assets/autoroute-demo.gif" width="860" alt="Low fixes a typo in the title only. Medium exports a CSV with the same columns. High investigates duplicate payments without making edits."></a>
</p>

<details>
<summary><strong>Read all three examples here without animation</strong></summary>

| You ask | Codex understands | Effort |
| --- | --- | --- |
| Fix the typo in the title only. | Correct the spelling in the title. Leave the rest of the page alone. | **Low** |
| Add CSV export. Keep the same columns. | Let people save the table as a CSV file. Keep the column names and order. | **Medium** |
| Why was I charged twice? Don’t edit anything. | Look for the cause of the double charge. Explain it without changing any files. | **High** |

</details>

<p align="center">
  <a href="https://github.com/Trollmego/astra-autoroute/releases/latest">Latest release</a> ·
  <a href="BENCHMARKS.md">Benchmarks</a> ·
  <a href="skills/astra-autoroute/references/dashboard.md">Dashboard guide</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

## What you see

You can write in your usual language, even if you mix languages or make a typo. Here’s an example.

> Export this table as a CSV. Keep the same columns.

With AutoRoute active, Codex starts with two lines.

> **Selected reasoning level: Medium (worker target).**<br>
> **Refined prompt:** Export the table as a CSV with the same column names and order.

The first line tells you how much effort Codex plans to use. The second restates your request in English by default so you can spot a missed detail. Codex continues right away unless it needs an answer or permission to proceed.

**What’s a worker?** A worker is a Codex helper that takes on one assignment. Your main chat handles simple requests directly. For harder tasks, it can ask one worker for help and then check the result.

> [!NOTE]
> **Your main chat keeps its current model and effort.** “Worker target” means Codex plans to ask for that level. Codex confirms when a worker starts and tells you if the plan changes.

## Install

You need a version of Codex that supports skills. To use workers, your setup also needs to allow subagents and support the requested model and effort.

### 1. Choose one way to install

**In Codex**, use the [quick start](#quick-start) or [copy the installer prompt from the website](https://trollmego.github.io/astra-autoroute/#install).

### Windows

🛡️ **v1.1.0 · No threats detected** by ClamAV on December 26, 2026. [Read the scan report](https://github.com/Trollmego/astra-autoroute/releases/download/v1.1.0/scan-report.txt).

1. [Download the skill ZIP](https://trollmego.github.io/astra-autoroute/#download).
2. Select **Check and download ZIP**. Your browser checks the file automatically. You can also right-click the ZIP and scan it with your antivirus.
3. Right-click the ZIP, choose **Extract All**, open the extracted folder and double-click `Install-Windows.cmd`. It installs the skill for all your projects and stops if it’s already installed.
4. Open a new Codex chat and [try a simple request](#try-it).

<details>
<summary><strong>How can I check my download?</strong></summary>

We ran ClamAV locally on the release ZIP and all files inside. The website checks the ZIP against this scan before saving it. The report covers the file with the matching SHA-256 fingerprint. It does not cover GitHub’s separate source archives or scan your computer. A scan can miss threats.

To compare your copy, open PowerShell in the download folder and run this command.

```powershell
Get-FileHash .\astra-autoroute.zip -Algorithm SHA256
```

Compare the full result with the SHA-256 on the release page. Uppercase and lowercase letters mean the same thing. If it differs, don’t run the installer.

</details>

### macOS

1. Open Codex on your Mac and start a chat.
2. Paste this line into the chat and press **Return**. You can also [copy it from the website](https://trollmego.github.io/astra-autoroute/#macos).

```text
$skill-installer install https://github.com/Trollmego/astra-autoroute/tree/main/skills/astra-autoroute
```

3. Once installed, open a new chat and [try a simple request](#try-it).

**Prefer Finder?** Extract the [release ZIP](https://trollmego.github.io/astra-autoroute/#download). Open `skills` and copy the `astra-autoroute` folder. In Finder, press **Shift + Command + G** and enter `~/.agents/skills/`. Paste the folder there without replacing an existing copy. If the location is missing, use the Codex steps above.

### Other installation options

<details>
<summary><strong>Install by copying the folder yourself</strong></summary>

[Download the repository ZIP](https://github.com/Trollmego/astra-autoroute/archive/refs/heads/main.zip) and extract it. Open the `skills` folder inside. Copy the `astra-autoroute` folder to one of these locations.

| Where you want to use it | Final folder path |
| --- | --- |
| One project | `<repo>/.agents/skills/astra-autoroute/` |
| All projects on macOS or Linux | `~/.agents/skills/astra-autoroute/` |
| All projects on Windows | `%USERPROFILE%\.agents\skills\astra-autoroute\` |

Replace `<repo>` with your project folder. Open the final folder and check that you see `SKILL.md` and an `agents` folder containing `openai.yaml`.

</details>

<details>
<summary><strong>Install from a terminal with Node.js</strong></summary>

Open a terminal in your project folder and run the [Skills CLI](https://skills.sh/docs) command below. Check the installation folder before you accept.

```sh
npx skills add Trollmego/astra-autoroute --skill astra-autoroute -a codex
```

</details>

### 2. Check that it works

Open a **new chat** and send this message.

```text
$astra-autoroute Explain what git status --short shows. Do not run any commands.
```

Look for **Low**, a short restatement and an explanation. Codex should run no commands.

## Try it

Start a request with `$astra-autoroute` whenever you want to use the skill. Here are three examples you can adapt to your project.

| What to send | What to expect |
| --- | --- |
| `$astra-autoroute Fix the typo in the title only.` | **Low** · Codex edits just the title. |
| `$astra-autoroute Add a CSV export. Keep the same columns.` | **Medium** · If your project already has a similar export, a worker can follow that example. |
| `$astra-autoroute Investigate why a payment sometimes goes through twice. No edits.` | **High** · Codex looks for the cause and leaves the code unchanged. |

Each new task gets a fresh decision. A quick typo fix can still get Low right after a difficult investigation.

## Automatic mode

Want AutoRoute to run on every new task? Add the block below to the end of **one** instructions file. Keep any instructions you already have.

| Where to turn it on | File to edit |
| --- | --- |
| Only this project | `AGENTS.md` in the project folder |
| All projects | `~/.codex/AGENTS.md` in the default Codex home. Install the skill for all projects first. |

```markdown
For every new main-chat task, apply $astra-autoroute.
Start with the selected effort and a concise English refined prompt.
Handle Low directly. For higher levels, explicitly spawn one compatible
subagent at the selected effort when supported and permitted.
Workers must never route again. Disclose any fallback and verify the result.
```

Open a new chat and send the same question **without the skill name**.

```text
Explain what git status --short shows. Do not run any commands.
```

If both opening lines appear, automatic mode is working. Your Codex client and higher-priority instructions can limit what the skill can do.

<details>
<summary><strong>Optional · Start your main chat with Astra Low</strong></summary>

If available, choose Astra Low in Codex. You can also set these values in your Codex `config.toml` file. Put them above the first section heading and edit existing entries in place. The skill leaves these settings up to you.

```toml
model = "gpt-6.3-astra"
model_reasoning_effort = "low"
```

</details>

## Routing guide

AutoRoute picks the lowest level likely to do the job reliably. What matters most is how much is unknown, what the task depends on and what could go wrong. Even a short request can deserve careful investigation.

| Level | Example task |
| --- | --- |
| **Low** | Explain a command or fix a typo. |
| **Medium** | Add a CSV export using an existing example. |
| **High** | Find out why some orders get charged twice. |
| **XHigh** | Trace a slowdown across an API, a queue and a database. |
| **Max** | Plan a move across several regions while keeping a way to undo each step. |
| **Ultra** | Work through an exceptional design problem where several systems must meet competing requirements. |

You can ask for a specific level or worker model. Codex follows your choice when your setup allows it.

<details>
<summary><strong>What happens during a task?</strong></summary>

1. **Read the request.** Codex keeps exact names, paths, numbers and limits. Asking a question gives it permission to answer. Any changes still need your authorization.
2. **Show the plan.** Codex states the effort and restates the task in English by default, leaving out secrets.
3. **Do the work.** Low stays in the main chat. Above Low, Codex asks one worker when available. It passes only the details needed for that assignment. The main chat handles sensitive steps, interaction with your screen and final review.
4. **Adjust if needed.** If new evidence makes the task harder, Codex finishes or stops the first worker before assigning the remaining work at a higher level.
5. **Check the result.** Codex compares the outcome with your request and corrections, checks what was most likely to go wrong and tells you what it could not verify.

When supported, Codex requests the matching lowercase `reasoning_effort` and `fork_turns: "none"`. The worker gets a separate assignment and cannot delegate again under the skill’s instructions.

</details>

### Token use

A worker needs its own instructions and context. That can increase token use, especially for small tasks. AutoRoute favors Low and Medium. It has no hard token limit or guaranteed savings. To compare similar tasks, count usage in both the main chat and the worker. The [local dashboard](#local-dashboard) can help.

## Profiles

A profile helps Codex choose between two levels that both look reasonable. **Balanced** is the default. All three profiles keep your limits and permissions in place.

| Profile | How Codex decides |
| --- | --- |
| **Economy** | Try a quick check before moving up a level. |
| **Balanced** | Move up when a specific risk or dependency calls for it. |
| **Quality** | Take extra care when a mistake would be hard to spot or undo. Check for that mistake separately. |

For one task, include the profile in your message.

```text
$astra-autoroute Quality: Review this migration for data loss. No edits.
```

To make a profile your default, add a line like `Use the Economy profile for Astra AutoRoute.` to your `AGENTS.md`.

<details>
<summary><strong>Choose a worker model</strong></summary>

Workers use the main chat’s model by default when supported. You can name another supported model in your request. Available levels vary by model and client.

To use only Astra for workers, add this instruction to `AGENTS.md`.

```text
Use only gpt-6.3-astra for AutoRoute workers. If unavailable, work locally and report the fallback.
```

</details>

## Local dashboard

The optional dashboard helps you compare the levels Codex announced, the worker sessions recorded in your logs and the tokens used.

1. Download or clone this repository. You’ll need Python 3.10 or newer.
2. Put the Codex session logs you want to review in a folder called `selected-sessions` at the top of the repository, or use your own folder path below.
3. Open a terminal at the top of the repository and run this command.

```sh
python skills/astra-autoroute/scripts/dashboard.py --sessions ./selected-sessions --output report.html
```

Open `report.html` in your browser. Switch between daily, weekly and monthly charts. Check which effort levels you used most. Search anonymous history, filter it and download the matching rows as CSV. Choose a light or dark theme or follow your device.

Add `--csv history.csv` to export all rows. Add `--baseline-tokens 12000` only if the same work previously used 12,000 tokens. Replace that number with your actual count. The report estimates how many more or fewer tokens you used. Our [six new runs](BENCHMARKS.md) showed no savings on tiny tasks.

The tool runs locally when you ask. Keep the logs and report private and out of commits and issues.

[Dashboard guide](skills/astra-autoroute/references/dashboard.md) · [Benchmark results](BENCHMARKS.md)

## Troubleshooting

| What happened? | What to do |
| --- | --- |
| **The model selector still shows Low.** | Your main chat keeps its settings. Check the worker activity or the launch confirmation to see whether a worker started. |
| **Codex can’t use the requested level.** | Codex tells you if it uses the closest supported effort on the allowed model or handles the task in chat. If you require an exact setting, it reports what prevents that choice. |
| **The two opening lines are missing.** | Start a message with `$astra-autoroute`. Check for duplicate skill folders and restart Codex. For automatic mode, check that the instructions file applies to this project. |

**To update**, follow [Setup and updates](#setup-and-updates).

**To uninstall**, remove only that skill folder and the automatic mode instructions you added. Restore your previous model settings if you changed them. Start a new chat.

## References and feedback

Did Codex choose too much or too little effort? [Open an issue](https://github.com/Trollmego/astra-autoroute/issues/new) with a safe example, the level you expected, the level you saw and your Codex version. Leave out credentials, private code and chat logs.

- **Project** · [Skill instructions](skills/astra-autoroute/SKILL.md) · [Interface settings](skills/astra-autoroute/agents/openai.yaml) · [Contribute](CONTRIBUTING.md) · [MIT license](LICENSE)
- **Codex documentation** · [Skills](https://developers.openai.com/codex/skills/) · [Subagents](https://developers.openai.com/codex/subagents/) · [AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) · [Configuration](https://developers.openai.com/codex/config-reference/)

---

Astra AutoRoute is an independent community project. The skill includes no proxy, background service, API key handling or telemetry.
