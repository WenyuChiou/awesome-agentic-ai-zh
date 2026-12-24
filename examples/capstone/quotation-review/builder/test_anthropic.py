"""The optional cloud version also runs offline with a fake client."""
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from starter_anthropic import MODEL, PROMPT, anthropic_suggestion

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


class CloudSuggestion(unittest.TestCase):
    def test_ignore_non_text(self):
        client = Mock()
        create = client.messages.create
        valid = '{"units_per_box":10,"box_twd":800,"arrival_promised":false}'
        create.return_value.content = [
            SimpleNamespace(type="thinking"),
            SimpleNamespace(type="text", text=valid),
        ]
        result = anthropic_suggestion(client)
        self.assertFalse(result["unverified_suggestion"]["arrival_promised"])
        create.assert_called_once_with(model=MODEL, max_tokens=512,
                                       messages=[{"role": "user", "content": PROMPT}])

    def test_empty_response_is_not_an_answer(self):
        client = Mock()
        client.messages.create.return_value.content = []
        with self.assertRaises(ValueError):
            anthropic_suggestion(client)


if __name__ == "__main__":
    unittest.main()
