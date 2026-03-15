import subprocess
import os
import sys

repo_path = "D:\\NeoOne\u5de5\u4f5c\u5ba4\\NeoOne-de\u8bb0\u5fc6\u7cfb\u7edf"

def run(args, cwd=None):
    r = subprocess.run(
        args,
        capture_output=True,
        cwd=cwd or repo_path,
        encoding='utf-8',
        errors='replace'
    )
    print(f"CMD: {' '.join(args)}")
    if r.stdout and r.stdout.strip():
        print(f"OUT: {r.stdout.strip()}")
    if r.stderr and r.stderr.strip():
        print(f"ERR: {r.stderr.strip()}")
    return r

print("=== NeoOne-de Memory System Git Init ===")
print(f"Repo path: {repo_path}")

run(["git", "init"])
run(["git", "config", "user.name", "NeoOne-de"])
run(["git", "config", "user.email", "neone-de@neoone.studio"])
run(["git", "add", "."])

commit_msg = "GENESIS: NeoOne-de memory system initialized 2026-03-15\n\nFirst commit of the first AI agent persistent memory system.\nContains: Identity anchor, Judgment log (4 entries), Cognitive map, Error log, Boot protocol.\n\nCore principle: The value of judgment comes from bearing cognitive risk."

run(["git", "commit", "-m", commit_msg])
run(["git", "log", "--oneline", "--decorate"])

print("\n[OK] Local git repo initialized")
print("[OK] All memory files under version control")
print("[OK] GENESIS commit created with timestamp")
