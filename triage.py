import re, sys

RULES = {
    "failed login": r"Failed password",
    "sudo command": r"sudo:.*COMMAND=",
    "path traversal": r"\.\./",
}

with open(sys.argv[1], errors="replace") as log:
    for number, line in enumerate(log, 1):
        for name, pattern in RULES.items():
            if re.search(pattern, line):
                print(f"{number}: [{name}] {line.strip()}")