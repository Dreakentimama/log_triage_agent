# log-triage-agent

Flags suspicious lines in log files.

## Run
```
python triage.py sample.log
```

## Detects
Failed SSH logins, sudo commands and path traversal attempts.

## Limitations
Simple pattern matching only. It misses encoded attacks and does not yet use AI.

## Next
Add a model that explains each flagged line.