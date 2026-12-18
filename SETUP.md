# Setup guide — step by step

This guide gets you from "nothing installed" to "Claude Code running on your workshop project".
Follow it **in order**, copy-paste the commands, and compare your screen with the pictures.

| Part | When | Time |
|---|---|---|
| [A. Install the tools](#a-install-the-tools-once) | **Before** the workshop | ~15 min |
| [B. Download the workshop and check](#b-download-the-workshop-and-check-everything) | **Before** the workshop | ~5 min |
| [C. Start your project](#c-on-the-day-start-your-project) | On the day | ~5 min |

> 💡 If something goes wrong, look at [Troubleshooting](#troubleshooting) at the bottom, then ask the facilitator.
> Bring the **exact error message** (a screenshot is perfect).

---

## A. Install the tools (once)

You need 3 tools: **git**, **uv** (installs Python for you) and **Claude Code**.
On a company laptop, you may need admin rights or your IT team's software center.

### A1. Open a terminal

| Windows | macOS |
|---|---|
| Press `Win`, type **PowerShell**, press `Enter`. | Press `Cmd` + `Space`, type **Terminal**, press `Enter`. |

All the commands in this guide are typed in this window. Paste with `Ctrl` + `V` (Windows) or `Cmd` + `V` (macOS), then press `Enter`.

### A2. Install git

**Windows** — Git for Windows is required (Claude Code also needs it):
```powershell
winget install --id Git.Git -e --source winget
```
No `winget`? Download the installer from <https://git-scm.com/downloads/win> and keep all the default options.

**macOS**:
```bash
xcode-select --install
```
A window opens: click **Install**. (If it says the tools are already installed, git is already there.)

### A3. Install uv

**Windows**:
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS**:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

You do **not** need to install Python: uv downloads the right version automatically.

### A4. Install Claude Code and log in

**Windows**:
```powershell
irm https://claude.ai/install.ps1 | iex
```

**macOS**:
```bash
curl -fsSL https://claude.ai/install.sh | bash
```

If these commands fail, follow the official page: <https://docs.claude.com/en/docs/claude-code/setup>.

### A5. Close the terminal and open a new one ⚠️

The tools you just installed are only visible in a **new** terminal window. Close the window, open a new one (see A1), then check:

```bash
git --version
uv --version
claude --version
```

Each command must print a version number (yours may be newer):

![Each of the 3 commands prints a version](assets/setup/01-check-tools.svg)

`... is not recognized` / `command not found`? → see [Troubleshooting](#troubleshooting).

### A6. Log in to Claude Code

```bash
claude
```

1. Choose a text style (any), then the login method your organisation uses.
2. A browser page opens: log in, then come back to the terminal.
3. When you see the Claude Code prompt (a box where you can type), type `/exit` and press `Enter`.

### A7. Tell git who you are

Use your own name and email (they only label your commits, nothing is sent anywhere):

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

✅ **Part A done.**

---

## B. Download the workshop and check everything

### B1. Download the workshop

⚠️ Use a plain local folder. **Not** OneDrive, Dropbox, iCloud or any synced folder: sync tools break git repositories.
The commands below use a `dev` folder in your home directory, which is safe.

**Windows**:
```powershell
cd ~
mkdir dev
cd dev
git clone https://github.com/TheoHnn/claude-code-workshop.git
cd claude-code-workshop
```
(`mkdir dev` complains if the folder already exists: that's fine, continue.)

**macOS**:
```bash
mkdir -p ~/dev && cd ~/dev
git clone https://github.com/TheoHnn/claude-code-workshop.git
cd claude-code-workshop
```

![git clone downloads the workshop, then cd enters the folder](assets/setup/02-clone.svg)

From now on, this folder (`~/dev/claude-code-workshop`) is called **the workshop folder**.

### B2. Run the check

In the workshop folder:

```bash
uv run workshop.py doctor
```

The first run takes up to a minute (uv downloads Python). You want **`Ready for the workshop!`** at the end:

![doctor: every line is green, Ready for the workshop!](assets/setup/03-doctor-ok.svg)

Symbols: `✓` OK · `✗` **must be fixed** · `!` warning, you can continue.
Under each `✗`, the line starting with `→` tells you what to do. Example:

![doctor: two red crosses, each followed by the fix](assets/setup/04-doctor-ko.svg)

| Red line | Fix |
|---|---|
| `git identity` | Run the two commands of [A7](#a7-tell-git-who-you-are). |
| `git`, `uv` or `Claude Code: not found` | Install it (part A), then **open a new terminal**. |
| `workspace folder writable` | Ask the facilitator. |

Fix, then run `uv run workshop.py doctor` again until you get `Ready for the workshop!`.

The yellow `! network ... corporate proxy` line is **not** a problem: the workshop handles it.

✅ **Part B done. You are ready for the workshop.**

---

## C. On the day: start your project

During the workshop you use **two terminal windows**. Keep them side by side:

| | Terminal 1 — workshop folder | Terminal 2 — your project |
|---|---|---|
| Folder | `~/dev/claude-code-workshop` | `~/claude-workshop/<track>-<level>` (created in C2) |
| You run | `uv run workshop.py ...` | `claude` |
| Purpose | Start, check, catch up | Work with Claude Code |

### C1. Choose your track (terminal 1)

```bash
uv run workshop.py tracks
```

![The 3 tracks and their levels](assets/setup/05-tracks.svg)

| Your job | Track | Theme | You build |
|---|---|---|---|
| Data Engineer | `de` | One Piece | A tested dbt + DuckDB pipeline |
| Data Scientist | `ds` | Pokémon | An evaluated scikit-learn model |
| Data Analyst | `da` | Marvel | An HTML report for executives |

Pick the one closest to your job — or the theme you prefer, everything is beginner-friendly.

### C2. Create your project (terminal 1)

Replace `de` with your track (`de`, `ds` or `da`):

```bash
uv run workshop.py start --track de --level beginner
```

![start creates the project, installs it and prints the next commands](assets/setup/06-start.svg)

Wait for `✓ Dependencies installed.` (up to 2 minutes). Your project is now in:

| Track | Windows | macOS |
|---|---|---|
| `de` | `C:\Users\<you>\claude-workshop\de_one_piece-beginner` | `/Users/<you>/claude-workshop/de_one_piece-beginner` |
| `ds` | `C:\Users\<you>\claude-workshop\ds_pokemon-beginner` | `/Users/<you>/claude-workshop/ds_pokemon-beginner` |
| `da` | `C:\Users\<you>\claude-workshop\da_marvel-beginner` | `/Users/<you>/claude-workshop/da_marvel-beginner` |

### C3. Open Claude Code in your project (terminal 2)

1. Open a **second** terminal window (see [A1](#a1-open-a-terminal)).
2. Copy the `cd "..."` line printed by `start` (line `1.` under `Next:`), paste it, press `Enter`.
3. Type `claude` and press `Enter`.

![In a new terminal: cd into the project, then claude](assets/setup/07-open-claude.svg)

Claude Code asks whether you trust the files in this folder: answer **Yes** (it is your project).

### C4. Open the first step

Steps are in the **workshop folder**. Open them in your editor (e.g. VS Code: *File → Open Folder* → `claude-code-workshop`) or on GitHub:

```
tracks/<track folder>/steps/beginner/01-first-contact.md
```

`<track folder>` is `de_one_piece`, `ds_pokemon` or `da_marvel`. Follow the steps in order: `01`, `02`, ... `07`.

🎉 **You're in. Enjoy the workshop!**

---

## Useful commands (terminal 1, workshop folder)

| Command | When |
|---|---|
| `uv run workshop.py status` | "Where is my project? What are the steps?" |
| `uv run workshop.py skip --step 3` | You are late: apply the solution of steps 1 to 3 (commit your work first, see below) |
| `uv run workshop.py check` | At the end: check the level's Definition of Done |
| `uv run workshop.py reset` | Start the level over (⚠️ deletes your project) |

![status shows your track, project folder and steps](assets/setup/08-status.svg)

To commit your work before `skip`, ask Claude in terminal 2: *"commit all my changes"*.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `git`, `uv` or `claude` *is not recognized* / *command not found* right after installing | Close the terminal and open a new one. Still failing? Restart the computer. |
| Windows: *running scripts is disabled on this system* | Use exactly the commands of A3/A4 (the `-ExecutionPolicy ByPass` part matters), or ask IT. |
| `invalid peer certificate`, `UnknownIssuer`, `certificate verify failed` (company network) | Add `--system-certs` after `uv run`: `uv run --system-certs workshop.py doctor`. Same for every `uv run workshop.py ...` command. |
| `doctor` is slow the first time | Normal: uv downloads Python once. |
| `Workspace already exists` when running `start` | You already started this track: just open it (C3). To start over: `uv run workshop.py reset`. |
| Files renamed with *conflicted copy* / *Name clash*, or git suddenly lists every file as new | The workshop folder is in OneDrive/Dropbox/iCloud. Delete it and redo [B1](#b1-download-the-workshop) in `~/dev`. |
| Claude Code asks you to log in again, or says you have no access | Check with the facilitator that your licence is active. |
| `claude` opens, but in the wrong folder | `/exit`, then redo C3: the `cd` line must be the one printed by `start`. |

Linux: follow the macOS commands (install git with your package manager, e.g. `sudo apt install git`).
