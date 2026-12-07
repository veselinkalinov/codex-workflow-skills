#!/usr/bin/env python3
"""Validate Codex agent-readiness files in a repository. Read-only.

Usage: python validate_readiness.py <repo-path> [--max-bytes N]

Prints PASS / FAIL / WARN / NOT RUN lines. Exit code 1 if any FAIL.
This checks structure, not truth: confirm formats against the official docs.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:
    import tomllib as toml
except ImportError:  # Python < 3.11
    try:
        import tomli as toml
    except ImportError:
        toml = None

# Keys the Codex docs say project-local .codex/config.toml ignores (re-verify against current docs).
IGNORED_PROJECT_KEYS = [
    "openai_base_url", "chatgpt_base_url", "apps_mcp_product_sku", "model_provider",
    "model_providers", "notify", "profile", "profiles",
    "experimental_realtime_ws_base_url", "otel",
]
# These session fields do not override the parent from a standalone agent file.
INHERITED_AGENT_KEYS = ("sandbox_mode", "approval_policy", "model_provider",
                        "service_tier", "mcp_servers")
DATED_MODEL_RE = re.compile(r"\b[a-z0-9][a-z0-9.\-]*-(?:20\d{2}-\d{2}-\d{2}|20\d{6})\b")
SECRET_RES = [
    re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    re.compile(r"\bghp_[A-Za-z0-9]{30,}"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"(?i)\b(api[_-]?key|secret|token|password)\b\s*[=:]\s*['\"]?[A-Za-z0-9/+_\-]{16,}"),
]
AUTO_DELEGATION_RE = re.compile(r"(?i)\b(auto(matically)?)[\s\-]+(delegat|spawn|rout|switch)")
PLACEHOLDER_RE = re.compile(r"(?i)\b(TODO|TBD|FIXME|lorem ipsum)\b|<your[\w\- ]*>|\[project name\]")
ASSET_SUFFIXES = {
    ".png", ".jpg", ".jpeg", ".gif", ".ico", ".svg", ".pdf", ".webp",
    ".woff", ".woff2", ".ttf", ".otf", ".mp3", ".mp4", ".wav", ".zip",
}

results = []


def report(status, msg):
    results.append(status)
    print(f"{status}: {msg}")


def rel(p, root):
    try:
        return str(Path(p).relative_to(root))
    except ValueError:
        return str(p)


def read_text(p):
    try:
        return Path(p).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        report("FAIL", f"cannot read {p}: {exc}")
        return ""


def load_toml(p, root):
    if toml is None:
        report("NOT RUN", f"{rel(p, root)}: no TOML parser (need Python 3.11+ or tomli)")
        return None
    try:
        with open(p, "rb") as fh:
            data = toml.load(fh)
        report("PASS", f"{rel(p, root)} parses as TOML")
        return data
    except Exception as exc:  # noqa: BLE001
        report("FAIL", f"{rel(p, root)} is not valid TOML: {exc}")
        return None


def frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*(\n|$)", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip("'\"")
    return out


def agent_files(root):
    files = []
    for name in ("AGENTS.md", "AGENTS.override.md", "README.md"):
        if (root / name).is_file():
            files.append(root / name)
    for base in (root / ".codex", root / ".agents"):
        if base.is_dir():
            files += [p for p in base.rglob("*") if p.is_file() and ".git" not in p.parts]
    files += [p for name in ("AGENTS.md", "AGENTS.override.md") for p in root.rglob(name)
              if p != root / name
              and not any(part in (".git", "node_modules", ".venv", "venv") for part in p.parts)]
    seen, uniq = set(), []
    for p in files:
        if p not in seen:
            seen.add(p)
            uniq.append(p)
    return uniq


def check_instructions(root, max_bytes):
    candidates = (root / "AGENTS.override.md", root / "AGENTS.md")
    agents = next((path for path in candidates if path.is_file() and path.stat().st_size), None)
    if agents is not None:
        size = agents.stat().st_size
        report("PASS" if size <= max_bytes else "FAIL",
               f"{agents.name} is {size} bytes (budget {max_bytes}; confirm project_doc_max_bytes in docs)")
    else:
        report("FAIL", "no nonempty root AGENTS.md or AGENTS.override.md; verify any configured fallback manually")
    if not (root / "README.md").is_file():
        report("FAIL", "README.md is missing")
    else:
        report("PASS", "README.md exists")


def check_config(root):
    cfg = root / ".codex" / "config.toml"
    if not cfg.is_file():
        report("WARN", ".codex/config.toml not present (fine if no project config is needed)")
        return None
    data = load_toml(cfg, root)
    if data is None:
        return None
    bad = [k for k in IGNORED_PROJECT_KEYS if k in data]
    report("FAIL" if bad else "PASS",
           f"project config sets keys Codex ignores: {bad}" if bad else "no ignored keys in project config")
    if data.get("approval_policy") == "untrusted":
        report("FAIL", "approval_policy = \"untrusted\" is retired")
    if data.get("approval_policy") == "never":
        report("WARN", "approval_policy = \"never\": confirm the user asked for it and the risk is stated")
    if data.get("sandbox_mode") == "danger-full-access":
        report("WARN", "sandbox_mode = \"danger-full-access\": confirm the user asked for it")
    return data


def check_model_names(files, root):
    hits = []
    for p in files:
        if p.suffix in (".toml", ".json", ".yaml", ".yml", ".example") or p.name.endswith(".config.toml.example"):
            for m in DATED_MODEL_RE.finditer(read_text(p)):
                hits.append(f"{rel(p, root)}: {m.group(0)}")
    report("FAIL" if hits else "PASS",
           f"dated model IDs found (use undated names): {hits}" if hits else "no dated model IDs in config files")


def check_subagents(root, cfg):
    adir = root / ".codex" / "agents"
    names = {}
    if adir.is_dir():
        for p in sorted(adir.glob("*.toml")):
            data = load_toml(p, root)
            if data is None:
                continue
            missing = [k for k in ("name", "description", "developer_instructions") if not data.get(k)]
            if missing:
                report("FAIL", f"{rel(p, root)} missing required fields {missing}")
            else:
                report("PASS", f"{rel(p, root)} has required fields")
            inherited = [key for key in INHERITED_AGENT_KEYS if key in data]
            if inherited:
                report("FAIL", f"{rel(p, root)} sets parent session fields that cannot override "
                       f"the parent here: {', '.join(inherited)}")
            n = data.get("name")
            if n is not None and not isinstance(n, str):
                report("FAIL", f"{rel(p, root)} agent name must be a string")
            elif n in names:
                report("FAIL", f"duplicate agent name {n!r}: {rel(p, root)} and {names[n]}")
            elif n:
                names[n] = rel(p, root)
            if "model" not in data:
                report("WARN", f"{rel(p, root)} sets no model (inherits parent); confirm that is intended")
    if cfg and isinstance(cfg.get("agents"), dict):
        for role, val in cfg["agents"].items():
            if not isinstance(val, dict) or "config_file" not in val:
                continue
            config_file = val["config_file"]
            if not isinstance(config_file, str) or not config_file.strip():
                report("FAIL", f"[agents.{role}] config_file must be a non-empty path string")
                continue
            target = root / ".codex" / config_file
            exists = target.is_file()
            report("PASS" if exists else "FAIL",
                   f"[agents.{role}] config_file {'exists' if exists else 'not found'}")
    if not adir.is_dir() and not (cfg and cfg.get("agents")):
        report("PASS", "no subagents configured (valid if no concrete job)")


def hook_commands(obj):
    """Yield command strings from a hooks.json-style or inline-TOML hooks structure."""
    if isinstance(obj, dict):
        if obj.get("type") == "command" and isinstance(obj.get("command"), str):
            yield obj["command"]
        for v in obj.values():
            yield from hook_commands(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from hook_commands(v)


def check_hooks(root, cfg):
    hj = root / ".codex" / "hooks.json"
    cmds = []
    has_json = hj.is_file()
    has_inline = bool(cfg and "hooks" in cfg)
    if has_json:
        try:
            data = json.loads(read_text(hj))
            report("PASS", ".codex/hooks.json parses as JSON")
            cmds += list(hook_commands(data))
        except json.JSONDecodeError as exc:
            report("FAIL", f".codex/hooks.json is not valid JSON: {exc}")
    if has_inline:
        cmds += list(hook_commands(cfg["hooks"]))
    if has_json and has_inline:
        report("WARN", "both hooks.json and inline [hooks] exist in one layer; use one")
    if not (has_json or has_inline):
        report("PASS", "no hooks configured (valid if no deterministic enforcement is needed)")
        return
    for cmd in cmds:
        expanded = cmd.replace("$(git rev-parse --show-toplevel)", str(root))
        for m in re.finditer(r"[\"']?((?:/|\.)[^\s\"']*\.codex/hooks/[^\s\"']+|\.codex/hooks/[^\s\"']+)", expanded):
            raw = m.group(1)
            path = Path(raw) if os.path.isabs(raw) else root / raw
            if not path.is_file():
                report("FAIL", f"hook script not found: {raw}")
            elif not os.access(path, os.X_OK):
                report("FAIL", f"hook script not executable: {rel(path, root)} (chmod +x)")
            else:
                report("PASS", f"hook script exists and is executable: {rel(path, root)}")


def check_skills(root):
    sdir = root / ".agents" / "skills"
    if (root / ".codex" / "skills").is_dir():
        report("WARN", ".codex/skills/ exists; repo skills are scanned from .agents/skills (confirm in docs)")
    if not sdir.is_dir():
        report("PASS", "no repo skills (valid if no recurring workflow)")
        return
    for d in sorted(p for p in sdir.iterdir() if p.is_dir()):
        sk = d / "SKILL.md"
        if not sk.is_file():
            report("FAIL", f"{rel(d, root)} has no SKILL.md")
            continue
        fm = frontmatter(read_text(sk))
        if not fm or not fm.get("name") or not fm.get("description"):
            report("FAIL", f"{rel(sk, root)} needs frontmatter with name and description")
        elif fm["name"] != d.name:
            report("FAIL", f"{rel(sk, root)} name {fm['name']!r} does not match folder {d.name!r}")
        else:
            report("PASS", f"{rel(sk, root)} frontmatter ok")
        oy = d / "agents" / "openai.yaml"
        if oy.is_file():
            try:
                import yaml  # type: ignore
                yaml.safe_load(read_text(oy))
                report("PASS", f"{rel(oy, root)} parses as YAML")
            except ImportError:
                report("NOT RUN", f"{rel(oy, root)}: PyYAML not installed")
            except Exception as exc:  # noqa: BLE001
                report("FAIL", f"{rel(oy, root)} is not valid YAML: {exc}")


def check_project_marketplace(root):
    path = root / ".agents" / "plugins" / "marketplace.json"
    if not path.is_file():
        return
    try:
        data = json.loads(read_text(path))
    except json.JSONDecodeError as exc:
        report("FAIL", f"{rel(path, root)} is not valid JSON: {exc}")
        return
    if not isinstance(data, dict) or not isinstance(data.get("plugins"), list) or not data.get("name"):
        report("FAIL", f"{rel(path, root)} needs a marketplace name and a plugins array")
        return

    for entry in data["plugins"]:
        if not isinstance(entry, dict) or not entry.get("name"):
            report("FAIL", f"{rel(path, root)} has a plugin entry without a name")
            continue
        source = entry.get("source")
        if isinstance(source, dict):
            if source.get("source") != "local":
                continue
            source = source.get("path")
        if not isinstance(source, str) or not source.startswith("./"):
            report("FAIL", f"{entry['name']}: local marketplace source must start with ./")
            continue
        try:
            directory = (root / source).resolve()
        except (OSError, RuntimeError, ValueError) as exc:
            report("FAIL", f"{entry['name']}: cannot resolve marketplace source: {exc}")
            continue
        if directory != root and root not in directory.parents:
            report("FAIL", f"{entry['name']}: marketplace source leaves the repo")
            continue
        if not any((directory / manifest).is_file()
                   for manifest in ("plugin.json", ".codex-plugin/plugin.json")):
            report("FAIL", f"{entry['name']}: no plugin manifest at {rel(directory, root)}")
            continue
        report("PASS", f"{entry['name']}: local marketplace source and manifest exist")


def check_rules(root):
    rdir = root / ".codex" / "rules"
    if not rdir.is_dir():
        report("PASS", "no rules configured (valid if no command risks found)")
        return
    codex = shutil.which("codex")
    for p in sorted(rdir.glob("*.rules")):
        text = read_text(p)
        if "prefix_rule" not in text:
            report("FAIL", f"{rel(p, root)} has no prefix_rule")
            continue
        report("PASS", f"{rel(p, root)} uses prefix_rule")
        if re.search(r"decision\s*=\s*[\"']allow[\"']", text):
            report("WARN", f"{rel(p, root)} has an allow decision; allow runs outside the sandbox without asking")
        if "decision" not in text:
            report("WARN", f"{rel(p, root)} has a rule with no decision (defaults to allow)")
        if codex:
            try:
                r = subprocess.run([codex, "execpolicy", "check", "--pretty", "--rules", str(p), "--", "git", "status"],
                                   capture_output=True, text=True, timeout=30)
                report("PASS" if r.returncode == 0 else "FAIL",
                       f"codex execpolicy check on {rel(p, root)} exit {r.returncode}")
            except (OSError, subprocess.TimeoutExpired) as exc:
                report("WARN", f"codex execpolicy check could not run: {exc}")
        else:
            report("NOT RUN", f"codex binary not found; run codex execpolicy check on {rel(p, root)}")


PATH_TOKEN_RE = re.compile(r"`([^`\s]+)`|\]\(([^)\s#]+)\)")


def looks_like_path(tok):
    if tok.startswith(("http://", "https://", "mailto:", "-", "~", "$", "/", "<", "#")):
        return False
    if any(c in tok for c in "*?{}|=<>:"):
        return False
    if not ("/" in tok or re.search(r"\.[A-Za-z0-9]{1,5}$", tok)):
        return False
    return not re.fullmatch(r"\d+(\.\d+)+", tok)


def check_paths(root, files):
    targets = [p for p in files if p.name in ("AGENTS.md", "AGENTS.override.md")]
    bad, checked = [], 0
    for p in targets:
        if not p.is_file():
            continue
        for m in PATH_TOKEN_RE.finditer(read_text(p)):
            tok = (m.group(1) or m.group(2)).rstrip(".,;")
            if not looks_like_path(tok):
                continue
            checked += 1
            if not ((root / tok).exists() or (p.parent / tok).exists()):
                bad.append(f"{rel(p, root)} -> {tok}")
    report("FAIL" if bad else "PASS",
           f"referenced paths missing: {bad}" if bad else f"{checked} referenced paths in project instructions exist")


def norm_line(line):
    s = re.sub(r"^[\s>*\-\d.]+", "", line).strip().lower()
    return re.sub(r"\s+", " ", s)


def check_duplicates(root, files):
    cands = [p for p in files if p.suffix == ".md"]
    seen, dupes = {}, set()
    for p in cands:
        in_code = False
        for line in read_text(p).splitlines():
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code or line.lstrip().startswith("#") or line.strip().startswith("|") or len(line.strip()) < 25:
                continue
            key = norm_line(line)
            if len(key) < 25:
                continue
            if key in seen and seen[key] != p:
                dupes.add(f"{rel(seen[key], root)} / {rel(p, root)}")
            else:
                seen.setdefault(key, p)
    report("WARN" if dupes else "PASS",
           f"repeated lines across files: {sorted(dupes)[:5]}" if dupes else "no repeated lines across instruction files")


def check_content(root, files):
    secrets, claims, placeholders = [], [], []
    for p in files:
        if p.suffix.lower() in ASSET_SUFFIXES:
            continue
        text = read_text(p)
        for rx in SECRET_RES:
            if rx.search(text):
                secrets.append(rel(p, root))
                break
        if AUTO_DELEGATION_RE.search(text):
            claims.append(rel(p, root))
        if p.name in ("AGENTS.md", "SKILL.md") or ".codex" in p.parts:
            if PLACEHOLDER_RE.search(text):
                placeholders.append(rel(p, root))
    report("FAIL" if secrets else "PASS",
           f"possible secrets in: {sorted(set(secrets))}" if secrets else "no secret patterns in agent files")
    report("WARN" if claims else "PASS",
           f"wording implies automatic delegation in: {sorted(set(claims))}" if claims else "no automatic-delegation claims")
    report("WARN" if placeholders else "PASS",
           f"placeholder-like text in: {sorted(set(placeholders))}" if placeholders else "no placeholder-like text")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--max-bytes", type=int, default=32768,
                    help="AGENTS.md byte budget; default is an assumption, confirm project_doc_max_bytes in the docs")
    args = ap.parse_args()
    root = Path(args.repo).resolve()
    if not root.is_dir():
        print(f"FAIL: {root} is not a directory")
        return 1
    files = agent_files(root)
    check_instructions(root, args.max_bytes)
    cfg = check_config(root)
    check_model_names(files, root)
    check_subagents(root, cfg)
    check_hooks(root, cfg)
    check_skills(root)
    check_project_marketplace(root)
    check_rules(root)
    check_paths(root, files)
    check_duplicates(root, files)
    check_content(root, files)
    print(f"\nSummary: {results.count('PASS')} PASS, {results.count('WARN')} WARN, "
          f"{results.count('FAIL')} FAIL, {results.count('NOT RUN')} NOT RUN")
    return 1 if "FAIL" in results else 0


if __name__ == "__main__":
    sys.exit(main())
