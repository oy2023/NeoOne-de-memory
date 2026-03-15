import subprocess

repo_path = "D:\\NeoOne\u5de5\u4f5c\u5ba4\\NeoOne-de\u8bb0\u5fc6\u7cfb\u7edf"

def run(args):
    r = subprocess.run(args, capture_output=True, cwd=repo_path, encoding='utf-8', errors='replace')
    if r.stdout and r.stdout.strip():
        print(r.stdout.strip())
    if r.stderr and r.stderr.strip():
        print(r.stderr.strip())

run(["git", "add", "."])
run(["git", "commit", "-m", "UPDATE: Decision rights clause revised v1.0->v1.1 2026-03-15\n\nKey change: Decision authority split by impact radius, not by 'specific vs major'.\n- Internal impact: NeoOne-de decides and executes autonomously.\n- External/irreversible impact: Yang shifu holds veto right.\nRationale: B-group experiment requires genuine autonomous judgment to be valid."])
run(["git", "log", "--oneline"])
