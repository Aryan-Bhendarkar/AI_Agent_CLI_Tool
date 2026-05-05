"""
tools.py — Everything the agent can DO on your computer.

Each function takes `args` (dict or string) and returns a result string.
The TOOL_MAP at the bottom connects tool names to their functions.
"""

import subprocess
from pathlib import Path


# ── Tool 1: Create a folder ────────────────────────────────────────────────────

def create_directory(args) -> str:
    path = args if isinstance(args, str) else args.get("path", "")
    Path(path.strip()).mkdir(parents=True, exist_ok=True)
    return f"Directory '{path}' created"


# ── Tool 2: Write a file (creates the file + any missing parent folders) ───────

def write_file(args) -> str:
    path    = args.get("path", "").strip()
    content = args.get("content", "")
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(content, encoding="utf-8")
    return f"File '{path}' written ({len(content)} chars)"


# ── Tool 3: Append to an existing file (for large files split into chunks) ─────

def append_to_file(args) -> str:
    path    = args.get("path", "").strip()
    content = args.get("content", "")
    with open(path, "a", encoding="utf-8") as f:
        f.write(content)
    return f"Appended {len(content)} chars to '{path}'"


# ── Tool 4: Read a file ────────────────────────────────────────────────────────

def read_file(args) -> str:
    path = args if isinstance(args, str) else args.get("path", "")
    try:
        return Path(path.strip()).read_text(encoding="utf-8")
    except FileNotFoundError:
        return f"File not found: {path}"


# ── Tool 5: Run any shell command ──────────────────────────────────────────────

def execute_command(args) -> str:
    cmd = args if isinstance(args, str) else args.get("cmd", "")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        return (result.stdout or result.stderr or "Done")[:2000]
    except subprocess.TimeoutExpired:
        return "Command timed out"


# ── Registry: maps tool name strings → actual functions ───────────────────────
# The agent calls tools by name, so this dict is how we look them up at runtime.

TOOL_MAP = {
    "create_directory": create_directory,
    "write_file":       write_file,
    "append_to_file":   append_to_file,
    "read_file":        read_file,
    "execute_command":  execute_command,
}
