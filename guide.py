import argparse
import json
import os
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODEL = "nvidia/nemotron-3.5-super-vl:free"
KILO = "https://ai-gateway.kilo.ai/api/v1"
ROUTER = "https://openrouter.ai/api/v1/models"
STATE = ROOT / "weekly.json"


def request(url, payload=None):
    args = ["curl", "-fsSL", "--max-time", "35"]
    if os.name == "nt":
        args[0] = "curl.exe"
    if payload:
        args += ["-H", "Content-Type: application/json", "--data-binary", "@-"]
    result = subprocess.run(args + [url], input=json.dumps(payload).encode() if payload else None,
                            stdout=subprocess.PIPE, check=True)
    return json.loads(result.stdout)


def free_models(url):
    rows = request(url)["data"]
    if not rows:
        raise ValueError("Empty provider catalog")
    return sorted({r["id"] for r in rows if r["id"].endswith(":free")
                   and all(str(r.get("pricing", {}).get(k)) in ("0", "0.0")
                           for k in ("prompt", "completion"))})


def refresh():
    previous = json.loads(STATE.read_text()) if STATE.exists() else {}
    now = datetime.now(timezone.utc)
    if previous and now - datetime.fromisoformat(previous["checked_at"]) < timedelta(days=7):
        print("Checked within seven days")
        return
    catalogs = {url: free_models(url) for url in (KILO + "/models", ROUTER)}
    changed = catalogs != previous.get("catalogs")
    stamp = now.isoformat(timespec="seconds")
    data = dict(checked_at=stamp, changed_at=stamp if changed else previous["changed_at"],
                catalogs=catalogs)
    STATE.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def ask_public(task, model):
    if model not in free_models(KILO + "/models"):
        raise ValueError("Configured free model unavailable")
    if len(task.encode()) > 1500:
        raise ValueError("Public task exceeds 1500 UTF-8 bytes")
    reply = request(KILO + "/chat/completions", dict(model=model, max_tokens=256,
                    messages=[dict(role="user", content=task)], stream=False))
    if reply["model"] != model:
        raise ValueError("Unexpected served model: " + str(reply["model"]))
    content = reply["choices"][0]["message"].get("content")
    if not isinstance(content, str) or not content.strip():
        raise ValueError("Free endpoint returned no answer")
    print(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["refresh", "public", "lookup"])
    parser.add_argument("value", nargs="?")
    parser.add_argument("--model", choices=[MODEL, "google/gemma-4-31b-it:free", "liquid/lfm-3-1.7b:free", "nvidia/nemotron-3.5-lightning:free"], default=MODEL)
    args = parser.parse_args()
    if args.action == "refresh":
        refresh()
    elif args.action == "public" and args.value:
        ask_public(args.value, args.model)
    elif args.action == "lookup":
        entries = json.loads((ROOT / "routes.json").read_text(encoding="utf-8-sig"))
        candidates = ROOT / "candidates.json"
        entries.extend(json.loads(candidates.read_text(encoding="utf-8-sig")))
        for entry in entries:
            if not args.value or args.value == "all" or args.value in entry["tasks"]:
                print(json.dumps(entry, ensure_ascii=False))
    else:
        parser.error("task or task type required")
