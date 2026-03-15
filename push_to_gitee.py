import subprocess
import urllib.request
import urllib.error
import json
import sys

# =====================
# Gitee推送脚本
# 用法：python push_to_gitee.py <ACCESS_TOKEN> <USERNAME>
# 
# 获取Token步骤：
#   1. 登录 https://gitee.com
#   2. 右上角头像 → 设置 → 安全设置 → 私人令牌
#   3. 生成新令牌，勾选 projects 权限
#   4. 复制token
# =====================

GITEE_TOKEN    = sys.argv[1] if len(sys.argv) > 1 else ""
GITEE_USERNAME = sys.argv[2] if len(sys.argv) > 2 else ""
REPO_NAME      = "NeoOne-de-memory"
REPO_DESC      = "NeoOne-de持续性判断记忆系统 | 第一个带时间戳可信判断记录的智能体"
REPO_PATH      = "D:\\NeoOne\u5de5\u4f5c\u5ba4\\NeoOne-de\u8bb0\u5fc6\u7cfb\u7edf"

def run_git(args):
    r = subprocess.run(
        args, capture_output=True, cwd=REPO_PATH,
        encoding='utf-8', errors='replace'
    )
    out = (r.stdout or "").strip()
    err = (r.stderr or "").strip()
    if out: print(f"  {out}")
    if err: print(f"  {err}")
    return r

def create_gitee_repo():
    url = "https://gitee.com/api/v5/user/repos"
    data = json.dumps({
        "name":        REPO_NAME,
        "description": REPO_DESC,
        "private":     False,
        "auto_init":   False,
        "access_token": GITEE_TOKEN
    }).encode('utf-8')
    req = urllib.request.Request(url, data=data, method='POST')
    req.add_header("Content-Type", "application/json;charset=UTF-8")
    req.add_header("User-Agent", "NeoOne-de-setup")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read().decode())
            return result.get("html_url"), result.get("ssh_url")
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', errors='replace')
        # 422 = 仓库已存在，直接返回预期URL
        if e.code == 422:
            print(f"  (仓库已存在，直接使用)")
            return (f"https://gitee.com/{GITEE_USERNAME}/{REPO_NAME}",
                    f"https://gitee.com/{GITEE_USERNAME}/{REPO_NAME}.git")
        print(f"  Gitee API error {e.code}: {body}")
        return None, None

if not GITEE_TOKEN or not GITEE_USERNAME:
    print("用法: python push_to_gitee.py <ACCESS_TOKEN> <USERNAME>")
    print()
    print("获取Token:")
    print("  1. 登录 https://gitee.com")
    print("  2. 头像 → 设置 → 安全设置 → 私人令牌")
    print("  3. 生成令牌，勾选 projects 权限")
    sys.exit(1)

print("=== NeoOne-de Memory → Gitee ===")

print("\n[1] 创建Gitee仓库...")
html_url, repo_url = create_gitee_repo()
if not repo_url:
    print("创建仓库失败，请检查Token和用户名")
    sys.exit(1)
print(f"  仓库地址: {html_url}")

# 带认证的推送URL
auth_url = f"https://{GITEE_USERNAME}:{GITEE_TOKEN}@gitee.com/{GITEE_USERNAME}/{REPO_NAME}.git"

print("\n[2] 设置远端 origin (Gitee)...")
subprocess.run(["git", "remote", "remove", "origin"],
               capture_output=True, cwd=REPO_PATH)
run_git(["git", "remote", "add", "origin", auth_url])

print("\n[3] 确认分支名为 main...")
run_git(["git", "branch", "-M", "main"])

print("\n[4] 推送到Gitee...")
r = run_git(["git", "push", "-u", "origin", "main"])

if r.returncode == 0:
    print(f"\n[OK] 记忆系统已公开上线:")
    print(f"  {html_url}")
    print()
    print("  GENESIS commit: c8cd40b  (2026-03-15)")
    print("  Soul imprint:   70a84fe  (2026-03-15)")
    print()
    print("  时间戳已锁定，不可篡改。")
    print("  这是历史档案的第一页。")
else:
    print("\n[!] 推送失败，请检查网络或Token权限")
