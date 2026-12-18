"""
Visualise Marker results locally.

Usage:
    pip install pandas matplotlib plotly openpyxl jinja2
    python visualize_results.py path/to/marker_results.zip      # or an unzipped folder
Outputs go to <results>/charts, plus metrics_summary.xlsx and report.html
"""
import os, sys, json, glob, base64, zipfile, tempfile
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- locate results ----------
src = sys.argv[1] if len(sys.argv) > 1 else "marker_results.zip"
if src.endswith(".zip"):
    root = os.path.splitext(os.path.abspath(src))[0] + "_unzipped"
    with zipfile.ZipFile(src) as z: z.extractall(root)
else:
    root = os.path.abspath(src)
# if the zip contains a single wrapper folder, or the summary sits deeper, find it
hits = glob.glob(os.path.join(root, "**", "metrics_summary.json"), recursive=True)
OUT = os.path.dirname(hits[0]) if hits else root
CHART_DIR = os.path.join(OUT, "charts"); os.makedirs(CHART_DIR, exist_ok=True)

metrics_path = os.path.join(OUT, "metrics_summary.json")
if not os.path.exists(metrics_path):  # fall back to per-PDF json files
    all_metrics = [json.load(open(p)) for p in glob.glob(os.path.join(OUT, "*", "*_metrics.json"))]
else:
    all_metrics = json.load(open(metrics_path))
assert all_metrics, "No metrics found in " + OUT
df = pd.DataFrame(all_metrics)

tl_path = os.path.join(OUT, "timelines.json")
TIMELINES = json.load(open(tl_path)) if os.path.exists(tl_path) else {}
if not TIMELINES:
    print("timelines.json not found -> RAM/CPU-over-time charts will be empty (see Colab cell).")

plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": .25, "font.size": 10})
C = {"blue": "#2563eb", "green": "#16a34a", "orange": "#f59e0b", "red": "#dc2626", "purple": "#7c3aed", "grey": "#64748b"}

# ---------- summary table ----------
cols = ["file", "pages", "Model loading time (s)", "Average time per page (s)", "Total conversion time (s)",
        "Extracted words", "Markdown table count", "Extracted images", "Output size (MB)",
        "Peak RAM (MB)", "Average RAM (MB)", "Average CPU (% machine)", "Peak CPU (% of one core)"]
table = df[cols].set_index("file")
table.to_excel(os.path.join(OUT, "metrics_summary.xlsx"))
(table.style.format(precision=2)
 .background_gradient(subset=["Average time per page (s)", "Total conversion time (s)"], cmap="YlOrRd")
 .background_gradient(subset=["Peak RAM (MB)", "Average RAM (MB)"], cmap="Blues")
 .background_gradient(subset=["Extracted words"], cmap="Greens")
 .set_caption("Marker PDF extraction: summary")).to_html(os.path.join(CHART_DIR, "summary_table.html"))
print(table.round(2).to_string())

# ---------- dashboard per PDF ----------
def dashboard(m):
    name = os.path.splitext(m["file"])[0]
    fig, ax = plt.subplots(2, 3, figsize=(17, 9))
    fig.suptitle(f"{m['file']}  |  {m['pages']} pages  |  {'GPU' if m.get('gpu') else 'CPU'}  |  "
                 f"force_ocr={m.get('force_ocr')}", fontsize=14, fontweight="bold")

    a = ax[0, 0]; pt = m.get("Per-page times (s)")
    if pt:
        pages = np.arange(1, len(pt) + 1)
        a.bar(pages, pt, color=[C["red"] if t > 1.5 * np.mean(pt) else C["blue"] for t in pt])
        a.axhline(np.mean(pt), color=C["orange"], ls="--", label=f"avg {np.mean(pt):.2f}s")
        a.set_xlabel("Page"); a.set_ylabel("Seconds"); a.legend()
        if len(pages) <= 25: a.set_xticks(pages)
    else:
        a.text(.5, .5, "No per-page times", ha="center"); a.axis("off")
    a.set_title("Processing time per page (red = slow outlier)")

    tl = TIMELINES.get(name)
    a = ax[0, 1]
    if tl and tl["ram"]:
        t = np.arange(len(tl["ram"])) * tl["dt"]
        a.plot(t, tl["ram"], color=C["purple"], lw=2); a.fill_between(t, tl["ram"], alpha=.15, color=C["purple"])
        i = int(np.argmax(tl["ram"]))
        a.annotate(f"peak {tl['ram'][i]:.0f} MB", (t[i], tl["ram"][i]), xytext=(5, -18),
                   textcoords="offset points", arrowprops=dict(arrowstyle="->"))
        a.set_xlabel("Time (s)"); a.set_ylabel("MB")
    a.set_title("RAM usage over time")

    a = ax[0, 2]
    if tl and tl["cpu"]:
        t = np.arange(len(tl["cpu"])) * tl["dt"]
        a.plot(t, tl["cpu"], color=C["green"], lw=1.5)
        a.axhline(100, color=C["grey"], ls=":", label="1 core = 100%"); a.legend()
        a.set_xlabel("Time (s)"); a.set_ylabel("% of one core")
    a.set_title("CPU usage over time")

    a = ax[1, 0]
    b = a.bar(["Average RAM", "Peak RAM"], [m["Average RAM (MB)"], m["Peak RAM (MB)"]], color=[C["blue"], C["purple"]])
    a.bar_label(b, fmt="%.0f MB"); a.set_title("Memory")

    a = ax[1, 1]
    items = {"Tables": m["Markdown table count"], "Images": m["Extracted images"], "Pages": m["pages"]}
    b = a.bar(items.keys(), items.values(), color=[C["orange"], C["green"], C["grey"]]); a.bar_label(b)
    a.set_title(f"Content found  ({m['Extracted words']:,} words)")

    a = ax[1, 2]
    parts = {"Model loading": m["Model loading time (s)"], "Conversion": m["Total conversion time (s)"]}
    a.pie(parts.values(), labels=[f"{k}\n{v:.1f}s" for k, v in parts.items()], colors=[C["orange"], C["blue"]],
          autopct="%1.0f%%", startangle=90, wedgeprops=dict(width=.45))
    a.set_title("Where the time goes"); a.grid(False)

    plt.tight_layout(rect=[0, 0, 1, .95])
    fig.savefig(os.path.join(CHART_DIR, f"{name}_dashboard.png"), bbox_inches="tight"); plt.close(fig)

for m in all_metrics: dashboard(m)

# ---------- comparison across PDFs ----------
if len(all_metrics) > 1:
    fig, ax = plt.subplots(1, 3, figsize=(17, 4.8))
    names = [os.path.splitext(m["file"])[0] for m in all_metrics]
    b = ax[0].barh(names, df["Average time per page (s)"], color=C["blue"]); ax[0].bar_label(b, fmt="%.2fs")
    ax[0].set_title("Avg time per page"); ax[0].invert_yaxis()
    x = np.arange(len(names)); w = .38
    ax[1].bar(x - w/2, df["Average RAM (MB)"], w, label="Average", color=C["blue"])
    ax[1].bar(x + w/2, df["Peak RAM (MB)"], w, label="Peak", color=C["purple"])
    ax[1].set_xticks(x); ax[1].set_xticklabels(names, rotation=30, ha="right"); ax[1].legend(); ax[1].set_title("RAM (MB)")
    sc = ax[2].scatter(df["Extracted words"], df["Average time per page (s)"],
                       s=80 + 40 * df["Markdown table count"], c=df["Peak RAM (MB)"], cmap="viridis")
    for n, xw, yt in zip(names, df["Extracted words"], df["Average time per page (s)"]):
        ax[2].annotate(n, (xw, yt), xytext=(5, 5), textcoords="offset points")
    ax[2].set_xlabel("Extracted words"); ax[2].set_ylabel("s / page")
    ax[2].set_title("Words vs speed (bubble = tables, colour = peak RAM)")
    plt.colorbar(sc, ax=ax[2], label="Peak RAM MB")
    plt.tight_layout(); fig.savefig(os.path.join(CHART_DIR, "comparison.png"), bbox_inches="tight"); plt.close(fig)

# ---------- interactive chart ----------
try:
    import plotly.graph_objects as go
    fig = go.Figure()
    for m in all_metrics:
        pt = m.get("Per-page times (s)")
        if pt: fig.add_trace(go.Scatter(x=list(range(1, len(pt)+1)), y=pt, mode="lines+markers", name=m["file"]))
    fig.update_layout(title="Seconds per page", xaxis_title="Page", yaxis_title="Seconds", template="plotly_white")
    fig.write_html(os.path.join(CHART_DIR, "per_page_interactive.html"))
except ImportError:
    print("plotly not installed -> skipped interactive chart (pip install plotly)")

# ---------- HTML report ----------
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
gpu = any(m.get("gpu") for m in all_metrics)
html = ["<html><head><meta charset='utf-8'><title>Marker report</title><style>body{font-family:Arial;margin:30px;max-width:1200px}"
        "table{border-collapse:collapse}td,th{border:1px solid #ddd;padding:6px 10px}th{background:#f1f5f9}img{max-width:100%}</style></head><body>",
        "<h1>Marker PDF extraction report</h1>", f"<p>Runtime: {'GPU' if gpu else 'CPU'}</p>", table.round(2).to_html()]
for png in sorted(glob.glob(os.path.join(CHART_DIR, "*.png"))):
    html.append(f"<h2>{os.path.basename(png)}</h2><img src='data:image/png;base64,{b64(png)}'>")
html.append("</body></html>")
open(os.path.join(OUT, "report.html"), "w", encoding="utf-8").write("\n".join(html))
print("\nDone. Open:", os.path.join(OUT, "report.html"), "\nCharts:", CHART_DIR)