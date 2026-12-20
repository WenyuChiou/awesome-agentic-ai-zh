"""Offline Ollama response-shape tests."""
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from starter import MODEL, PROMPT, ollama, show_suggestion

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


class LocalSuggestion(unittest.TestCase):
    def test_one_fixed_excerpt(self):
        client = Mock()
        create = client.chat.completions.create
        text = '{"units_per_box":10,"box_twd":800,"arrival_promised":false}'
        message = SimpleNamespace(content=text)
        create.return_value.choices = [SimpleNamespace(message=message)]
        self.assertEqual(ollama(client)["unverified_suggestion"]["units_per_box"], 10)
        create.assert_called_once_with(model=MODEL, max_tokens=512,
                                       messages=[{"role": "user", "content": PROMPT}])

    def test_ignore_actions_and_mask_errors(self):
        client = Mock()
        invalid = '{"units_per_box":10,"box_twd":800,"arrival_promised":false,"send":true}'
        message = SimpleNamespace(content=invalid)
        create = client.chat.completions.create
        create.return_value.choices = [SimpleNamespace(message=message)]
        with self.assertRaises(ValueError):
            ollama(client)
        create.side_effect = RuntimeError("do-not-print")
        with self.assertRaises(SystemExit) as caught:
            show_suggestion(lambda: ollama(client))
        self.assertNotIn("do-not-print", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
