"""Doc graphify-out/graph.json -> graphify-out/graph_fx.html (graph kieu Obsidian, chay offline)."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "graphify-out"
PREFIX = [("game/", 0), ("models/", 1), ("anims/", 5), ("pipeline/", 2), ("kit/", 3),
          ("knowledge-base/", 4), ("docs/", 4)]

g = json.loads((OUT / "graph.json").read_text(encoding="utf8"))
nodes, links = g["nodes"], g.get("links") or g["edges"]
idx = {n["id"]: i for i, n in enumerate(nodes)}
edges = sorted({tuple(sorted((idx[e["source"]], idx[e["target"]]))) for e in links
                if e["source"] in idx and e["target"] in idx and e["source"] != e["target"]})
# cum lon xep truoc, de vi tri ban dau da gan dung
size = Counter(n.get("community", -1) for n in nodes)
rank = {c: k for k, (c, _) in enumerate(size.most_common())}
rows = []
for n in nodes:
    path = (n.get("source_file") or "").replace("\\", "/")
    group = next((a for p, a in PREFIX if path.startswith(p)), 6)
    line = (n.get("source_location") or "").replace("L", ":")
    rows.append([n.get("label") or n["id"], path + line if path else "", group, rank[n.get("community", -1)]])
data = json.dumps({"n": rows, "e": edges}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
html = (HERE / "template.html").read_text(encoding="utf8").replace("/*DATA*/null", data, 1)
(OUT / "graph_fx.html").write_text(html, encoding="utf8")
print(f"graph_fx.html: {len(nodes)} node, {len(edges)} canh")
