"""Shared functions for the EFInA A2F 2023 notebooks: loading, labels, weighted rates and the model."""
import json
import os

import numpy as np
import pandas as pd
import pyreadstat
from scipy import stats

SAV = os.environ.get("EFINA_SAV", "A2F 2023 Revised dataset with Revised weights.sav")
RESULTS = "results"

EDUCATION = {
    11: "No education", 1: "No education",          # code 1 is pre-school only
    10: "Non-formal/Quranic", 2: "Primary incomplete", 3: "Primary complete",
    4: "Secondary incomplete", 5: "Secondary complete",
    6: "University level", 7: "University level",    # university or polytechnic, OND and HND
    8: "Post-university", 9: "Post-university",
}
EDU_ORDER = ["No education", "Non-formal/Quranic", "Primary incomplete", "Primary complete",
             "Secondary incomplete", "Secondary complete", "University level", "Post-university"]
INCOME = {
    20: "No income", 1: "Below N15,000", 2: "N15,001-35,000", 3: "N35,001-55,000", 4: "N55,001-75,000",
    5: "N75,001-95,000", 6: "N95,001-115,000", 7: "N115,001-135,000", 8: "N135,001-155,000",
    **{k: "Above N155,000" for k in range(9, 18)}, 18: "Refused or don't know", 19: "Refused or don't know",
}
INC_ORDER = list(dict.fromkeys(INCOME.values()))
BARRIERS = {
    "ba4_22": "Not enough money", "ba4_12": "Income not regular", "ba4_11": "No job",
    "ba4_8": "Banks too far away", "ba4_17": "No reason", "ba4_14": "Prefer cash",
    "ba4_15": "Cannot read or write", "ba4_7": "Costs too much to reach a bank",
    "ba4_23": "Do not understand banks", "ba4_9": "Lack of trust", "ba4_13": "No identity document",
    "ba4_3": "Expensive to have an account", "ba4_5": "Too much documentation",
    "ba4_4": "Must keep a minimum balance", "ba4_6": "Charges and fees too high",
    "ba4_24": "Not aware of banks", "ba4_21": "Services not available here",
}


def load():
    """Read the columns used, keep adults, and take every label from the survey file itself."""
    cols = ["banked", "other_f", "informal", "mobile_money", "e6", "agegroup", "e8", "sector", "region", "ie1b",
            "Weightingvariable", "final_hh_wgt", "statecode", "state_name", "lga_name", "ea_code",
            "mm6", "pol2a_6", "pol2b_6"] + list(BARRIERS)
    raw, meta = pyreadstat.read_sav(SAV, usecols=cols)
    d = raw[raw["agegroup"] == 2].copy()
    label = lambda c: d[c].map(meta.variable_value_labels[c]).str.strip().str.title()
    d["zone"], d["area"], d["gender"] = label("region"), label("sector"), label("e6")
    d["education"] = d["e8"].map(EDUCATION)
    d["income"] = d["ie1b"].map(INCOME)

    # EFInA's own access strand: banked, other formal, informal only, excluded
    formal = (d["banked"] == 1) | (d["other_f"] == 2) | (d["mobile_money"] == 1)
    d["status"] = np.select(
        [d["banked"] == 1, formal, d["informal"] == 3],
        ["Banked", "Other formal", "Informal only"], "Excluded")
    d["excluded"] = (d["status"] == "Excluded").astype(int)
    d["not_formal"] = (~formal).astype(int)

    d["w"] = d["Weightingvariable"]
    d["stratum"] = d.groupby(["statecode", "sector"]).ngroup()
    d["cluster"] = d.groupby(["statecode", "sector", "lga_name", "ea_code"]).ngroup()
    return d.reset_index(drop=True)


def _design_cov(scores, d):
    """Covariance of weighted totals: enumeration areas as clusters, state by urban/rural as strata."""
    s = pd.DataFrame(np.asarray(scores))
    keys = [d["stratum"].to_numpy(), d["cluster"].to_numpy()]
    totals = s.groupby(keys).sum()
    by = totals.groupby(level=0)
    n = by.transform("count")
    dev = (totals - by.transform("mean")) * np.sqrt(n / (n - 1).clip(lower=1))
    return dev.T.to_numpy() @ dev.to_numpy()


def rates(d, y, by=None, order=None, where=None):
    """Weighted percentage of y (0/1) per group, with 95% intervals that allow for the sample design.

    Rows outside `where` keep their place in the design, which is the right way to treat a subgroup."""
    keep = np.ones(len(d), bool) if where is None else np.asarray(where, bool)
    yv = (d[y] if isinstance(y, str) else pd.Series(y, index=d.index)).to_numpy(float)
    g = pd.Series("All", index=d.index) if by is None else d[by]
    groups = order or sorted(g[keep].dropna().unique())
    out, scores = [], []
    for k in groups:
        m = keep & (g == k).to_numpy()
        w = np.where(m, d["w"], 0.0)
        p = np.nansum(w * yv) / w.sum()
        scores.append(np.where(m, w * (np.nan_to_num(yv) - p) / w.sum(), 0.0))
        out.append((k, int(m.sum()), p))
    cov = _design_cov(np.column_stack(scores), d)
    t = pd.DataFrame(out, columns=["group", "n", "p"]).set_index("group")
    se = np.sqrt(np.diag(cov))
    with np.errstate(divide="ignore", invalid="ignore"):
        lo_, half = np.log(t["p"] / (1 - t["p"])), 1.96 * se / (t["p"] * (1 - t["p"]))
        t["pct"], t["low"], t["high"] = 100 * t["p"], 100 / (1 + np.exp(-(lo_ - half))), 100 / (1 + np.exp(-(lo_ + half)))
    t.attrs["cov"] = cov.tolist()
    return t


def gap(t, a, b):
    """Difference between two rows of a rates() table, in points, with its 95% interval."""
    i, j, c = t.index.get_loc(a), t.index.get_loc(b), np.array(t.attrs["cov"])
    diff, se = t["p"].iloc[i] - t["p"].iloc[j], np.sqrt(c[i, i] + c[j, j] - 2 * c[i, j])
    return 100 * diff, 100 * (diff - 1.96 * se), 100 * (diff + 1.96 * se)


def group_test(t, d):
    """Design-based Wald test that every group in a rates() table has the same rate."""
    k = len(t)
    C = np.hstack([np.ones((k - 1, 1)), -np.eye(k - 1)])
    x = C @ t["p"].to_numpy()
    W = x @ np.linalg.solve(C @ np.array(t.attrs["cov"]) @ C.T, x)
    df = d["cluster"].nunique() - d["stratum"].nunique()
    F = W * (df - k + 2) / (df * (k - 1))
    return F, stats.f.sf(F, k - 1, df - k + 2)


def cramers_v(d, by, y="excluded"):
    t = pd.crosstab(d[by], d[y], values=d["w"], aggfunc="sum").fillna(0).to_numpy()
    t = t / t.sum()
    e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True)
    return float(np.sqrt(((t - e) ** 2 / e).sum() / min(t.shape[0] - 1, t.shape[1] - 1)))


def logit(d, X, y="excluded", weight="w", cap=None):
    """Weighted logistic regression with standard errors that allow for the sample design."""
    X = X.assign(const=1.0)
    A, yy = X.to_numpy(float), d[y].to_numpy(float)
    w = np.ones(len(d)) if weight is None else d[weight].to_numpy(float)
    if cap is not None:
        w = np.minimum(w, np.quantile(w, cap))
    w = w / w.mean()
    b = np.zeros(A.shape[1])
    for _ in range(50):
        p = 1 / (1 + np.exp(-A @ b))
        H = (A * (w * p * (1 - p))[:, None]).T @ A
        step = np.linalg.solve(H, A.T @ (w * (yy - p)))
        b += step
        if np.abs(step).max() < 1e-10:
            break
    Hi = np.linalg.inv(H)
    se = np.sqrt(np.diag(Hi @ _design_cov(A * (w * (yy - p))[:, None], d) @ Hi))
    t = pd.DataFrame({"OR": np.exp(b), "low": np.exp(b - 1.96 * se), "high": np.exp(b + 1.96 * se),
                      "p": 2 * stats.norm.sf(np.abs(b / se))}, index=X.columns).drop("const")
    p0 = np.average(yy, weights=w)
    ll = (w * (yy * np.log(p) + (1 - yy) * np.log(1 - p))).sum()
    ll0 = (w * (yy * np.log(p0) + (1 - yy) * np.log(1 - p0))).sum()
    t.attrs.update(n=len(d), r2=1 - ll / ll0)
    return t


def dummies(d, refs):
    """0/1 columns for each variable, leaving out the reference group."""
    return pd.concat([pd.get_dummies(d[c]).drop(columns=r).astype(float) for c, r in refs.items()], axis=1)


def save(section, values):
    """Keep the published numbers in one place, so the README, report and dashboard use the same ones."""
    clean = lambda v: ({str(k): clean(x) for k, x in v.items()} if isinstance(v, dict) else
                       [clean(x) for x in v] if isinstance(v, (list, tuple)) else
                       round(float(v), 4) if isinstance(v, (float, np.floating)) else
                       int(v) if isinstance(v, np.integer) else v)
    os.makedirs(RESULTS, exist_ok=True)
    with open(f"{RESULTS}/{section}.json", "w") as f:
        json.dump(clean(values), f, indent=1)


def table(t):
    return {k: {"n": r["n"], "pct": r["pct"], "low": r["low"], "high": r["high"]} for k, r in t.to_dict("index").items()}


# charts -------------------------------------------------------------------------------------------
BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e7e7e7"


def style():
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        "font.family": ["Segoe UI", "DejaVu Sans"], "font.size": 10, "text.color": INK, "axes.labelcolor": MUTED,
        "xtick.color": MUTED, "ytick.color": INK, "axes.edgecolor": "#c2c2c2", "axes.titlesize": 11,
        "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "axes.grid.axis": "x", "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
        "ytick.major.size": 0, "savefig.dpi": 170, "savefig.bbox": "tight", "figure.dpi": 90})
    return plt


def bars(ax, t, title="", xmax=None):
    """Horizontal bars with 95% interval whiskers and the value at the end."""
    y = np.arange(len(t))[::-1]
    ax.barh(y, t["pct"], height=0.62, color=BLUE)
    ax.errorbar(t["pct"], y, xerr=[t["pct"] - t["low"], t["high"] - t["pct"]], fmt="none", ecolor=INK, elinewidth=1, capsize=2)
    top = xmax or t["high"].max() * 1.18
    for yy, p, h in zip(y, t["pct"], t["high"]):
        ax.text(h + top * 0.015, yy, f"{p:.1f}%", va="center", fontsize=9)
    ax.set_yticks(y, t.index)
    ax.set_xlim(0, top)
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
    ax.set_title(title)
