#!/usr/bin/env python3
"""Run one of the security-skills Agent Skills through OpenRouter.

Usage:
    export OPENROUTER_API_KEY="sk-or-v1-..."
    python3 examples/openrouter_skill.py --skill pentest-playbooks \
        --prompt "Review this API for IDOR and JWT flaws."

The script loads the selected SKILL.md and gives the model three tools:
read_file, list_directory, and run_command (scoped to the skill repository).
Only the Python standard library is required.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_URL = "https://openrouter.ai/api/v1/chat/completions"
SKILLS = ("pentest-playbooks", "web-pentest-methodology", "mobile-sast")
MAX_FILE_CHARS = 200_000
MAX_TOOL_OUTPUT = 20_000

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a text file from the skill repository. Paths may be relative to the repository root or to the selected skill directory.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "File path to read."},
                    "offset": {"type": "integer", "description": "Optional starting line (1-based)."},
                    "limit": {"type": "integer", "description": "Optional number of lines to return."},
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_directory",
            "description": "List files and directories under a path in the skill repository.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Directory path, relative to repo root or skill directory."},
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "run_command",
            "description": "Run a shell command with the skill repository as the working directory. Use for helper scripts such as mobile-sast scripts/review_plan.py.",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {"type": "string", "description": "Shell command to run."},
                },
                "required": ["command"],
            },
        },
    },
]


def resolve_path(repo: Path, skill_dir: Path, raw_path: str) -> Path:
    candidate = Path(raw_path).expanduser()
    if candidate.is_absolute():
        path = candidate.resolve()
    else:
        path = (repo / candidate).resolve()
        if not path.exists():
            alt = (skill_dir / candidate).resolve()
            if alt.exists():
                path = alt
    if path != repo and repo not in path.parents:
        raise ValueError(f"Path escapes the repository: {raw_path}")
    return path


def tool_read_file(repo: Path, skill_dir: Path, args: dict) -> str:
    path = resolve_path(repo, skill_dir, args["path"])
    if not path.is_file():
        return f"Error: not a file: {args['path']}"
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        return f"Error reading file: {exc}"
    start = max(int(args.get("offset") or 1), 1) - 1
    limit = int(args.get("limit") or len(lines))
    selected = lines[start : start + limit]
    text = "\n".join(f"{start + i + 1}: {line}" for i, line in enumerate(selected))
    if len(text) > MAX_FILE_CHARS:
        text = text[:MAX_FILE_CHARS] + "\n...[truncated]"
    return text or "(empty file)"


def tool_list_directory(repo: Path, skill_dir: Path, args: dict) -> str:
    path = resolve_path(repo, skill_dir, args.get("path") or ".")
    if not path.is_dir():
        return f"Error: not a directory: {args.get('path')}"
    entries = sorted(path.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
    lines = []
    for entry in entries[:500]:
        suffix = "/" if entry.is_dir() else ""
        lines.append(f"{entry.relative_to(repo)}{suffix}")
    if len(entries) > 500:
        lines.append(f"... ({len(entries) - 500} more entries)")
    return "\n".join(lines) or "(empty directory)"


def tool_run_command(repo: Path, args: dict) -> str:
    command = args["command"]
    try:
        proc = subprocess.run(
            command,
            shell=True,
            cwd=repo,
            capture_output=True,
            text=True,
            timeout=120,
        )
    except subprocess.TimeoutExpired:
        return "Error: command timed out after 120 seconds."
    output = (proc.stdout or "") + (("\n[stderr]\n" + proc.stderr) if proc.stderr else "")
    output = output.strip() or "(no output)"
    return f"exit_code={proc.returncode}\n{output[:MAX_TOOL_OUTPUT]}"


def dispatch_tool(repo: Path, skill_dir: Path, name: str, raw_args: str) -> str:
    try:
        args = json.loads(raw_args or "{}")
    except json.JSONDecodeError as exc:
        return f"Error: invalid tool arguments: {exc}"
    try:
        if name == "read_file":
            return tool_read_file(repo, skill_dir, args)
        if name == "list_directory":
            return tool_list_directory(repo, skill_dir, args)
        if name == "run_command":
            return tool_run_command(repo, args)
        return f"Error: unknown tool: {name}"
    except Exception as exc:  # noqa: BLE001 - return tool errors to the model
        return f"Error: {exc}"


def chat(api_key: str, model: str, messages: list[dict], timeout: int) -> dict:
    body = json.dumps(
        {
            "model": model,
            "messages": messages,
            "tools": TOOLS,
            "tool_choice": "auto",
        }
    ).encode("utf-8")
    request = Request(
        API_URL,
        data=body,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/abhicyber100/security-skills",
            "X-Title": "security-skills",
        },
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"OpenRouter API error ({exc.code}): {detail}") from exc
    except URLError as exc:
        raise SystemExit(f"Network error calling OpenRouter: {exc}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a security-skills skill through OpenRouter.")
    parser.add_argument("--skill", required=True, choices=SKILLS, help="Skill to load.")
    parser.add_argument("--prompt", required=True, help="Task for the model.")
    parser.add_argument("--model", default="openrouter/auto", help="OpenRouter model ID.")
    parser.add_argument(
        "--repo",
        default=str(Path(__file__).resolve().parent.parent),
        help="Path to the security-skills repository.",
    )
    parser.add_argument("--max-steps", type=int, default=12, help="Maximum tool-call rounds.")
    parser.add_argument("--timeout", type=int, default=180, help="Per-request timeout in seconds.")
    args = parser.parse_args()

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise SystemExit("Set OPENROUTER_API_KEY before running this script.")

    repo = Path(args.repo).expanduser().resolve()
    skill_dir = repo / args.skill
    skill_md_path = skill_dir / "SKILL.md"
    if not skill_md_path.is_file():
        raise SystemExit(f"Skill not found: {skill_md_path}")

    skill_md = skill_md_path.read_text(encoding="utf-8")
    system_prompt = f"""You are assisting with authorized security work.

Selected Agent Skill: {args.skill}
Skill directory: {skill_dir}
Repository root: {repo}

Follow the skill instructions below. Use read_file/list_directory to open referenced
files on demand (do not guess their contents). Resolve relative references such as
`references/...` or `scripts/...` against the skill directory. Use run_command for
helper scripts when needed. Confirm target authorization before active testing and
prefer the least-invasive proof.

--- SKILL.md ---
{skill_md}
--- END SKILL.md ---
"""

    messages: list[dict] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.prompt},
    ]

    for step in range(args.max_steps):
        data = chat(api_key, args.model, messages, args.timeout)
        if "error" in data:
            raise SystemExit(f"OpenRouter error: {data['error']}")
        message = data["choices"][0]["message"]
        messages.append(message)
        tool_calls = message.get("tool_calls") or []
        if not tool_calls:
            print(message.get("content") or "")
            return 0
        for call in tool_calls:
            fn = call["function"]
            name = fn["name"]
            print(f"[tool] {name}: {fn.get('arguments', '')[:200]}", file=sys.stderr)
            result = dispatch_tool(repo, skill_dir, name, fn.get("arguments", "{}"))
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call["id"],
                    "content": result,
                }
            )

    print("Reached --max-steps without a final answer.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
