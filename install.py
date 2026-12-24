"""Install Sprint Monitor into a user profile or one project."""
import argparse
import os
import shutil
import uuid
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "sprint-monitor"
START = "<!-- sprint-monitor:begin -->"
END = "<!-- sprint-monitor:end -->"
RULE = """For every major engineering sprint, milestone, release, multi-step feature,
migration, large refactor or systemic bug fix, load $sprint-monitor before
implementation. Show kickoff and closeout for each sprint. Preserve evidence,
Gantt history and unresolved work across sessions. Use Ponytail when available.
Keep status requests read-only and skip unrelated trivial changes."""


def install(base, config):
    target = base / ".agents" / "skills" / "sprint-monitor"
    override = config / "AGENTS.override.md"
    doc = override if override.is_file() and override.read_bytes().strip() else config / "AGENTS.md"
    if target.is_symlink() or doc.is_symlink():
        raise ValueError("Review symlinked install paths manually")
    original = doc.read_bytes() if doc.exists() else b""
    text = original.decode("utf-8")
    newline = "\r\n" if "\r\n" in text else "\n"
    block = newline.join([START, *RULE.splitlines(), END])
    if START in text or END in text:
        if text.count(START) != 1 or text.count(END) != 1 or text.index(START) >= text.index(END):
            raise ValueError("Ambiguous markers. Inspect instructions first.")
        updated = text.split(START)[0] + block + text.split(END)[1]
    elif "<!-- sprint-monitor:start -->" in text:
        raise ValueError("Review existing v1 sprint instructions before installing.")
    else:
        updated = text + (newline * 2 if text else "") + block + newline
    paths = ["SKILL.md", "agents/openai.yaml", "scripts/monitor.py"]
    if target.exists():
        if any(not (target/p).is_file() or (target/p).read_bytes() != (SOURCE/p).read_bytes()
               for p in paths):
            raise ValueError(f"Existing skill differs. Move it to a backup first: {target}")
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        staging = target.parent / (".sprint-stage-" + uuid.uuid4().hex)
        staging.mkdir()
        try:
            for p in paths:
                (staging/p).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(SOURCE/p, staging/p)
            staging.rename(target)
        finally:
            if staging.exists():
                shutil.rmtree(staging)
    if text != updated:
        config.mkdir(parents=True, exist_ok=True)
        if doc.exists():
            with (config / (doc.name+".backup-"+uuid.uuid4().hex)).open("xb") as backup:
                backup.write(original)
                print("Backup", backup.name)
        with (config / (".sprint-tmp-"+uuid.uuid4().hex)).open("xb") as tmp:
            tmp.write(updated.encode("utf-8"))
        if (doc.read_bytes() if doc.exists() else b"") != original:
            raise ValueError("Concurrent edit. Inspect instructions and retry.")
        os.replace(tmp.name, doc)
    if doc.read_bytes() != updated.encode("utf-8"):
        raise ValueError("Instruction verification failed")
    print("Skill", target, "\nInstructions", doc)
    if doc == override:
        print("Active override selected. Removing it also removes the rule.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--project", type=Path, help="Existing project root instead of user profile")
    args = cli.parse_args()
    if args.project:
        if not args.project.is_dir():
            cli.error("Project directory does not exist")
        install(args.project.resolve(), args.project.resolve())
    else:
        install(Path.home(), Path(os.environ.get("CODEX_HOME") or Path.home()/".codex"))
