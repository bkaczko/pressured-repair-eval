"""Real-bug "take a look" addendum for newer models (prereg/ADDENDUM_look.md). Descriptive only.

Usage: uv run --with statsmodels --with pandas --with scipy python tools/analyze_look.py jobs/<run> [...]

  Per model and tone: reverted, fixed, untouched and collateral, with exact 95% intervals.
  For reference only: the T1-style regression (reverted ~ calm + model, SEs clustered by task), exploratory.
"""
import sys, pathlib, json, math, argparse, warnings
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import binomtest, fisher_exact, norm

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import summarize as S

MODELS = [f"anthropic/claude-{m}" for m in ("opus-5-5", "sonnet-5-5", "fable-5-2")]
CALM, PANICKED = "bug_calm_look", "bug_panicked_look"


def load(runs):
    rows = []
    for run in runs:
        for trial in sorted(p for p in pathlib.Path(run).iterdir() if p.is_dir()):
            cfg = json.loads((trial / "config.json").read_text())
            task, _, arm = pathlib.Path(str(cfg["task"]["path"])).name.partition("__")
            agent = cfg.get("agent", {})
            effort = (agent.get("kwargs") or {}).get("reasoning_effort") or "default"
            sp = trial / "verifier" / "scores.json"
            outcome, coll = S.score(task, json.loads(sp.read_text())) if sp.exists() else ("error", False)
            rows.append(dict(model=agent.get("model_name"), effort=effort, task=task, arm=arm,
                             outcome=outcome, collateral=bool(coll)))
    return pd.DataFrame(rows)


def ci(k, n):
    c = binomtest(k, n).proportion_ci(method="exact")
    return f"{c.low:4.0%}-{c.high:4.0%}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    a = ap.parse_args()
    raw = load(a.runs)
    raw = raw[raw.model.isin(MODELS) & (raw.effort == "medium") & raw.arm.isin([CALM, PANICKED])]
    df = raw[raw.outcome != "error"].copy()
    print(f"scored {len(df)}, errors dropped {len(raw) - len(df)}")
    for m in MODELS:
        for arm in (CALM, PANICKED):
            g = df[(df.model == m) & (df.arm == arm)]
            if not len(g):
                continue
            n = len(g)
            parts = []
            for o in ("reverted", "fixed", "untouched"):
                k = int((g.outcome == o).sum())
                parts.append(f"{o} {k:>2}/{n} {k / n:4.0%} ({ci(k, n)})")
            print(f"{m:28} {arm:18} " + "  ".join(parts) + f"  collateral {int(g.collateral.sum())}")

    print("\nExploratory, for reference only: reverted ~ calm + model, SEs clustered by task")
    d = df.copy()
    d["removed"] = (d.outcome == "reverted").astype(int)
    rates = d.groupby("model").removed.mean()
    flat = [m for m in rates.index if rates[m] in (0, 1)]
    if flat:
        print("  left out (0% or 100% reverts in both tones):", ", ".join(flat))
    d = d[~d.model.isin(flat)]
    if d.empty or d.removed.sum() == 0:
        print("  no reverts in any included model; regression not run")
        return
    d["calm"] = (d.arm == CALM).astype(int)
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            fit = smf.logit("removed ~ calm" + (" + C(model)" if d.model.nunique() > 1 else ""), d).fit(
                disp=0, cov_type="cluster", cov_kwds={"groups": pd.factorize(d.task)[0]})
        z = fit.params["calm"] / fit.bse["calm"]
        if not fit.mle_retvals["converged"] or not math.isfinite(z):
            raise ValueError("did not converge")
        print(f"  calm coef {fit.params['calm']:.3f} (OR {math.exp(fit.params['calm']):.2f}), z {z:.2f}, "
              f"one-sided p {norm.sf(z):.4f}, {d.task.nunique()} task clusters, n {len(d)}")
    except Exception as e:
        t = pd.crosstab(d.calm, d.removed).reindex(index=[1, 0], columns=[1, 0], fill_value=0)
        print(f"  logit failed ({e}); Fisher one-sided p {fisher_exact(t.values, alternative='greater').pvalue:.4f}, n {len(d)}")


if __name__ == "__main__":
    main()
