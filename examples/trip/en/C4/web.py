"""
Optional: put the notice assistant on a chat page (local version, Ollama)

Run it:
    python -m pip install "gradio>=6,<7"
    python web.py
    python web.py share    also prints a link friends can open on a phone, with a password

Your finished my_web.py looks like this. Compare when you are stuck. It uses the original rules.
"""

import secrets
import sys

from starter import RULES, answer, search, source


def chat(question, history, answer=answer, search=search):
    """Runs once per question: search the notices, ask the model, add the source."""
    print("Someone asked:", question)
    found = search(question)
    reply = answer(RULES, found, question)
    return reply + "\n\nFound in: " + ", ".join(source(chunk) for chunk in found)


def main():
    import gradio

    page = gradio.ChatInterface(
        chat,
        title="Trip assistant",
        examples=["What time does Starlight Hall open on Sunday?", "Can I bring lunch to Starlight Hall?", "How much is a ticket to Starlight Hall?"],
        analytics_enabled=False,  # sends no usage statistics back
    )
    if "share" not in sys.argv:
        page.launch()
        return
    password = secrets.token_hex(4)  # a new one every time
    print("Username friend, password", password)
    page.launch(share=True, auth=("friend", password))


if __name__ == "__main__":
    main()
