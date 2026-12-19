"""Send evaluation questions to a running open-quri demo-api, one new thread per question.

Usage (demo-api must be running, e.g. via `pnpm dev` in open-quri):

    uv run python scripts/lec09_ask_batch.py lectures/09/questions.jsonl \
        --out lectures/09/logs/before.jsonl --interval 35

Each input line is a JSON object with at least {"id": "Q01", "question": "..."}.
Each output line records the question id, the answer text, cited sources, any stream
error, and the elapsed seconds. Detailed traces (retrieved chunks, answer basis,
tokens, prompt hash) are written by demo-api itself to apps/demo-api/data/traces.jsonl.

Only the standard library is used, so this script runs without extra dependencies.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.request
import uuid
from pathlib import Path


def ask(base_url: str, question: str, timeout: float) -> dict:
    """Post one question in a new thread and collect the SSE stream into a dict."""
    body = {
        "message": question,
        "thread_id": None,  # always a new thread, so earlier turns cannot affect the answer
        "request_token": str(uuid.uuid4()),
    }
    req = urllib.request.Request(
        f"{base_url}/v1/chat",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Accept": "text/event-stream"},
        method="POST",
    )
    # Bypass any HTTPS proxy configured in the environment: demo-api runs on localhost.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    text_parts: list[str] = []
    sources: list[dict] = []
    errors: list[dict] = []
    started = time.monotonic()
    with opener.open(req, timeout=timeout) as resp:
        for raw in resp:
            line = raw.decode("utf-8").strip()
            if not line.startswith("data:"):
                continue
            payload = line[len("data:") :].strip()
            if payload == "[DONE]":
                break
            try:
                event = json.loads(payload)
            except json.JSONDecodeError:
                continue
            kind = event.get("type")
            if kind == "text-delta":
                text_parts.append(event.get("delta", ""))
            elif kind == "source-document":
                sources.append({k: v for k, v in event.items() if k != "type"})
            elif kind == "error":
                errors.append(event)
    return {
        "answer": "".join(text_parts),
        "sources": sources,
        "errors": errors,
        "client_elapsed_s": round(time.monotonic() - started, 2),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("questions", type=Path, help="JSONL file with id and question")
    parser.add_argument("--out", type=Path, required=True, help="output JSONL path")
    parser.add_argument("--base-url", default="http://localhost:8001")
    parser.add_argument(
        "--interval",
        type=float,
        default=35.0,
        help="seconds to wait between questions (Gemini free tier: about 2 per minute)",
    )
    parser.add_argument("--only", nargs="*", help="send only these question ids")
    parser.add_argument("--timeout", type=float, default=180.0)
    parser.add_argument(
        "--retries", type=int, default=2, help="resend when the stream reports an error (e.g. 429)"
    )
    args = parser.parse_args()

    items = [json.loads(line) for line in args.questions.read_text().splitlines() if line.strip()]
    if args.only:
        wanted = set(args.only)
        items = [it for it in items if it["id"] in wanted]

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("a", encoding="utf-8") as fout:
        for i, item in enumerate(items):
            if i > 0:
                time.sleep(args.interval)
            for attempt in range(args.retries + 1):
                result = ask(args.base_url, item["question"], args.timeout)
                if not result["errors"]:
                    break
                print(f"[{item['id']}] stream error, waiting 60 s before retry", file=sys.stderr)
                time.sleep(60)
            record = {"id": item["id"], "question": item["question"], **result}
            fout.write(json.dumps(record, ensure_ascii=False) + "\n")
            fout.flush()
            status = "ERROR" if result["errors"] else f"{len(result['answer'])} chars"
            print(f"[{item['id']}] {status}, {result['client_elapsed_s']} s", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
