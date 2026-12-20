"""Evaluate deterministic rules. An optional local snapshot preserves the original answers."""
import hashlib
import json
import sys

from quote_rules import HERE, VERSION, last_week, read_batch, review

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


BEFORE = HERE / ".cache" / "dev-before.json"


def saved_answers(suite, digest):
    if not BEFORE.is_file():
        raise ValueError("Run score --save before editing the rules.")
    prior = json.loads(BEFORE.read_bytes())
    if (not isinstance(prior, dict) or prior.get("suite") != suite["version"]
            or prior.get("data_sha256") != digest or prior.get("trials") != 1
            or not isinstance(prior.get("candidate"), str)):
        raise ValueError("Use a saved score from the same dev cases and inputs.")
    answers = {}
    rows = prior.get("results")
    if not isinstance(rows, list) or len(rows) != len(suite["cases"]):
        raise ValueError("Incomplete saved score.")
    for row, case in zip(rows, suite["cases"], strict=True):
        if (not isinstance(row, dict) or row.get("id") != case["id"] or row.get("trial") != 1
                or not isinstance(row.get("candidate"), dict)
                or row["candidate"].keys() != case["check"].keys()):
            raise ValueError("Saved cases do not match the dev exercise.")
        answers[case["id"]] = row["candidate"]
    return prior["candidate"], answers


def score(split="dev", trials=1, *, save=False, compare=False):
    if save or compare:
        if split != "dev" or (save and (compare or trials != 1)):
            raise ValueError("Save one dev run, then compare dev trials separately.")
        if BEFORE.resolve() != BEFORE or BEFORE.is_symlink():
            raise ValueError("Use the local score file without links.")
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
    baseline, answers = saved_answers(suite, digest.hexdigest()) if compare else ("last-week", {})
    results = []
    for trial in range(1, trials + 1):
        for case, mail in zip(suite["cases"], inputs, strict=True):
            expected = case["check"]
            item = {"id": case["id"], "trial": trial, "expected": expected}
            page_ok = case.get("page_ok", True)
            prior = answers[case["id"]] if compare else last_week(mail.copy(), page_ok)
            current = review(mail.copy(), page_ok)
            for name, actual in (("baseline", prior), ("candidate", current)):
                observed = {key: actual[key] for key in expected}
                item[name] = observed
                item[name + "_pass"] = observed == expected
            item["regression"] = item["baseline_pass"] and not item["candidate_pass"]
            if not item["candidate_pass"]:
                item["inspect"] = case["inspect"]
            results.append(item)
    report = {
        "suite": suite["version"], "data_sha256": digest.hexdigest(),
        "baseline": baseline, "candidate": VERSION, "trials": trials,
        "baseline_pass": sum(r["baseline_pass"] for r in results),
        "candidate_pass": sum(r["candidate_pass"] for r in results),
        "total": len(results), "regressions": sum(r["regression"] for r in results),
        "results": results,
    }
    if save:
        BEFORE.parent.mkdir(exist_ok=True)
        try:
            with BEFORE.open("x", encoding="utf-8") as stream:
                json.dump(report, stream, indent=2)
        except FileExistsError:
            raise ValueError("Saved score already exists. Use score --compare.") from None
    return report
