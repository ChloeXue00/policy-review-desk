import json
from app import ROOT, review

checks = []
for case in json.loads((ROOT / "acceptance.json").read_text()):
    result = review(case)
    clause = result["evidence"][0]["id"] if result["evidence"] else None
    checks.append({
        "id": case["id"], "title": case["title"], "expected": case["status"],
        "actual": result["status"], "intent": result["intent"], "clause": clause,
        "reason": result["reason"],
        "pass": (result["status"], result["intent"], clause) ==
                (case["status"], case["intent"], case["clause"])
                and (result["status"] != "handoff" or result["draft"] is None)
                and (case["id"] != "A06" or len(result["evidence"]) == 2),
    })
print(json.dumps(checks, ensure_ascii=False, indent=2))
raise SystemExit(0 if all(check["pass"] for check in checks) else 1)
