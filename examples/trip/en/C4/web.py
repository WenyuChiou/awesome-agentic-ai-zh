"""
Optional: put the notice assistant on a chat page (the local version uses Ollama and is free)

Run it:
    python -m pip install "gradio>=6,<7"
    python web.py
    python web.py share    also prints a link friends can open on a phone, with a password
    python web.py cloud    uses Anthropic instead: set aside $0.002 per question, on your own computer only

Your finished my_web.py looks like this. Compare when you are stuck. It uses the original rules.
"""

import secrets
import sys

from starter import RULES, answer, search, source

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def chat(question, history, answer=answer, search=search):
    """Runs once per question: search the notices, ask the model, add the source."""
    print("Someone asked:", question)
    found = search(question)
    reply = answer(RULES, found, question)
    return reply + "\n\nFound in: " + ", ".join(source(chunk) for chunk in found)


def pick_answer(words):
    """Uses the local model. Add cloud to use Anthropic instead."""
    if "cloud" not in words:
        return answer
    if "share" in words:
        sys.exit("You pay for every question in the cloud version, so it can't open a public link.")
    import anthropic
    from starter_anthropic import make_answer

    return make_answer(anthropic.Anthropic())


def main():
    model = pick_answer(sys.argv)
    import gradio

    page = gradio.ChatInterface(
        lambda question, history: chat(question, history, model),
        title="Trip assistant",
        examples=["What time does Starlight Hall open on Sunday?", "Can I bring lunch to Starlight Hall?", "How much is a ticket to Starlight Hall?"],
        analytics_enabled=False,  # sends no usage statistics back
    )
    if "share" not in sys.argv:
        page.launch(share=False)  # on this computer only
        return
    password = secrets.token_hex(4)  # a new one every time
    print("Username friend, password", password)
    page.launch(share=True, auth=("friend", password))


if __name__ == "__main__":
    main()
