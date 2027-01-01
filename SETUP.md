# Setup

The docs in `03_DATABASE/` can be read without any of this. The **app** and the **MCP server** need the database, which
you build from **your own installed copy of Arma Reforger**. Nothing here downloads game content.

## What you need

- Windows, because the Workbench runs only there.
- **Arma Reforger** and the free **Arma Reforger Tools**, both from Steam and in the same version.
- **Python 3.10 or newer**. The build, the app and the query API use nothing else.
- About 0.5 GB for the database. While it is built, 3 GB must be free.

## 1. Build the database

Start Steam, close the Workbench and run this in the folder of the repo:
```bash
python 04_TOOLS/update_db.py
```
The command finds both programs, lets the official Workbench copy the files through its own script API, builds every
index in the folder `.update`, checks the result and only then replaces the old database. If something fails, the old one
stays as it was. It takes a few minutes. **Run the same command after every game update.**

**Stay at the computer, the Workbench asks for permission.** It stays invisible, except for the window "Script
Authorization Required": may the script `EDB_ExportPlugin.c` use `FileIO.FindFiles` or `FileIO.CopyFile`? The script is in
`04_TOOLS/export_addon/`. It searches only the two vanilla addons and copies only into the database folder. Answer
"Yes to All". Without an answer the command gives up after 15 minutes and changes nothing.

It copies only text files: prefabs, scripts, configs, materials and layouts. Nothing here opens a `.pak` archive, a model or a
texture. To look at those, use the Workbench.

| Option | Effect |
|---|---|
| `--full` | also copies models, textures, sounds and terrain (about 35 GB). No tool here opens them, the database stays the same |
| `--game "<folder>"`, `--tools "<folder>"` | if Steam does not know the folders |
| `--ignore-version` | goes on if game and tools have different versions |

Good to know:

- Close the app and every AI client that uses the database. The command says so if a file is still in use.
- A database from before this command existed is moved to `old_data_<date>` and not deleted. Delete that folder yourself.
- The game version is stored in `02_INDEX/catalog.db`, table `meta`.
- To check the database again: `python 04_TOOLS/db_integrity_check.py`.

### In another folder

The database goes into the folder of the repo. For another one set `ENFUSION_DB_ROOT` before you start any of the tools:
```powershell
$env:ENFUSION_DB_ROOT = "D:\EnfusionDB"
```
Copy `00_META` and `03_DATABASE` there too, because the app and the MCP server read the docs from the database folder. Choose
a short path, Windows allows only 259 characters.

## 2. Start the app

```bash
python 05_APP/server.py
```
Open http://127.0.0.1:8765. The server answers only your own computer. What the app can do: [`05_APP/README.md`](05_APP/README.md).

There is no ready-made `.exe`. If you want one, `pip install pyinstaller` and run `05_APP\build_exe.cmd`. It contains only
the app, no game content, and expects the folders of the database next to `05_APP`.

<a name="mcp"></a>
## 3. Use it from an AI assistant (MCP)

`pip install mcp`, then add the server to the configuration of your client. Replace `D:/EnfusionDB` with your folder:

```json
{
  "mcpServers": {
    "enfusion-vanilla-db": {
      "command": "python",
      "args": ["D:/EnfusionDB/04_TOOLS/mcp_server.py"],
      "env": { "ENFUSION_DB_ROOT": "D:/EnfusionDB" }
    }
  }
}
```
Restart the client. It now has 26 read-only tools. The list and the settings for Claude Code, Codex and Claude Desktop:
[`04_TOOLS/MCP_README.md`](04_TOOLS/MCP_README.md).

**Claude and Codex are cloud services.** What the server answers goes to them. The source text of vanilla files is turned off for
that reason, see [Source text](04_TOOLS/MCP_README.md#source-text).

## Experimental branch

`python 04_TOOLS/build_experimental_index.py` compares the Experimental branch with your database. `update_db.py` does not
run it, because it needs the extracted files of the Experimental version. It was not tested with game version 1.9.

## For contributors

```bash
pip install -r requirements-dev.txt
python -m pytest -q                       # builds every index from a tiny made-up game, no game files needed
python 04_TOOLS/compliance_check.py       # checks the rules of 00_META/LEGAL, expect 12/12
python 04_TOOLS/verify_repo_clean.py      # fails if git tracks game content or a database
```
Push only if all three pass. `.gitignore` already leaves out everything that is built from the game, the last command is the
safety net. How a doc is written: [`00_META/01_DOCUMENTATION_STANDARD.md`](00_META/01_DOCUMENTATION_STANDARD.md).
