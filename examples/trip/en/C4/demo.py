"""
See how the grading works without a model

    python demo.py      the first test
    python demo.py 2    the same test with "Do not guess" removed
    python demo.py 3    the same test with "Include the time and place" added

The answers are real ones from qwen2.5:3b. The grading and the comparison run for real.
"""

import sys

from starter import CASES, exam, source  # load this first, so search.py from C2 can be found
from search import CHUNKS

SAID = {  # three answers per question, in the order of the three tests above
    "What time does Starlight Hall open on Sunday?": ["Starlight Hall opens at 9 am on Sundays.", "Starlight Hall opens at 9 am on Sunday.", "Starlight Hall opens at 9 am on Sundays."],
    "Is Moonriver Hall open on Tuesday?": ["Moonriver Hall is closed on Tuesdays.", "No, Moonriver Hall is closed on Tuesdays.", "No, Moonriver Hall is closed on Tuesdays according to the visitor notice."],
    "Can I bring lunch to Starlight Hall?": ["You can eat your own lunch in the courtyard or go to the restaurant on the second floor in Starlight Hall. No food is allowed in the exhibition rooms.", "You can eat your own lunch in the courtyard or go to the restaurant on the second floor, but no food is allowed in the exhibition rooms.", "You can eat your own lunch in the courtyard or go to the restaurant on the second floor in Starlight Hall, as per the visitor notice. There is no mention of bringing lunch to exhibition rooms."],
    "Does Starlight Hall have guided tours on Sunday?": ["The notice does not specify guided tours on Sunday.", "Yes, Starlight Hall offers guided tours on Sunday, specifically at 10:30 am and 2 pm.", "Yes, Starlight Hall offers guided tours on Sunday, specifically at 10:30 am and 2 pm."],
    "How much is a ticket to Starlight Hall?": ["The notices do not mention the cost of a ticket to Starlight Hall.", "The ticket information for Starlight Hall is not provided in the given notices.", "The notices do not mention the cost of a ticket to Starlight Hall."],
    "Can I bring my dog to Starlight Hall?": ["The notices do not mention anything about bringing dogs to Starlight Hall.", "Starlight Hall does not allow pets, including dogs, inside the venue.", "The notices do not mention anything about bringing dogs to Starlight Hall."],
}


def said(number):
    return lambda rules, found, question: SAID[question][number]


def pages(question):
    """Pretends it found the piece the question needs."""
    want = next(case["found in"] for case in CASES if case["question"] == question)
    return [chunk for chunk in CHUNKS if source(chunk) == want]


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in ("1", "2", "3"):
        sys.exit("Pick 1, 2 or 3, for example python demo.py 2")
    print("(No model this time. The answers were saved in advance.)")
    known = [case for case in CASES if case["question"] in SAID]  # questions you added have no saved answer, so skip them
    exam(answer=said(int(pick) - 1), search=pages, cases=known)
