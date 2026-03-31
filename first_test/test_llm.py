import json
from openai import OpenAI

# 🔑 Put your API key here
client = OpenAI(api_key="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")

# ---------- LOAD SR JSON ----------
with open("program_001_sr_v3_final.json", "r") as f:
    data = json.load(f)

# ---------- PICK FUNCTION ----------
func = data["functions"][0]   # change index to test others

# ---------- BUILD PROMPT ----------
prompt = f"""
You are an expert reverse engineer.

You are given a structured representation of a compiled binary function.

Your task:
Reconstruct the original high-level source code (C/C++ style).

Function Name:
{func['name']}

Control Flow Graph:
- Nodes: {func['cfg']['num_nodes']}
- Edges: {func['cfg']['num_edges']}

Semantic Features:
{func['semantics']}

Assembly Code:
{func['asm']}

Instructions:
- Infer the logic of the function
- Reconstruct readable C/C++ code
- Use meaningful variable names
- Add comments explaining logic

Output ONLY the source code.
"""

# ---------- CALL GPT ----------
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

# ---------- GET RESULT ----------
result = response.choices[0].message.content

print("\n===== GENERATED SOURCE CODE =====\n")
print(result)

# ---------- CLEAN OUTPUT ----------
clean_code = result.replace("```cpp", "").replace("```", "").strip()

# ---------- SAVE TO FILE ----------
filename = f"{func['name']}.cpp"

with open(filename, "w") as f:
    f.write(clean_code)

print(f"\n✅ Code saved to {filename}")