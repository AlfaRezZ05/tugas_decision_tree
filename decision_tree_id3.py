"""
Tugas 2 Machine Learning: Decision Tree (Algoritma ID3 - Entropy & Information Gain)
Dataset: dataset_stroke.csv (15 data)
"""

import math
import subprocess
from pathlib import Path
import pandas as pd

TARGET = "Ket. Stroke"
FEATURES = ["Umur", "Hipertensi", "Diabetes"]


def entropy(series: pd.Series) -> float:
    """Hitung Entropy(S) = sum(-p_i * log2(p_i))."""
    probs = series.value_counts(normalize=True)
    val = float(-sum(p * math.log2(p) for p in probs if p > 0))
    return 0.0 if abs(val) < 1e-12 else val


def info_gain(df: pd.DataFrame, attr: str) -> float:
    """Hitung Information Gain(S, A)."""
    ent_total = entropy(df[TARGET])
    weighted_ent = sum(
        (len(sub) / len(df)) * entropy(sub[TARGET])
        for _, sub in df.groupby(attr, sort=False)
    )
    return ent_total - weighted_ent


def majority_class(series: pd.Series, fallback: str = "Ya") -> str:
    """Kembalikan kelas mayoritas; jika seri, gunakan mayoritas parent."""
    counts = series.value_counts()
    if len(counts) > 1 and counts.iloc[0] == counts.iloc[1]:
        return fallback
    return str(counts.index[0])


def build_id3(
    df: pd.DataFrame,
    features: list[str],
    branch: str = "ROOT",
    parent_major: str = "Ya",
    depth: int = 0,
) -> dict:
    """Bangun Decision Tree ID3 secara rekursif sambil mencetak proses."""
    indent = "  " * depth
    ent = entropy(df[TARGET])
    ya = int((df[TARGET] == "Ya").sum())
    tidak = int((df[TARGET] == "Tidak").sum())
    major = majority_class(df[TARGET], fallback=parent_major)

    print(f"{indent}[{branch}] n={len(df)} (Ya={ya}, Tidak={tidak}), Entropy={ent:.4f}")

    # Kondisi berhenti: node murni atau atribut habis
    if ent == 0.0 or not features:
        note = "Murni" if ent == 0.0 else ("Seri->Parent" if ya == tidak else f"Mayoritas {max(ya, tidak)}/{len(df)}")
        print(f"{indent}  -> LEAF: Ket. Stroke = {major} ({note})")
        return {"leaf": True, "pred": major, "n": len(df), "ya": ya, "tidak": tidak, "ent": ent, "note": note}

    # Hitung Gain setiap atribut dan pilih yang tertinggi
    gains = {attr: info_gain(df, attr) for attr in features}
    for attr, g in gains.items():
        print(f"{indent}  Gain({attr}) = {g:.4f}")

    best = max(gains, key=gains.get)
    print(f"{indent}  >>> Split: {best} (Gain = {gains[best]:.4f})")

    remaining = [f for f in features if f != best]
    children = {}
    for val, sub in df.groupby(best, sort=False):
        children[val] = build_id3(sub, remaining, f"{best}={val}", major, depth + 1)

    return {
        "leaf": False, "attr": best, "gain": gains[best],
        "n": len(df), "ya": ya, "tidak": tidak, "ent": ent, "children": children,
    }


def predict(node: dict, row: pd.Series) -> str:
    """Prediksi 1 baris data menggunakan tree hasil ID3."""
    if node["leaf"]:
        return node["pred"]
    val = row[node["attr"]]
    if val in node["children"]:
        return predict(node["children"][val], row)
    return "Ya" if node["ya"] >= node["tidak"] else "Tidak"


def extract_rules(node: dict, conds: list[str] | None = None) -> list[str]:
    """Ekstrak aturan IF-THEN dari Decision Tree."""
    conds = conds or []
    if node["leaf"]:
        return [f"IF {' AND '.join(conds)} THEN Ket. Stroke = {node['pred']} ({node['note']})"]
    rules = []
    for val, child in node["children"].items():
        rules.extend(extract_rules(child, conds + [f"{node['attr']} = {val}"]))
    return rules


def export_png(root: dict, out_dir: Path) -> Path:
    """Render Decision Tree ke file PNG menggunakan Graphviz (dot)."""
    lines = [
        'digraph ID3 {',
        '  graph [rankdir=TB, fontname="Helvetica", pad="0.3", nodesep="0.45", ranksep="0.65"];',
        '  node [fontname="Helvetica", fontsize=10, style="filled,rounded", shape=box];',
        '  edge [fontname="Helvetica", fontsize=9, color="#475569"];',
        '  labelloc="t"; label="Decision Tree ID3 - Dataset Keterangan Stroke (n = 15)"; fontsize=13;',
    ]
    idx = 0

    def add(node: dict) -> str:
        nonlocal idx
        idx += 1
        nid = f"N{idx}"
        if node["leaf"]:
            fill, border = ("#FEE2E2", "#DC2626") if node["pred"] == "Ya" else ("#DCFCE7", "#16A34A")
            lbl = f"Stroke: {node['pred']}\\nn={node['n']} (Ya={node['ya']}, Tidak={node['tidak']})\\nEnt={node['ent']:.4f} ({node['note']})"
            lines.append(f'  {nid} [label="{lbl}", fillcolor="{fill}", color="{border}"];')
        else:
            lbl = f"{node['attr']}\\nn={node['n']} (Ya={node['ya']}, Tidak={node['tidak']})\\nEnt={node['ent']:.4f} | Gain={node['gain']:.4f}"
            lines.append(f'  {nid} [label="{lbl}", fillcolor="#EFF6FF", color="#2563EB"];')
            for val, child in node["children"].items():
                cid = add(child)
                lines.append(f'  {nid} -> {cid} [label=" {val} "];')
        return nid

    add(root)
    lines.append("}")

    dot_path = out_dir / "decision_tree_id3.dot"
    png_path = out_dir / "decision_tree_id3.png"
    dot_path.write_text("\n".join(lines), encoding="utf-8")
    subprocess.run(["dot", "-Tpng", "-Gdpi=200", str(dot_path), "-o", str(png_path)], check=True)
    return png_path


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    df = pd.read_csv(base_dir / "dataset_stroke.csv")

    print("=== PROSES PEMBANGUNAN DECISION TREE (ID3) ===")
    tree = build_id3(df, FEATURES)

    print("\n=== ATURAN KEPUTUSAN (DECISION RULES) ===")
    for i, rule in enumerate(extract_rules(tree), 1):
        print(f"{i}. {rule}")

    preds = df.apply(lambda r: predict(tree, r), axis=1)
    acc = (preds == df[TARGET]).mean() * 100
    correct = int((preds == df[TARGET]).sum())
    print(f"\nAkurasi Data Latih : {correct}/{len(df)} ({acc:.2f}%)")

    png_path = export_png(tree, base_dir)
    print(f"Visualisasi Tree   : {png_path.name}")


if __name__ == "__main__":
    main()
