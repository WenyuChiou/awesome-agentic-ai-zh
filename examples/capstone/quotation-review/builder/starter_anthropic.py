"""Optional, billed comparison. Sends one fixed synthetic excerpt only."""
import os
import sys

from starter import PROMPT, show_suggestion, suggestion

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = "claude-haiku-5-5"


def anthropic_suggestion(client=None):
    if client is None:
        import anthropic
        client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"],
                                     base_url="https://api.anthropic.com",
                                     max_retries=0, timeout=60)
    response = client.messages.create(
        model=MODEL, messages=[{"role": "user", "content": PROMPT}], max_tokens=512,
    )
    return suggestion("".join(b.text for b in response.content if b.type == "text"))


# === 自我驗證 ===
assert MODEL.strip()
assert "E10" in PROMPT


if __name__ == "__main__":
    if len(sys.argv) != 1 or not os.getenv("ANTHROPIC_API_KEY"):
        raise SystemExit("Set ANTHROPIC_API_KEY in the environment. No arguments accepted.")
    show_suggestion(anthropic_suggestion)
