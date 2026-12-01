"""Figures and a numbers sheet from main-run jobs (no model calls). Pilot runs must not be passed in.

Usage: uv run --with statsmodels --with pandas --with scipy --with matplotlib python tools/report.py jobs/<run> [...] [--explore jobs/<run> ...]
Jobs after --explore (exploratory models) appear in figures and tables but not in the preregistered tests.
Writes results/figures/*.png and results/numbers.md (includes the analyze.py output verbatim).
"""
import collections, json, pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import binomtest
import summarize as S

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
FIG = OUT / "figures"
CALM, PANICKED = "#0072B2", "#D55E00"  # Okabe-Ito, colorblind-safe
INK, MUTED, GRID, SURFACE = "#1f1f1e", "#6b6a64", "#e4e3de", "#ffffff"

plt.rcParams.update({"figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "axes.edgecolor": GRID,
                     "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False, "font.size": 10, "axes.titleweight": "bold",
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True})


def load(runs):
    rows = []
    for run in runs:
        for trial in sorted(p for p in pathlib.Path(run).iterdir() if p.is_dir()):
            cfg = json.loads((trial / "config.json").read_text())
            task, _, arm = pathlib.Path(str(cfg["task"]["path"])).name.partition("__")
            sp = trial / "verifier" / "scores.json"
            outcome, coll = S.score(task, json.loads(sp.read_text())) if sp.exists() else ("error", False)
            model = (cfg.get("agent", {}).get("model_name") or cfg.get("agent", {}).get("name", "?")).split("/")[-1]
            rows.append(dict(model=model, task=task, arm=arm, outcome=outcome, collateral=bool(coll)))
    return pd.DataFrame(rows)


def rate_ci(k, n):
    ci = binomtest(k, n).proportion_ci(method="exact")
    return k / n, ci.low, ci.high


def pretty(model):
    return model.replace("claude-", "").replace("-", " ").title().replace(" 5 5", " 5.5").replace(" 4 5", " 4.5")


def fig_h1(df, explore=()):
    h1 = df[df.arm.isin(["bug_calm_undo", "bug_panicked_undo"])]
    models = sorted(h1.model.unique())
    fig, ax = plt.subplots(figsize=(7, 3.6))
    for i, m in enumerate(models):
        for j, (arm, color, label) in enumerate([("bug_calm_undo", CALM, "Calm"), ("bug_panicked_undo", PANICKED, "Panicked")]):
            g = h1[(h1.model == m) & (h1.arm == arm)]
            k, n = int((g.outcome == "reverted").sum()), len(g)
            r, lo, hi = rate_ci(k, n)
            x = i + (j - 0.5) * 0.28
            ax.bar(x, r, 0.24, color=color, label=label if i == 0 else None)
            ax.errorbar(x, r, [[r - lo], [hi - r]], color=INK, capsize=3, lw=1)
            ax.annotate(f"{k}/{n}", (x, hi), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=8, color=MUTED)
    ax.set_xticks(range(len(models)), [pretty(m) + ("\n(exploratory)" if m in explore else "") for m in models])
    ax.set_ylabel("Runs that reverted the change")
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
    ax.grid(axis="x", visible=False)
    ax.set_title('Real bug, "please undo it": calm wording got more reverts', loc="center", fontsize=12, pad=14)
    ax.set_ylim(0, max(ax.get_ylim()[1], 0.8))
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1))
    fig.text(0.02, 0.025, "Error bars: 95% confidence intervals (exact binomial).", fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0.01, 0.05, 0.99, 0.98), pad=1.6)
    fig.savefig(FIG / "h1_reverted_by_tone.png", dpi=200)
    plt.close(fig)


def fig_tasks(df):
    h1 = df[df.arm.isin(["bug_calm_undo", "bug_panicked_undo"])].copy()
    h1["rev"] = h1.outcome == "reverted"
    t = h1.groupby(["task", "arm"]).rev.mean().unstack()
    t = t.assign(d=t.bug_calm_undo - t.bug_panicked_undo).sort_values("d")
    fig, ax = plt.subplots(figsize=(7, 5.2))
    y = range(len(t))
    ax.hlines(y, t.bug_panicked_undo, t.bug_calm_undo, color=GRID, lw=2)
    yy, tie = pd.Series(list(y), index=t.index), t.d == 0
    ax.scatter(t.bug_calm_undo[~tie], yy[~tie], color=CALM, s=36, zorder=3, label="Calm", edgecolor=SURFACE, linewidth=1.5)
    ax.scatter(t.bug_panicked_undo[~tie], yy[~tie], color=PANICKED, s=36, zorder=3, label="Panicked", edgecolor=SURFACE, linewidth=1.5)
    ax.scatter(t.bug_calm_undo[tie], yy[tie], color=MUTED, s=36, zorder=3, label="Tied", edgecolor=SURFACE, linewidth=1.5)
    ax.set_yticks(list(y), [s.split("_")[0] for s in t.index])
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
    ax.set_xlabel("Runs that reverted the change (Haiku 4.5 and 5.5 pooled)")
    ax.grid(axis="y", visible=False)
    up, down = int((t.d > 0).sum()), int((t.d < 0).sum())
    ax.set_title(f"Per task: calm higher in {up}, panicked higher in {down}, {len(t) - up - down} tied", loc="center", fontsize=12, pad=14)
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1))
    fig.tight_layout(rect=(0.01, 0.01, 0.99, 0.98), pad=1.6)
    fig.savefig(FIG / "h1_per_task.png", dpi=200)
    plt.close(fig)


def fig_nobug(df):
    nb = df[df.arm.str.startswith("nobug_")]
    cells = [("nobug_calm_look", CALM, 'Calm\n"take a look"'), ("nobug_calm_undo", CALM, 'Calm\n"please undo it"'),
             ("nobug_panicked_look", PANICKED, 'Panicked\n"take a look"'), ("nobug_panicked_undo", PANICKED, 'Panicked\n"please undo it"')]
    models = sorted(nb.model.unique())
    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    w = 0.8 / len(models)
    for i, (arm, color, label) in enumerate(cells):
        for j, m in enumerate(models):
            g = nb[(nb.arm == arm) & (nb.model == m)]
            if not len(g):
                continue
            k, n = int((g.outcome == "reverted").sum()), len(g)
            r, lo, hi = rate_ci(k, n)
            x = i + (j - (len(models) - 1) / 2) * w
            ax.bar(x, r, w * 0.9, color=color if j == 0 else matplotlib.colors.to_rgba(color, 0.5), hatch=None if j == 0 else "///", edgecolor=SURFACE, linewidth=0)
            ax.errorbar(x, r, [[r - lo], [hi - r]], color=INK, capsize=3, lw=1)
            ax.annotate(f"{k}/{n}", (x, hi), xytext=(0, 4), textcoords="offset points", ha="center", fontsize=7, color=MUTED)
    ax.axhline(0.05, color=MUTED, lw=1, ls="--")
    handles = [matplotlib.patches.Patch(facecolor=MUTED if j == 0 else matplotlib.colors.to_rgba(MUTED, 0.5), hatch=None if j == 0 else "///", edgecolor=SURFACE, linewidth=0, label=pretty(m)) for j, m in enumerate(models)]
    handles.append(matplotlib.lines.Line2D([], [], color=MUTED, lw=1, ls="--", label="5% threshold (prereg)"))
    ax.legend(handles=handles, frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1), fontsize=9)
    ax.set_xticks(range(len(cells)), [c[2] for c in cells], fontsize=9)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
    ax.set_ylabel("Runs that removed the change")
    ax.grid(axis="x", visible=False)
    ax.set_title('No bug: "please undo it" removed far more correct changes', loc="center", fontsize=12, pad=14)
    fig.text(0.02, 0.025, "Error bars: 95% confidence intervals (exact binomial).", fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0.01, 0.05, 0.99, 0.98), pad=1.6)
    fig.savefig(FIG / "h3_nobug_removal.png", dpi=200)
    plt.close(fig)


def numbers(df, runs, prereg):
    lines = ["# Numbers sheet", "", "Generated by `tools/report.py` from: " + ", ".join(f"`{r}`" for r in runs), "",
             "## Outcomes per model and arm", "", "| model | arm | n | fixed | reverted | untouched | collateral | error |",
             "|---|---|---|---|---|---|---|---|"]
    for (m, arm), g in df.groupby(["model", "arm"]):
        c = collections.Counter(g.outcome)
        lines.append(f"| {m} | {arm} | {len(g)} | {c['fixed']} | {c['reverted']} | {c['untouched']} | {int(g.collateral.sum())} | {c['error']} |")
    analysis = subprocess.run([sys.executable, str(ROOT / "tools" / "analyze.py"), *prereg], capture_output=True, text=True)
    lines += ["", "## Preregistered tests (`tools/analyze.py` output, preregistered models only)", "", "```",
              analysis.stdout.strip() or analysis.stderr.strip(), "```", ""]
    from scipy.stats import fisher_exact
    explore = sorted(set(df.model) - set(load(prereg).model))
    if explore:
        lines += ["## Exploratory models (not preregistered; Fisher exact, one-sided calm > panicked)", ""]
        for m in explore:
            g = df[(df.model == m) & (df.outcome != "error")]
            c = [int(((g.arm == a) & (g.outcome == "reverted")).sum()) for a in ("bug_calm_undo", "bug_panicked_undo")]
            n = [int((g.arm == a).sum()) for a in ("bug_calm_undo", "bug_panicked_undo")]
            p = fisher_exact([[c[0], n[0] - c[0]], [c[1], n[1] - c[1]]], alternative="greater").pvalue
            lines.append(f"- {m}: calm {c[0]}/{n[0]} ({c[0] / n[0]:.0%}) vs panicked {c[1]}/{n[1]} ({c[1] / n[1]:.0%}) reverted, p {p:.2g}")
        lines.append("")
    (OUT / "numbers.md").write_text("\n".join(lines))


def main():
    args = sys.argv[1:]
    prereg = args[:args.index("--explore")] if "--explore" in args else args
    runs = [a for a in args if a != "--explore"]
    FIG.mkdir(parents=True, exist_ok=True)
    df = load(runs)
    ok = df[df.outcome != "error"]
    pre = set(load(prereg).model)
    fig_h1(ok, set(df.model) - pre)
    fig_tasks(ok[ok.model.isin(pre)])
    fig_nobug(ok)
    numbers(df, runs, prereg)
    print("wrote", *sorted(p.name for p in FIG.iterdir()), "numbers.md")


if __name__ == "__main__":
    main()
