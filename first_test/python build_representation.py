import json
import os
import re


# ---------- LOAD JSON ----------
def load_json():
    with open("program_001.json", "r") as f:
        return json.load(f)


# ---------- LOAD ASM ----------
def load_asm():
    with open("program_001_O0_asm.txt", "r") as f:
        return f.read()


# ---------- LOAD DOT FILES ----------
def load_dot_files():
    dot_files = [f for f in os.listdir(".") if f.endswith(".dot")]

    cfg_data = {}

    for file in dot_files:
        with open(file, "r") as f:
            content = f.read()

        # Extract edges from DOT
        edges = re.findall(r'"?([\w\[\]]+)"?\s*->\s*"?([\w\[\]]+)"?', content)

        nodes = set()
        for src, dst in edges:
            nodes.add(src)
            nodes.add(dst)

        cfg_data[file] = {
            "num_nodes": len(nodes),
            "num_edges": len(edges),
            "edges": edges
        }

    return cfg_data


# ---------- BUILD SR ----------
def build_sr():
    data = load_json()
    asm = load_asm()
    cfg = load_dot_files()

    sr = {
        "program": "program_001",
        "asm": asm,
        "cfg": cfg,
        "features": data
    }

    return sr


# ---------- SAVE ----------
def save_sr(sr):
    with open("program_001_sr.json", "w") as f:
        json.dump(sr, f, indent=4)


# ---------- MAIN ----------
if __name__ == "__main__":
    sr = build_sr()
    save_sr(sr)
    print("✅ SR JSON created successfully!")