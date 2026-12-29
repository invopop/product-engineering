#!/usr/bin/env python3
"""Find and render Claude Code sessions for this repo, for the /retro skill.

Sessions are the JSONL transcripts Claude Code keeps under
~/.claude/projects/<encoded cwd>/. This script never modifies them.

  sessions.py list [--since ISO]     sessions with activity after ISO
  sessions.py render ID [--since ISO] compact Markdown transcript of one session

`--since` defaults to the watermark of the last retro pass recorded in
log.md ("retro through <ISO>"); with no watermark, every session is listed.
The current session (CLAUDE_CODE_SESSION_ID) is skipped by `list`: it is
the retro run itself.

The rendering keeps what a reviewer needs to spot corrections: the user's
words, the assistant's visible text, one line per tool call, errors and
interruptions, and the full content of edits to instruction files
(CLAUDE.md, .claude/). It drops thinking, system reminders, tool results and
subagent transcripts.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "log.md"
PROJECTS = Path.home() / ".claude" / "projects"
INSTRUCTION_PATHS = ("CLAUDE.md", "/.claude/")
WATERMARK_RE = re.compile(r"\bretro through (\d{4}-\d{2}-\d{2}T[0-9:.]+Z)")
TAG_RE = re.compile(r"<(system-reminder|ide_opened_file|ide_selection)>.*?</\1>", re.S)


def project_dir() -> Path:
    return PROJECTS / re.sub(r"[^A-Za-z0-9-]", "-", str(ROOT))


def last_watermark():
    if not LOG.exists():
        return None
    marks = WATERMARK_RE.findall(LOG.read_text(encoding="utf-8"))
    return max(marks) if marks else None


def read_records(path: Path):
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def blocks(message):
    content = message.get("content")
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return [b for b in content or [] if isinstance(b, dict)]


def session_summary(path: Path):
    first = last = title = None
    turns = 0
    skills = []
    for r in read_records(path):
        if r.get("type") == "ai-title":
            title = r.get("aiTitle")
        if r.get("type") not in ("user", "assistant") or r.get("isSidechain"):
            continue
        ts = r.get("timestamp")
        if ts:
            first = first or ts
            last = max(last or ts, ts)
        if r["type"] == "user" and not r.get("isMeta"):
            for b in blocks(r["message"]):
                if b.get("type") == "text":
                    turns += 1
                    m = re.search(r"<command-name>/(\S+)</command-name>", b["text"])
                    if m and m.group(1) not in skills:
                        skills.append(m.group(1))
                    break
        if r["type"] == "assistant":
            for b in blocks(r["message"]):
                if b.get("type") == "tool_use" and b.get("name") == "Skill":
                    name = (b.get("input") or {}).get("skill")
                    if name and name not in skills:
                        skills.append(name)
    return {
        "id": path.stem,
        "first": first,
        "last": last,
        "title": title,
        "user_turns": turns,
        "skills": skills,
    }


def cmd_list(args):
    since = args.since or last_watermark()
    current = os.environ.get("CLAUDE_CODE_SESSION_ID")
    pdir = project_dir()
    if not pdir.exists():
        print(f"no session directory at {pdir}", file=sys.stderr)
        return 1
    rows = []
    for path in sorted(pdir.glob("*.jsonl")):
        if path.stem == current:
            continue
        s = session_summary(path)
        if not s["last"] or s["user_turns"] == 0:
            continue
        if since and s["last"] <= since:
            continue
        rows.append(s)
    rows.sort(key=lambda s: s["first"])
    print(f"since: {since or '(none, all sessions)'}")
    print(f"now:   {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')}")
    print(f"{len(rows)} session(s)\n")
    for s in rows:
        skills = ", ".join("/" + k for k in s["skills"]) or "-"
        print(f"{s['id']}  {s['first']} .. {s['last']}  turns={s['user_turns']}  skills={skills}")
        print(f"    {s['title'] or '(untitled)'}")
    return 0


def clean_user_text(text: str) -> str:
    text = TAG_RE.sub("", text)
    m = re.search(r"<command-name>(/\S+)</command-name>\s*<command-args>(.*?)</command-args>", text, re.S)
    if m:
        return f"{m.group(1)} {m.group(2).strip()}".strip()
    text = re.sub(r"<command-message>.*?</command-message>", "", text, flags=re.S)
    text = re.sub(r"</?pasted_content[^>]*>", "", text)
    return text.strip()


def is_instruction_file(path: str) -> bool:
    return any(p in path for p in INSTRUCTION_PATHS)


def tool_line(name: str, inp: dict) -> str:
    inp = inp or {}
    if name in ("Read", "Write", "Edit"):
        path = inp.get("file_path", "")
        rel = path.replace(str(ROOT) + "/", "")
        if name != "Read" and is_instruction_file(path):
            body = inp.get("content") or f"-\n{inp.get('old_string', '')}\n+\n{inp.get('new_string', '')}"
            return f"{name} {rel}\n```\n{body.strip()}\n```"
        return f"{name} {rel}"
    if name == "Bash":
        cmd = inp.get("command", "")
        line = f"Bash: {inp.get('description') or cmd[:160]}"
        if is_instruction_file(cmd):
            line += f"\n```\n{cmd.strip()}\n```"
        return line
    if name == "Skill":
        return f"Skill /{inp.get('skill')} {inp.get('args', '') or ''}".strip()
    if name == "Agent":
        return f"Agent {inp.get('subagent_type', '')}: {inp.get('description', '')}"
    if name == "AskUserQuestion":
        qs = "; ".join(q.get("question", "") for q in inp.get("questions", []))
        return f"AskUserQuestion: {qs}"
    summary = json.dumps(inp)[:160]
    return f"{name} {summary}"


def cmd_render(args):
    since = args.since or last_watermark()
    path = project_dir() / f"{args.id}.jsonl"
    if not path.exists():
        print(f"no session {args.id}", file=sys.stderr)
        return 1
    summary = session_summary(path)
    out = [f"# Session {summary['id']}", "",
           f"Title: {summary['title'] or '(untitled)'}",
           f"Span: {summary['first']} .. {summary['last']}", ""]
    marked = since is None
    tool_names = {}
    for r in read_records(path):
        if r.get("type") not in ("user", "assistant") or r.get("isSidechain"):
            continue
        ts = r.get("timestamp", "")
        if not marked and ts > since:
            out.append(f"---- previously reviewed up to {since}; everything below is new ----\n")
            marked = True
        if r["type"] == "assistant":
            for b in blocks(r["message"]):
                if b.get("type") == "text" and b["text"].strip():
                    out.append(f"**assistant** ({ts[11:19]})\n{b['text'].strip()}\n")
                elif b.get("type") == "tool_use":
                    tool_names[b.get("id")] = b.get("name")
                    out.append(f"> {tool_line(b.get('name'), b.get('input'))}")
            continue
        for b in blocks(r["message"]):
            if b.get("type") == "text":
                if r.get("isMeta"):
                    continue
                text = clean_user_text(b["text"])
                if not text:
                    continue
                if text.startswith("<task-notification>"):
                    continue
                label = "**USER**"
                if "[Request interrupted by user" in text:
                    label = "**USER (interrupted the assistant)**"
                out.append(f"{label} ({ts[11:19]})\n{text}\n")
            elif b.get("type") == "tool_result":
                name = tool_names.get(b.get("tool_use_id"), "tool")
                content = b.get("content")
                if isinstance(content, list):
                    content = " ".join(c.get("text", "") for c in content if isinstance(c, dict))
                content = (content or "").strip()
                if b.get("is_error"):
                    out.append(f"> {name} ERROR: {content[:300]}")
                elif "[Request interrupted by user" in content:
                    out.append(f"**USER interrupted {name}** ({ts[11:19]})\n{content[:300]}\n")
                elif name == "AskUserQuestion":
                    out.append(f"**USER answered** ({ts[11:19]})\n{content[:1500]}\n")
    print("\n".join(out))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list")
    p.add_argument("--since")
    p.set_defaults(fn=cmd_list)
    p = sub.add_parser("render")
    p.add_argument("id")
    p.add_argument("--since")
    p.set_defaults(fn=cmd_render)
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
