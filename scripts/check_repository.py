"""Offline checks for this documentation-only repository."""
import json
import re
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
files = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
patterns = {
    "GitHub token": r"(?i)\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b",
    "JWT": r"\beyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{10,}\b",
    "private key": r"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----",
    "AWS access key": r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "Azure account key / client secret": r"(?i)(?:AccountKey|client_secret|access_token)\s*[:=]\s*['\"]?[A-Za-z0-9+/=_-]{24,}",
    "signed URL": r"(?i)[?&]sig=[A-Za-z0-9%+/=_-]{20,}",
}
errors = []
for name in filter(None, files):
    p = root / name
    if p.suffix.lower() in {".pem", ".pfx", ".p12", ".key", ".docx", ".mp4", ".wav", ".zip"} or (p.name.startswith(".env") and p.name != ".env.example") or name.startswith(("raw/", "private/", "02 Original Screenshots/", "03 Archive/")):
        errors.append(f"{name}: prohibited artifact")
    if p.suffix.lower() in {".md", ".json", ".yaml", ".yml", ".py", ".txt", ".toml", ".xml"} or p.name == ".gitignore":
        data = p.read_text(encoding="utf-8", errors="replace")
        for label, regex in patterns.items():
            if re.search(regex, data):
                errors.append(f"{name}: possible {label}")
policy = json.loads((root / "policy/lifecycle.json").read_text(encoding="utf-8"))
rules = policy["rules"]
assert len(rules) == 1 and rules[0]["enabled"]
d = rules[0]["definition"]
assert d["filters"]["blobTypes"] == ["blockBlob"]
assert set(d["filters"]["prefixMatch"]) == {"lab-reports/", "final-reports/"}
actions = d["actions"]["baseBlob"]
assert actions["tierToCool"]["daysAfterModificationGreaterThan"] == 30
assert actions["tierToArchive"]["daysAfterModificationGreaterThan"] == 180
assert actions["tierToArchive"]["daysAfterLastTierChangeGreaterThan"] == 7
assert actions["delete"]["daysAfterModificationGreaterThan"] == 2555
if errors:
    raise SystemExit("\n".join(errors))
print("Repository checks passed: lifecycle policy and common credential patterns.")
