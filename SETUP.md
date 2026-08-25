# Project Setup

## Requested Work

- [x] Scaffold a standalone Python application with `uv`.
- [x] Create and validate the project virtual environment.
- [x] Initialize OpenSpec for GitHub Copilot.
- [x] Add repository guidance in `AGENTS.md`.
- [x] Add GitHub Copilot guidance in `.github/copilot-instructions.md`.
- [x] Initialize the local Git repository on branch `main`.
- [x] Add Git exclusions for virtual environments, local secrets, and Python build artifacts.
- [x] Add an ignored local environment file and a sanitized `.env.example` template.
- [x] Add an ADR establishing Google ADK as the agent framework.
- [x] Add Google ADK, dotenv configuration support, and baseline test and lint tools.
- [x] Add the first runnable ADK utility agent with calculator, temperature, weather, and city-time tools.
- [x] Add the GitHub `origin` remote: `https://github.com/kkcherukuri/adk-trailhead.git`.
- [x] Confirm the Git identity and credential configuration, and document how to change them.

## Project Commands

```powershell
uv sync
uv run adk run src/adk_trailhead/agents/utility_agent
uv run adk run src/adk_trailhead/agents/utility_agent "What is 12 multiplied by 7?"
uv run python examples/run_async.py
uv run python examples/run_async.py "What time is it in Tokyo?"
uv run python examples/run_async.py --name Krishna "What time is it in Tokyo?"
uv run python examples/run_async.py --trace "What is 12 multiplied by 7?"
uv run python examples/run_async.py --name Krishna --trace "What time is it in Tokyo?"
uv run adk web src/adk_trailhead/agents/utility_agent --port 8000
```

## Git Credentials

- This repository uses the local Git identity `kkcherukuri <krishnakiranch@live.com>`.
- Git Credential Manager `2.8.0` is configured as the credential helper.
- Windows Credential Manager contains an existing credential for `git:https://github.com`.
- Credential values were not read or displayed.

Set a different author identity for this repository:

```powershell
git config --local user.name "Your Name"
git config --local user.email "you@example.com"
```

The HTTPS `origin` remote is `https://github.com/kkcherukuri/adk-trailhead.git`.
Update GitHub authentication by removing the `git:https://github.com` entry in Windows Credential Manager, then run `git fetch` or `git push` and complete the sign-in prompt from Git Credential Manager.
