# log_triage_agent

An AI agent that triages log files. Simple rules flag suspicious lines, then Gemini investigates them and writes a short report.

## How it works

1. `agent.py` asks Gemini to triage the log.
2. Gemini chooses which tools to call:
   - `scan_log` runs the rule-based scanner in `triage.py`
   - `search_log` finds lines containing some text, such as an IP address or username
3. The tool results go back to Gemini, which can call more tools (up to a set limit).
4. It reports what happened, how serious it looks and what to check next.

Lines starting with `->` show each tool call.

## Setup

You need Python 3 and a [Gemini API key](https://aistudio.google.com/apikey).

```
git clone https://github.com/Dreakentimama/log_triage_agent.git
cd log_triage_agent
pip install google-genai python-dotenv
```

Create a file called `.env` in the project folder:

```
GEMINI_API_KEY=your-key-here
```

`.env` is listed in `.gitignore`. Never commit your key.

## Run

Full agent:

```
python agent.py sample.log
```

Rule-based scan only (no API key needed):

```
python triage.py sample.log
```

## What the rules detect

- Failed SSH logins
- sudo commands
- Path traversal attempts (`../`)

A flagged line is a lead to check, not proof of an attack. For example, many sudo commands are normal.

## Limitations

- Pattern matching is simple and misses disguised attacks, such as URL-encoded paths.
- The model can be wrong or overstate a threat. Check its report against the log.
- Log lines are untrusted input and could contain prompt injection. The agent is told to ignore instructions in them, but this is not a guarantee. Its tools only read the given log.
- Log contents are sent to Google. On the free tier they may be used to improve Google's products, so use made-up or non-sensitive logs only.