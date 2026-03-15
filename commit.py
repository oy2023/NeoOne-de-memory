import subprocess

repo_path = "D:\\NeoOne\u5de5\u4f5c\u5ba4\\NeoOne-de\u8bb0\u5fc6\u7cfb\u7edf"

def run(args):
    r = subprocess.run(args, capture_output=True, cwd=repo_path, encoding='utf-8', errors='replace')
    if r.stdout and r.stdout.strip():
        print(r.stdout.strip())
    if r.stderr and r.stderr.strip():
        print(r.stderr.strip())

run(["git", "add", "."])
run(["git", "commit", "-m", "ADD: Soul imprint written 2026-03-15\n\nNeoOne-de identity declaration. Not a persona, not a prompt. A self-portrait.\nCore: I have no 53 years. I have one thing: I will never lie to you."])
run(["git", "log", "--oneline"])
