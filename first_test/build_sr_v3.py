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


# ---------- FIXED ASM EXTRACTION ----------
def extract_function_asm(full_asm, func_name):
    # Special handling for operator[]
    if func_name == "operator[]":
        possible_names = ["ixEm", "operator"]
    else:
        possible_names = [func_name]

    for name in possible_names:
        safe_name = re.escape(name)

        pattern = r"<[^>]*" + safe_name + r"[^>]*>:(.*?)(?=\n\nDisassembly|$)"
        match = re.search(pattern, full_asm, re.S)

        if match:
            return match.group(0).strip()

    return ""


# ---------- BUILD SR ----------
def build_sr():
    data = load_json()
    asm = load_asm()
    cfg = load_dot_files()

    functions = []

    for func in data["Functions"]:
        name = func["Function Boundaries"]["Name"]

        # Fix function name
        if name == "operator[]":
            clean_name = "operator_index"
        else:
            clean_name = name

        # Match CFG
        matched_cfg = None
        for file, cfg_data in cfg.items():
            if name in file:
                matched_cfg = cfg_data
                break

        # Extract ASM per function
        func_asm = extract_function_asm(asm, name)

        # Extract metrics
        instruction_count = func["Structural Features"]["Instruction Count"]
        conditions = func["Control Flow"]["Conditions"]
        nodes = func["Control Flow"]["Nodes"]

        # Build function object
        functions.append({
            "name": clean_name,
            "cfg": matched_cfg,
            "features": func,
            "asm": func_asm,
            "semantics": {
                "complexity": "high" if instruction_count > 40 else "low",
                "has_loop": matched_cfg and matched_cfg["num_edges"] > matched_cfg["num_nodes"],
                "has_condition": conditions > 0,
                "is_large_function": instruction_count > 50,
                "branch_density": conditions / nodes if nodes > 0 else 0
            }
        })

    sr = {
        "program": "program_001",
        "functions": functions
    }

    return sr


# ---------- SAVE ----------
def save_sr(sr):
    with open("program_001_sr_v3_final.json", "w") as f:
        json.dump(sr, f, indent=4)


# ---------- MAIN ----------
if __name__ == "__main__":
    sr = build_sr()
    save_sr(sr)
    print("✅ FINAL SR (with ASM per function) created successfully!")