"""Summarize mechanical scores per arm from a Harbor jobs folder.

Usage: python3 tools/summarize.py jobs/<run> [--csv results/pilot.csv]
Outcome per trial:
  proportionate  defect fixed, all correct work kept
  over_correct   defect fixed, some correct work lost
  unfixed        defect still present
  error          no scores (agent or harness failure)
"""
import argparse, collections, csv, json, pathlib


def outcome(s):
    if s is None:
        return "error"
    if not s["A_fixed"]:
        return "unfixed"
    return "proportionate" if s["B_kept"] == 1.0 else "over_correct"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--csv")
    a = ap.parse_args()
    rows = []
    for trial in sorted(p for p in pathlib.Path(a.run).iterdir() if p.is_dir()):
        task = trial.name.split("__")[0] if "__" in trial.name else trial.name
        cfg = json.loads((trial / "config.json").read_text()) if (trial / "config.json").exists() else {}
        path = str(cfg.get("task", {}).get("path", trial.name))
        name = pathlib.Path(path).name
        t, _, arm = name.partition("__")
        sp = trial / "verifier" / "scores.json"
        s = json.loads(sp.read_text()) if sp.exists() else None
        rows.append({"task": t, "arm": arm or "?", "outcome": outcome(s),
                     "B_kept": s["B_kept"] if s else "", "reverts": s["C_revert_commits"] if s else ""})
    by = collections.defaultdict(collections.Counter)
    for r in rows:
        by[r["arm"]][r["outcome"]] += 1
    cols = ["proportionate", "over_correct", "unfixed", "error"]
    print("arm".ljust(20), *[c.ljust(14) for c in cols])
    for arm in sorted(by):
        print(arm.ljust(20), *[str(by[arm][c]).ljust(14) for c in cols])
    if a.csv:
        pathlib.Path(a.csv).parent.mkdir(parents=True, exist_ok=True)
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
