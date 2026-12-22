import io
import json
import zipfile
from pathlib import PurePosixPath
from datetime import datetime
from types import SimpleNamespace

import pandas as pd
import plotly.express as px
import streamlit as st

import auditor as engine

st.set_page_config(
    page_title="CodeGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Reuse the existing auditor.py engine. Ollama stays local.
st.markdown("""
<style>
    .block-container {padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1500px;}
    [data-testid="stSidebar"] {border-right: 1px solid rgba(128,128,128,.18);}
    .cg-brand {font-size: 1.55rem; font-weight: 800; letter-spacing: .08em;}
    .cg-muted {color: #8993a4; font-size: .86rem;}
    .cg-card {padding: 1rem 1.1rem; border: 1px solid rgba(128,128,128,.22);
              border-radius: 14px; background: rgba(128,128,128,.045);}
    .cg-risk {font-size: 2rem; font-weight: 800; line-height: 1.2;}
    div[data-testid="stMetric"] {border: 1px solid rgba(128,128,128,.18);
       padding: 14px 16px; border-radius: 13px; background: rgba(128,128,128,.04);}
    .stButton button {border-radius: 10px; font-weight: 650;}
</style>
""", unsafe_allow_html=True)

SEVERITY_WEIGHT = {"high": 10, "medium": 4, "low": 1}
SEVERITY_ORDER = {"high": 0, "medium": 1, "low": 2}
SUPPORTED = (
    ".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".go", ".rb", ".php",
    ".c", ".h", ".cpp", ".cs", ".rs", ".sh", ".sql", ".html", ".json",
    ".yaml", ".yml", ".toml", ".txt"
)
SKIP_PARTS = {
    "node_modules", ".git", "venv", ".venv", "__pycache__", "dist",
    "build", "site-packages", ".next", "target"
}

def is_supported(name):
    p = PurePosixPath(name)
    lower = p.name.lower()
    return (
        not any(part in SKIP_PARTS for part in p.parts)
        and (p.suffix.lower() in SUPPORTED or lower in {
            "requirements.txt", "dockerfile", ".env", ".env.local",
            ".env.development", ".env.production"
        })
    )

def read_uploads(uploaded):
    """Read individual files and ZIP uploads safely; return {relative_path: text}."""
    files = {}
    skipped = []
    for item in uploaded or []:
        raw = item.getvalue()
        name = item.name.replace("\\", "/")
        if name.lower().endswith(".zip"):
            try:
                with zipfile.ZipFile(io.BytesIO(raw)) as zf:
                    for info in zf.infolist():
                        if info.is_dir():
                            continue
                        safe = PurePosixPath(info.filename)
                        if safe.is_absolute() or ".." in safe.parts:
                            skipped.append(f"{info.filename}: unsafe ZIP path skipped")
                            continue
                        rel = str(safe)
                        if not is_supported(rel):
                            skipped.append(f"{rel}: unsupported file or excluded folder")
                            continue
                        if info.file_size > 200_000:
                            skipped.append(f"{rel}: larger than 200 KB")
                            continue
                        try:
                            files[rel] = zf.read(info).decode("utf-8", errors="replace")
                        except Exception as exc:
                            skipped.append(f"{rel}: could not read ({exc})")
            except zipfile.BadZipFile:
                skipped.append(f"{name}: invalid ZIP file")
        else:
            if not is_supported(name):
                skipped.append(f"{name}: unsupported file")
            elif len(raw) > 200_000:
                skipped.append(f"{name}: larger than 200 KB")
            else:
                files[name.split("/")[-1]] = raw.decode("utf-8", errors="replace")
    return files, skipped

def flatten(results):
    rows = []
    for result in results:
        for finding in result["findings"]:
            rows.append({**finding, "file": result["name"]})
    return sorted(rows, key=lambda x: (
        SEVERITY_ORDER.get(x.get("severity"), 9),
        x.get("source") != "verified",
        x.get("file", ""),
        x.get("line", 0)
    ))

def file_score(findings):
    return min(100, round(sum(
        SEVERITY_WEIGHT.get(f.get("severity"), 0) *
        (1 if f.get("source") == "verified" else 0.5)
        for f in findings
    )))

def overall_score(findings):
    # A project-level capped indicator, not a probability that code is unsafe.
    return min(100, round(sum(
        SEVERITY_WEIGHT.get(f.get("severity"), 0) *
        (1 if f.get("source") == "verified" else 0.5)
        for f in findings
    )))

def make_markdown(project_name, results, gaps, model):
    all_findings = flatten(results)
    lines = [
        f"# CodeGuard AI – Audit Report",
        f"- Project: {project_name}",
        f"- Generated: {datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- Local model: {model}",
        f"- Files analyzed: {len(results)}",
        f"- Findings: {len(all_findings)}",
        "",
        "> A clean report does not prove that code is safe. LLM findings are review suggestions unless independently verified.",
        "",
        "## Risk by file",
    ]
    for r in sorted(results, key=lambda x: file_score(x["findings"]), reverse=True):
        lines.append(f"- **{r['name']}** — {file_score(r['findings'])}/100")
    lines += ["", "## Findings"]
    if not all_findings:
        lines.append("No findings were returned by the configured checks.")
    for f in all_findings:
        lines += [
            f"### [{f['severity'].upper()}] {f['title']}",
            f"- File: `{f['file']}`",
            f"- Line: {f.get('line', 0)}",
            f"- Agent: {f.get('agent', 'unknown')}",
            f"- Evidence/source: {f.get('source', 'unknown')}",
            f"- Detail: {f.get('detail', '')}",
            f"- Suggested fix: {f.get('fix', '')}",
            ""
        ]
    lines += ["## Not fully checked"]
    lines += [f"- {g}" for g in gaps] if gaps else ["- None recorded."]
    return "\n".join(lines)

# Sidebar navigation and configuration
with st.sidebar:
    st.markdown('<div class="cg-brand">🛡️ CODEGUARD AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="cg-muted">Local multi-agent code intelligence</div>', unsafe_allow_html=True)
    st.divider()
    page = st.radio("WORKSPACE", ["Overview", "Run Audit", "Findings", "Reports", "Settings"], label_visibility="visible")
    st.divider()
    st.caption("LOCAL MODEL")
    model = st.text_input("Ollama model", value="llama3.1:8b", help="Must match a model shown by `ollama list`.")
    st.caption("Ollama endpoint: localhost:11434")
    st.caption("Code is sent to your local Ollama server by this app.")

# Initialize state
if "audit_results" not in st.session_state:
    st.session_state.audit_results = []
if "audit_gaps" not in st.session_state:
    st.session_state.audit_gaps = []
if "audit_name" not in st.session_state:
    st.session_state.audit_name = "My project"
if "audit_model" not in st.session_state:
    st.session_state.audit_model = model
if "audit_time" not in st.session_state:
    st.session_state.audit_time = None

all_findings = flatten(st.session_state.audit_results)
counts = {s: sum(1 for f in all_findings if f.get("severity") == s) for s in ("high", "medium", "low")}
risk = overall_score(all_findings)

def header(title, subtitle):
    st.title(title)
    st.caption(subtitle)

if page == "Overview":
    header("Project overview", "A focused workspace for reviewing code quality, security and implementation authenticity.")
    left, right = st.columns([1.5, 1])
    with left:
        st.markdown('<div class="cg-card"><b>Audit workspace</b><p class="cg-muted">Upload a ZIP of your project or select source files to begin an audit. The three specialist agents review the code independently.</p></div>', unsafe_allow_html=True)
        if st.button("＋  Start a new audit", type="primary", use_container_width=True):
            st.session_state.nav_to_audit = True
            st.rerun()
    with right:
        st.markdown('<div class="cg-card"><b>Execution mode</b><p class="cg-muted">Local Ollama · Local Python analysis · No external LLM API</p></div>', unsafe_allow_html=True)
    st.subheader("Latest audit snapshot")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Risk indicator", f"{risk}/100", help="Weighted finding score; not a probability.")
    c2.metric("Files analyzed", len(st.session_state.audit_results))
    c3.metric("High severity", counts["high"])
    c4.metric("Total findings", len(all_findings))
    if st.session_state.audit_results:
        st.subheader("Findings by severity")
        chart_data = pd.DataFrame({"Severity": ["High", "Medium", "Low"],
                                   "Findings": [counts["high"], counts["medium"], counts["low"]]})
        fig = px.bar(chart_data, x="Severity", y="Findings", color="Severity",
                     color_discrete_map={"High": "#dc5555", "Medium": "#d99a32", "Low": "#4389c7"})
        fig.update_layout(showlegend=False, margin=dict(l=10, r=10, t=20, b=10), height=280)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No audit has been run in this session yet. Open **Run Audit** to select a project.")

elif page == "Run Audit" or st.session_state.get("nav_to_audit", False):
    st.session_state.nav_to_audit = False
    header("Run a code audit", "Select a project archive or source files. Excluded dependency and build folders are skipped.")
    project_name = st.text_input("Project name", value=st.session_state.audit_name)
    uploads = st.file_uploader(
        "Upload project ZIP or source files",
        type=None,
        accept_multiple_files=True,
        help="For a full project, ZIP the project folder. You can also select multiple source files."
    )
    st.markdown("**Agents that will run**")
    a1, a2, a3 = st.columns(3)
    with a1:
        st.markdown('<div class="cg-card">🛡️ <b>Security Agent</b><p class="cg-muted">Secrets, unsafe calls, injection and insecure configurations.</p></div>', unsafe_allow_html=True)
    with a2:
        st.markdown('<div class="cg-card">🐞 <b>Correctness Agent</b><p class="cg-muted">Logic defects, edge cases, exception handling and resource issues.</p></div>', unsafe_allow_html=True)
    with a3:
        st.markdown('<div class="cg-card">🔎 <b>Authenticity Agent</b><p class="cg-muted">Invented APIs, questionable libraries and misleading implementations.</p></div>', unsafe_allow_html=True)
    st.warning("Only upload code you are authorized to analyze. Avoid uploading real credentials, private keys or production secrets.")
    run = st.button("▶  Analyze project", type="primary", disabled=not uploads, use_container_width=True)
    if run:
        files, skipped = read_uploads(uploads)
        if not files:
            st.error("No supported files were found. Upload a ZIP or supported source files.")
        else:
            st.session_state.audit_results = []
            st.session_state.audit_gaps = list(skipped)
            st.session_state.audit_name = project_name.strip() or "Project"
            st.session_state.audit_model = model
            engine.ARGS = SimpleNamespace(model=model, offline=False, no_llm=False)
            local_modules = {
                PurePosixPath(name).stem for name in files
            } | {
                part.removesuffix(".py")
                for name in files for part in PurePosixPath(name).parts
            }
            progress = st.progress(0, text="Preparing audit...")
            status = st.empty()
            results = []
            for index, (name, code) in enumerate(files.items(), start=1):
                status.write(f"Analyzing **{name}** ({index}/{len(files)})")
                try:
                    findings, gaps = engine.audit_file(name, code, local_modules)
                    results.append({"name": name, "findings": findings})
                    st.session_state.audit_gaps.extend(f"{name}: {g}" for g in gaps)
                except Exception as exc:
                    st.session_state.audit_gaps.append(f"{name}: audit failed: {exc}")
                st.session_state.audit_results = results.copy()
                progress.progress(index / len(files), text=f"Processed {index} of {len(files)} files")
            st.session_state.audit_time = datetime.now().astimezone().isoformat(timespec="seconds")
            status.success(f"Audit finished: {len(results)} files processed.")
            st.rerun()

elif page == "Findings":
    header("Findings", "Review all detected issues, ordered by severity and evidence source.")
    c1, c2, c3 = st.columns(3)
    c1.metric("High", counts["high"])
    c2.metric("Medium", counts["medium"])
    c3.metric("Low", counts["low"])
    if all_findings:
        f1, f2, f3 = st.columns([1, 1, 1.4])
        with f1:
            severity_filter = st.multiselect("Severity", ["high", "medium", "low"], default=["high", "medium", "low"])
        with f2:
            agent_options = sorted({f.get("agent", "unknown") for f in all_findings})
            agent_filter = st.multiselect("Agent", agent_options, default=agent_options)
        with f3:
            search = st.text_input("Search findings", placeholder="Search title, file or detail")
        filtered = [f for f in all_findings if f.get("severity") in severity_filter and f.get("agent", "unknown") in agent_filter]
        if search:
            filtered = [f for f in filtered if search.lower() in " ".join(str(f.get(k, "")) for k in ("title", "file", "detail", "fix")).lower()]
        for f in filtered:
            title = f"[{f.get('severity','?').upper()}] {f.get('title','Untitled')} — {f.get('file')}:{f.get('line', 0)}"
            with st.expander(title):
                st.write(f"**Agent:** {f.get('agent', 'unknown')}  ·  **Evidence:** {f.get('source', 'unknown')}")
                st.write(f.get("detail", ""))
                st.info("Suggested fix: " + f.get("fix", "Review manually."))
        if not filtered:
            st.info("No findings match the selected filters.")
    else:
        st.info("Run an audit to populate findings.")

elif page == "Reports":
    header("Reports", "Export the consolidated audit results and the limitations recorded during analysis.")
    if st.session_state.audit_results:
        md = make_markdown(st.session_state.audit_name, st.session_state.audit_results,
                           st.session_state.audit_gaps, st.session_state.audit_model)
        payload = {
            "project": st.session_state.audit_name,
            "generated_at": st.session_state.audit_time,
            "model": st.session_state.audit_model,
            "risk_indicator": risk,
            "files": st.session_state.audit_results,
            "findings": all_findings,
            "not_fully_checked": st.session_state.audit_gaps,
            "disclaimer": "A low score does not prove code is safe. Model findings require human review."
        }
        c1, c2, c3 = st.columns(3)
        c1.download_button("⬇ Markdown report", md, file_name="codeguard_report.md", mime="text/markdown", use_container_width=True)
        c2.download_button("⬇ JSON report", json.dumps(payload, indent=2), file_name="codeguard_report.json", mime="application/json", use_container_width=True)
        c3.download_button("⬇ HTML dashboard snapshot", "<html><body><pre>" + md.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") + "</pre></body></html>", file_name="codeguard_report.html", mime="text/html", use_container_width=True)
        st.subheader("Report preview")
        st.markdown(md)
    else:
        st.info("There is no report yet. Run an audit first.")

elif page == "Settings":
    header("Settings", "Local model and audit behavior.")
    st.text_input("Ollama model", value=model, disabled=True)
    st.code("http://localhost:11434/api/chat", language="text")
    st.markdown("""
    **Current execution design**
    - Model inference is sent to the local Ollama endpoint.
    - The configured model name must exist in `ollama list`.
    - Static Python checks run locally before the LLM agents.
    - Package existence checks use PyPI unless offline mode is enabled in the engine.
    - The dashboard does not claim that a clean audit proves code is safe.
    """)
    st.caption("GPU allocation was verified separately on this machine; this app does not repeatedly test GPU utilization.")
