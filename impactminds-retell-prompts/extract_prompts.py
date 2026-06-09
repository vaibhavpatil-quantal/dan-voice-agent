"""
Extract all prompts from a Retell agent JSON export into a structured repo.

Output structure:
  impactminds-retell-prompts/
    README.md
    agent_meta.md
    global_prompt.md
    analysis/
      successful.md
      summary.md
      user_sentiment.md
      post_call_extraction_fields.md
    nodes/
      NN_<slug>.md         (one per conversation/function/transfer node)
    tools/
      <tool_name>.md
"""
import json
import re
from pathlib import Path

SRC = Path("final-version-offtopic-gaurdrails.json")
OUT = Path("impactminds-retell-prompts")


def slug(s: str) -> str:
    s = (s or "").strip().lower()
    s = re.sub(r"[^a-z0-9]+", "_", s)
    return s.strip("_") or "unnamed"


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))

    if OUT.exists():
        import shutil
        shutil.rmtree(OUT)
    OUT.mkdir()

    # ---- agent meta ----
    meta_fields = [
        "agent_id", "agent_name", "version", "version_title", "is_published",
        "language", "voice_id", "channel", "webhook_url",
        "max_call_duration_ms", "interruption_sensitivity",
        "post_call_analysis_model", "last_modification_timestamp",
    ]
    meta_lines = ["# Agent Meta", ""]
    for k in meta_fields:
        if k in data:
            meta_lines.append(f"- **{k}**: `{data[k]}`")
    meta_lines.append("")
    meta_lines.append(f"- **assigned_tags**: `{data.get('assigned_tags')}`")
    meta_lines.append(f"- **webhook_events**: `{data.get('webhook_events')}`")
    write(OUT / "agent_meta.md", "\n".join(meta_lines))

    # ---- global prompt ----
    cf = data["conversationFlow"]
    gp = cf.get("global_prompt", "")
    write(OUT / "global_prompt.md", f"# Global Prompt\n\n{gp}\n")

    # ---- analysis prompts ----
    write(OUT / "analysis" / "successful.md",
          f"# analysis_successful_prompt\n\n{data.get('analysis_successful_prompt','')}\n")
    write(OUT / "analysis" / "summary.md",
          f"# analysis_summary_prompt\n\n{data.get('analysis_summary_prompt','')}\n")
    write(OUT / "analysis" / "user_sentiment.md",
          f"# analysis_user_sentiment_prompt\n\n{data.get('analysis_user_sentiment_prompt','')}\n")

    # ---- post-call analysis extraction fields ----
    fields = data.get("post_call_analysis_data", []) or []
    lines = ["# Post-Call Analysis Extraction Fields", "",
             f"Total fields: **{len(fields)}**", "",
             "Each field is extracted by the post-call LLM from the call transcript.",
             "", "---", ""]
    for i, f in enumerate(fields):
        lines.append(f"## {i+1}. `{f.get('name','')}`")
        lines.append("")
        lines.append(f"- **type**: `{f.get('type','')}`")
        if "examples" in f:
            lines.append(f"- **examples**: `{f.get('examples')}`")
        if "choices" in f:
            lines.append(f"- **choices**: `{f.get('choices')}`")
        lines.append("")
        lines.append("**Description / extraction prompt:**")
        lines.append("")
        lines.append("> " + (f.get("description", "") or "").replace("\n", "\n> "))
        lines.append("")
        lines.append("---")
        lines.append("")
    write(OUT / "analysis" / "post_call_extraction_fields.md", "\n".join(lines))

    # ---- conversation flow nodes ----
    nodes = cf.get("nodes", [])
    for i, n in enumerate(nodes):
        name = n.get("name", n.get("id", f"node_{i}"))
        ntype = n.get("type", "unknown")
        nid = n.get("id", "")
        filename = f"{i:02d}_{slug(name)}.md"
        body = [f"# Node {i:02d} — {name.strip()}", ""]
        body.append(f"- **id**: `{nid}`")
        body.append(f"- **type**: `{ntype}`")
        # tool linkage if function node
        if ntype == "function":
            tname = n.get("tool_name") or n.get("toolName")
            if tname:
                body.append(f"- **tool**: `{tname}`")
        body.append("")
        # instruction (if any)
        instr = n.get("instruction")
        if isinstance(instr, dict) and instr.get("text"):
            body.append("## Instruction")
            body.append("")
            body.append(instr["text"])
            body.append("")
        # edges with transition prompts
        edges = n.get("edges", []) or []
        if edges:
            body.append("## Edges / Transitions")
            body.append("")
            for j, e in enumerate(edges):
                dest = e.get("destination_node_id", "")
                tc = e.get("transition_condition", {}) or {}
                ttype = tc.get("type", "")
                prompt = tc.get("prompt", "")
                body.append(f"### Edge {j} → `{dest}`")
                body.append("")
                body.append(f"- **type**: `{ttype}`")
                if prompt:
                    body.append("")
                    body.append("**Transition prompt:**")
                    body.append("")
                    body.append("> " + prompt.replace("\n", "\n> "))
                body.append("")
        write(OUT / "nodes" / filename, "\n".join(body))

    # ---- tools ----
    tools = cf.get("tools", []) or []
    for t in tools:
        tname = t.get("name", "unnamed_tool")
        body = [f"# Tool: `{tname}`", ""]
        body.append(f"- **type**: `{t.get('type','')}`")
        body.append(f"- **url**: `{t.get('url','')}`")
        body.append(f"- **method**: `{t.get('method','')}`")
        if "speak_during_execution" in t:
            body.append(f"- **speak_during_execution**: `{t.get('speak_during_execution')}`")
        if "execution_message_description" in t:
            body.append(f"- **execution_message**: {t.get('execution_message_description')}")
        body.append("")
        body.append("## Description (LLM-facing)")
        body.append("")
        body.append(t.get("description", "") or "_(empty)_")
        body.append("")
        params = t.get("parameters")
        if params:
            body.append("## Parameters schema")
            body.append("")
            body.append("```json")
            body.append(json.dumps(params, indent=2))
            body.append("```")
            body.append("")
        write(OUT / "tools" / f"{slug(tname)}.md", "\n".join(body))

    # ---- README ----
    readme = []
    readme.append("# Impact Minds — Retell Agent Prompts")
    readme.append("")
    readme.append(f"Extracted from `{SRC.name}` on agent version "
                  f"**{data.get('version','?')}** "
                  f"({data.get('version_title','')}).")
    readme.append("")
    readme.append("This repo is the **source of truth for every LLM-facing prompt** "
                  "in the Impact Minds Retell agent — global system prompt, per-node "
                  "instructions, edge transition prompts, tool descriptions, and "
                  "post-call analysis extraction prompts.")
    readme.append("")
    readme.append("## Structure")
    readme.append("")
    readme.append("| Path | What's in it |")
    readme.append("|------|--------------|")
    readme.append("| `agent_meta.md` | Agent ID, version, voice, webhook URL, etc. |")
    readme.append("| `global_prompt.md` | The agent's top-level system prompt (persona, policies, guardrails) |")
    readme.append("| `nodes/` | One markdown file per conversation flow node, with its instruction text + transition prompts |")
    readme.append("| `tools/` | LLM-facing description and parameters schema for each function tool |")
    readme.append("| `analysis/` | Post-call analysis prompts (success, summary, sentiment) + per-field extraction prompts |")
    readme.append("")
    readme.append("## Node inventory")
    readme.append("")
    readme.append("| # | Name | Type | Edges |")
    readme.append("|---|------|------|-------|")
    for i, n in enumerate(nodes):
        readme.append(f"| {i:02d} | {n.get('name','').strip()} | "
                      f"`{n.get('type','')}` | {len(n.get('edges',[]) or [])} |")
    readme.append("")
    readme.append("## Tools inventory")
    readme.append("")
    for t in tools:
        readme.append(f"- **`{t.get('name')}`** — `{t.get('method','')} {t.get('url','')}`")
    readme.append("")
    readme.append("## How to use")
    readme.append("")
    readme.append("- Edit prompts here, review via PRs, then paste back into Retell when promoting a new version.")
    readme.append("- Tag releases (e.g., `v11-reschedule-cancel`) to mirror Retell agent versions.")
    readme.append("- For diffs across Retell versions, re-run the extraction script and commit.")
    write(OUT / "README.md", "\n".join(readme))

    # ---- .gitignore ----
    write(OUT / ".gitignore", "\n".join([
        "# editor", ".vscode/", ".idea/", "*.swp",
        "# os", ".DS_Store", "Thumbs.db",
        "# python (if you keep extract script here)", "__pycache__/", "*.pyc",
        "",
    ]))

    # quick stats
    md_files = list(OUT.rglob("*.md"))
    print(f"Wrote {len(md_files)} markdown files into {OUT}/")
    for p in sorted(md_files):
        print(f"  {p.relative_to(OUT)}")


if __name__ == "__main__":
    main()
