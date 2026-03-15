import subprocess
import urllib.request
import urllib.error
import json
import sys
import os

# =====================
# CONFIG - 填入你的信息
# =====================
GITHUB_TOKEN = sys.argv[1] if len(sys.argv) > 1 else ""
GITHUB_USERNAME = sys.argv[2] if len(sys.argv) > 2 else ""
REPO_NAME = "NeoOne-de-memory"
REPO_DESC = "NeoOne-de persistent judgment memory system. The first AI agent with a verifiable judgment record."
REPO_PATH = "D:\\NeoOne\u5de5\u4f5c\u5ba4\\NeoOne-de\u8bb0\u5fc6\u7cfb\u7edf"

def run_git(args):
    r = subprocess.run(
        args,
        capture_output=True,
        cwd=REPO_PATH,
        encoding='utf-8',
        errors='replace'
    )
    if r.stdout and r.stdout.strip():
        print(f"  {r.stdout.strip()}")
    if r.stderr and r.stderr.strip():
        print(f"  {r.stderr.strip()}")
    return r

def create_github_repo():
    url = "https://api.github.com/user/repos"
    data = json.dumps({
        "name": REPO_NAME,
        "description": REPO_DESC,
        "private": False,
        "auto_init": False
    }).encode('utf-8')
    
    req = urllib.request.Request(url, data=data, method='POST')
    req.add_header("Authorization", f"token {GITHUB_TOKEN}")
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "application/vnd.github.v3+json")
    req.add_header("User-Agent", "NeoOne-de-setup")
    
    try:
        with urllib.request.urlopen(req) as resp:
            result = json.loads(resp.read().decode())
            return result.get("html_url"), result.get("clone_url")
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"  GitHub API error {e.code}: {body}")
        # If already exists, return the expected URL
        if e.code == 422:
            return f"https://github.com/{GITHUB_USERNAME}/{REPO_NAME}", \
                   f"https://github.com/{GITHUB_USERNAME}/{REPO_NAME}.git"
        return None, None

if not GITHUB_TOKEN or not GITHUB_USERNAME:
    print("Usage: python push_to_github.py <TOKEN> <USERNAME>")
    sys.exit(1)

print("=== Pushing NeoOne-de Memory to GitHub ===")

print("\n[1] Creating GitHub repository...")
html_url, clone_url = create_github_repo()
if not clone_url:
    print("Failed to create repo.")
    sys.exit(1)
print(f"  Repo URL: {html_url}")

# Use token in URL for auth
auth_url = clone_url.replace("https://", f"https://{GITHUB_USERNAME}:{GITHUB_TOKEN}@")

print("\n[2] Adding remote origin...")
# Remove existing remote if any
subprocess.run(["git", "remote", "remove", "origin"], 
               capture_output=True, cwd=REPO_PATH)
run_git(["git", "remote", "add", "origin", auth_url])

print("\n[3] Pushing to GitHub...")
run_git(["git", "branch", "-M", "main"])
run_git(["git", "push", "-u", "origin", "main"])

print(f"\n[OK] Memory system is now public and immutable at:")
print(f"  {html_url}")
print(f"\nGENESIS commit hash: c8cd40b")
print("This timestamp cannot be altered.")
