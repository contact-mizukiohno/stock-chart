"""GitHub に「株価を更新」の合図を送る。Windows のタスク「株チャート帳の更新」から呼ばれる。

20 分以内に更新が始まっていれば何もしない（GitHub の定時実行が戻ったときに二重にしないため）。
結果は trigger_update.log に残す（直近 300 行）。
"""
import json, os, subprocess, time
from datetime import datetime, timezone

GH = r"C:\Program Files\GitHub CLI\gh.exe"
REPO = "contact-mizukiohno/stock-chart"
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trigger_update.log")


def gh(*args):
    r = subprocess.run([GH, *args, "-R", REPO], capture_output=True, text=True, encoding="utf-8",
                       stdin=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW)
    if r.returncode:
        raise RuntimeError((r.stderr or r.stdout).strip().replace("\n", " ")[:300])
    return r.stdout


def log(msg):
    old = open(LOG, encoding="utf-8").read().splitlines() if os.path.exists(LOG) else []
    old.append(f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}")
    with open(LOG, "w", encoding="utf-8") as f:
        f.write("\n".join(old[-300:]) + "\n")


def main():
    runs = json.loads(gh("run", "list", "-L", "1", "--json", "createdAt,event"))
    if runs:
        t = datetime.fromisoformat(runs[0]["createdAt"].replace("Z", "+00:00"))
        if (datetime.now(timezone.utc) - t).total_seconds() < 20 * 60:
            return f"見送り（{runs[0]['event']} の更新が 20 分以内にある）"
    gh("workflow", "run", "update.yml")
    return "合図を送った"


for i in range(3):  # 起動直後で通信がまだのときのため
    try:
        log(main())
        break
    except Exception as e:
        log(f"失敗 {i + 1} 回目: {e}")
        if i == 2:
            raise SystemExit(1)
        time.sleep(60)
