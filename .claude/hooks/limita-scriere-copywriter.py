"""Permite TikTok Copywriter să scrie numai în 05-OUTPUT/ (fără exemplele de voce)."""
import json
import os
import sys

try:
    data = json.load(sys.stdin)
    root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or data["cwd"])
    target = os.path.realpath(os.path.join(root, data["tool_input"]["file_path"]))
    output = os.path.join(root, "05-OUTPUT") + os.sep
    voice = os.path.join(output, "exemple-de-voce") + os.sep
    allowed = target.startswith(output) and not target.startswith(voice)
except Exception:
    allowed = False

if not allowed:
    print("Scriere blocată: Copywriterul salvează numai în 05-OUTPUT/ (nu în exemple-de-voce/).", file=sys.stderr)
    sys.exit(2)
