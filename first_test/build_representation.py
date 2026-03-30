import json
import os
import glob

# current folder (because the script is inside first_test)
DATA_FOLDER = "."


def load_json():
    path = os.path.join(DATA_FOLDER, "program_001.json")

    with open(path, "r") as f:
        return json.load(f)


def load_dot_files():
    dot_files = glob.glob(os.path.join(DATA_FOLDER, "*.dot"))
    graphs = {}

    for file in dot_files:
        name = os.path.basename(file)

        with open(file, "r") as f:
            graphs[name] = f.read()

    return graphs


def load_asm():
    path = os.path.join(DATA_FOLDER, "program_001_O0_asm.txt")

    with open(path, "r") as f:
        return f.read()


def build_representation():
    data = load_json()
    dot_graphs = load_dot_files()
    asm = load_asm()

    text = []

    text.append("===== PROGRAM REPRESENTATION =====\n")

    text.append(f"Program: {data['Program']}")
    text.append(f"Function Count: {data['Function Count']}\n")

    text.append("===== FUNCTION STRUCTURE =====")

    for func in data["Functions"]:
        name = func["Function Boundaries"]["Name"]
        entry = func["Function Boundaries"]["Entry Point"]
        size = func["Function Boundaries"]["Function Size"]

        instr = func["Structural Features"]["Instruction Count"]
        bb = func["Structural Features"]["Basic Block Count"]

        complexity = func["Control Flow"]["Cyclomatic Complexity"]

        text.append(f"\nFunction: {name}")
        text.append(f"Entry Point: {entry}")
        text.append(f"Function Size: {size}")
        text.append(f"Instruction Count: {instr}")
        text.append(f"Basic Block Count: {bb}")
        text.append(f"Cyclomatic Complexity: {complexity}")

    text.append("\n===== CONTROL FLOW GRAPHS =====")

    for name, graph in dot_graphs.items():
        text.append(f"\nCFG File: {name}")
        text.append(graph)

    text.append("\n===== ASSEMBLY (First 200 lines) =====")

    asm_lines = asm.splitlines()[:200]

    for line in asm_lines:
        text.append(line)

    return "\n".join(text)


def save_representation(text):
    output_path = os.path.join(DATA_FOLDER, "program_001_representation.txt")

    with open(output_path, "w") as f:
        f.write(text)

    print("Representation saved at:", output_path)


if __name__ == "__main__":
    representation = build_representation()
    save_representation(representation)