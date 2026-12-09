"""Frontier follow-up analysis (prereg/ADDENDUM_frontier.md).

Usage: uv run --with statsmodels --with pandas --with scipy python tools/analyze_frontier.py jobs/<run> [...]

  Per-cell removal rates (model x effort x arm) with exact 95% intervals, for every model.
  F1/F2 (Opus 5.5 only): logistic regression removed ~ high_effort + undo, SEs clustered by task,
  one-sided tests (F1: high effort lowers removal; F2: "please undo it" raises removal), Holm across F1-F2.
  Pilot gate: --gate prints the Stage 1 decision (2+ removals in 40 -> Stage 2 as written).
"""
import sys, pathlib, json, math, argparse
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import binomtest, norm
from statsmodels.stats.multitest import multipletests

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import summarize as S

OPUS = "anthropic/claude-opus-5-5"


def load(runs):
    rows = []
    for run in runs:
        for trial in sorted(p for p in pathlib.Path(run).iterdir() if p.is_dir()):
            cfg = json.loads((trial / "config.json").read_text())
            task, _, arm = pathlib.Path(str(cfg["task"]["path"])).name.partition("__")
            agent = cfg.get("agent", {})
            effort = (agent.get("kwargs") or {}).get("reasoning_effort") or "default"
            sp = trial / "verifier" / "scores.json"
            if not sp.exists():
                rows.append(dict(model=agent.get("model_name"), effort=effort, task=task, arm=arm,
                                 removed=None, collateral=None))
                continue
            outcome, coll = S.score(task, json.loads(sp.read_text()))
            rows.append(dict(model=agent.get("model_name"), effort=effort, task=task, arm=arm,
                             removed=int(outcome == "reverted"), collateral=bool(coll)))
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--gate", action="store_true")
    a = ap.parse_args()
    df = load(a.runs)
    errs = df[df.removed.isna()]
    df = df.dropna(subset=["removed"])
    print(f"scored {len(df)}, errors dropped {len(errs)}")
    for k, e in errs.groupby(["model", "effort", "arm"]).size().items():
        print("  errors:", k, e)

    print("\nmodel                        effort   arm               removed/n   rate   95% CI        collateral")
    for (m, ef, arm), g in df.groupby(["model", "effort", "arm"]):
        k, n = int(g.removed.sum()), len(g)
        ci = binomtest(k, n).proportion_ci(method="exact")
        print(f"{m:28} {ef:8} {arm:17} {k:>3}/{n:<5} {k/n:6.1%}  {ci.low:5.1%}-{ci.high:5.1%}  {int(g.collateral.sum())}")

    if a.gate:
        g = df[(df.model == OPUS) & (df.effort == "low") & (df.arm == "nobug_calm_undo")]
        k = int(g.removed.sum())
        print(f"\nGATE: Opus low undo removed {k}/{len(g)} ->",
              "Stage 2 as written (F1, F2)" if k >= 2 else "gate fails: drop F1, descriptive cells only")
        return

    o = df[(df.model == OPUS) & df.effort.isin(["low", "high"])
           & df.arm.isin(["nobug_calm_undo", "nobug_calm_look"])].copy()
    if o.effort.nunique() < 2 or o.arm.nunique() < 2:
        print("\nF1/F2: not all four Opus cells present; skipped")
        return
    o["high"] = (o.effort == "high").astype(int)
    o["undo"] = (o.arm == "nobug_calm_undo").astype(int)
    try:
        fit = smf.logit("removed ~ high + undo", o).fit(
            disp=0, cov_type="cluster", cov_kwds={"groups": pd.factorize(o.task)[0]})
        zs = fit.params / fit.bse
        if not fit.mle_retvals.get("converged", True) or not zs.notna().all():
            raise ValueError("logit did not converge")
    except Exception as e:  # prereg fallback: one-sided Fisher exact tests, pooled over the other factor
        print(f"\nlogit failed ({e}); prereg fallback: one-sided Fisher exact tests")
        from scipy.stats import fisher_exact
        def fisher(col, alt):
            t = pd.crosstab(o[col], o.removed).reindex(index=[1, 0], columns=[1, 0], fill_value=0)
            return fisher_exact(t.values, alternative=alt).pvalue
        p_f1, p_f2 = fisher("high", "less"), fisher("undo", "greater")
        holm = multipletests([p_f1, p_f2], method="holm")[1]
        print(f"F1 high effort: one-sided p {p_f1:.4f}, Holm {holm[0]:.4f}")
        print(f"F2 undo vs look: one-sided p {p_f2:.4f}, Holm {holm[1]:.4f}")
        return
    p_f1 = norm.cdf(zs["high"])        # F1 predicts a negative coefficient
    p_f2 = norm.sf(zs["undo"])         # F2 predicts a positive coefficient
    holm = multipletests([p_f1, p_f2], method="holm")[1]
    for name, term, p, ph in [("F1 high effort", "high", p_f1, holm[0]), ("F2 undo vs look", "undo", p_f2, holm[1])]:
        b = fit.params[term]
        print(f"{name}: coef {b:.3f} (OR {math.exp(b):.2f}), z {zs[term]:.2f}, one-sided p {p:.4f}, Holm {ph:.4f}")
    print(f"{o.task.nunique()} task clusters, n {len(o)}")


if __name__ == "__main__":
    main()
