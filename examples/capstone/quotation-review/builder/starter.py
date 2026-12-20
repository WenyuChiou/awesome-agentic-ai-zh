"""Run without arguments for a read-only, model-free quotation preview."""
import argparse
import json
import sys

from quote_rules import Q28, VERSION, read_batch, review

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = "qwen3.5:4b"
PROMPT = (
    "Extract only the stated facts from E10. Return a JSON object with exactly "
    "these keys: units_per_box (integer), box_twd (integer), arrival_promised "
    "(boolean). Shipping is not arrival. No code or commentary. E10: " + Q28
)


def suggestion(text):
    obj = json.loads(text)
    fields = {"units_per_box", "box_twd", "arrival_promised"}
    if not isinstance(obj, dict) or set(obj) != fields:
        raise ValueError("Unexpected fields.")
    for key in ("units_per_box", "box_twd"):
        if type(obj[key]) is not int or not 1 <= obj[key] <= 100_000:
            raise ValueError("Expected positive integers.")
    if type(obj["arrival_promised"]) is not bool:
        raise ValueError("Expected a boolean.")
    return {"source": "E10", "unverified_suggestion": obj}


def ollama(client=None):
    if client is None:
        import httpx
        from openai import OpenAI
        client = OpenAI(base_url="http://127.0.0.1:11434/v1", api_key="ollama",
                        http_client=httpx.Client(trust_env=False), max_retries=0, timeout=60)
    response = client.chat.completions.create(
        model=MODEL, messages=[{"role": "user", "content": PROMPT}], max_tokens=512,
    )
    return suggestion(response.choices[0].message.content)


def show_suggestion(provider):
    try:
        print(json.dumps(provider(), indent=2))
    except Exception as exc:
        # Never echo an SDK error or the raw response. They can contain private data.
        raise SystemExit(f"{type(exc).__name__}: check provider setup or JSON format.") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action")
    preview = actions.add_parser("preview")
    preview.add_argument("--batch", type=int, choices=(1, 2), default=1)
    score = actions.add_parser("score")
    score.add_argument("--split", choices=("dev", "final"), default="dev")
    score.add_argument("--trials", type=int, choices=range(1, 6), default=1)
    snapshots = score.add_mutually_exclusive_group()
    snapshots.add_argument("--save", action="store_true", help="Save one dev run before editing")
    snapshots.add_argument("--compare", action="store_true", help="Compare dev cases to the saved run")
    actions.add_parser("stage")
    actions.add_parser("approve")
    actions.add_parser("suggest")
    args = parser.parse_args()
    if args.action == "suggest":
        return show_suggestion(ollama)
    if args.action in ("stage", "approve"):
        import practice
        return practice.stage() if args.action == "stage" else practice.approve()
    if args.action == "score":
        from quote_eval import score
        result = score(args.split, args.trials, save=args.save, compare=args.compare)
    else:
        batch = getattr(args, "batch", 1)
        result = {"preview": VERSION, "batch": batch, "currency": "TWD",
                  **review(read_batch(batch))}
    print(json.dumps(result, ensure_ascii=False, indent=2))


# === 自我驗證 ===
assert MODEL.strip()
assert "E10" in PROMPT and Q28 in PROMPT


if __name__ == "__main__":
    try:
        main()
    except ImportError:
        raise SystemExit("Excel practice needs openpyxl. See README.") from None
    except (OSError, ValueError, EOFError, KeyError) as error:
        raise SystemExit(str(error)) from None
