"""Evaluate deterministic rules. No provider, no mutable grading state."""
import hashlib
import json
import sys

from quote_rules import HERE, VERSION, last_week, read_batch, review

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def score(split="dev", trials=1):
    files = {"dev": HERE / "dev.json", "final": HERE / "final.json"}
    raw = files[split].read_bytes()
    suite = json.loads(raw)
    digest = hashlib.sha256(raw)
    if split == "final":
        # Each case contains its own synthetic mail. No preview inputs or answer
        # keys are passed to the learner's rule.
        inputs = [case["mail"] for case in suite["cases"]]
    else:
        mail = {}
        for batch in sorted({case["batch"] for case in suite["cases"]}):
            mail[batch] = read_batch(batch)
            digest.update(json.dumps(mail[batch], sort_keys=True).encode())
        inputs = [mail[case["batch"]] for case in suite["cases"]]
    results = []
    for trial in range(1, trials + 1):
        for case, mail in zip(suite["cases"], inputs, strict=True):
            expected = case["check"]
            item = {"id": case["id"], "trial": trial, "expected": expected}
            for name, policy in (("baseline", last_week), ("candidate", review)):
                actual = policy(mail.copy(), case.get("page_ok", True))
                observed = {key: actual[key] for key in expected}
                item[name] = observed
                item[name + "_pass"] = observed == expected
            item["regression"] = item["baseline_pass"] and not item["candidate_pass"]
            if not item["candidate_pass"]:
                item["inspect"] = case["inspect"]
            results.append(item)
    return {
        "suite": suite["version"], "data_sha256": digest.hexdigest(),
        "baseline": "last-week", "candidate": VERSION, "trials": trials,
        "baseline_pass": sum(r["baseline_pass"] for r in results),
        "candidate_pass": sum(r["candidate_pass"] for r in results),
        "total": len(results), "regressions": sum(r["regression"] for r in results),
        "results": results,
    }
