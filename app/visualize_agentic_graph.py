
from pathlib import Path

from app.agentic.graph import clinical_graph

PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = PROJECT_ROOT / "reports"

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

mermaid_graph = (
    clinical_graph.get_graph().draw_mermaid()
)

print("=" * 60)
print("CLINICAL LANGGRAPH WORKFLOW")
print("=" * 60)

print(mermaid_graph)

output_file = (
    OUTPUT_DIR / "clinical_agentic_graph.mmd"
)

output_file.write_text(
    mermaid_graph,
    encoding="utf-8",
)

print("\nGraph saved to:", output_file)