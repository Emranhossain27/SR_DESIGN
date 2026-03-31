import json
from google import genai

# 🔑 API key
client = genai.Client(api_key="AIzaSyDmtnSYewYChPCQSNwxk1yaiId2w2DBt0I")

# ---------- LOAD JSON ----------
with open("program_001_sr_v3_final.json", "r") as f:
    data = json.load(f)

func = data["functions"][0]

# ---------- PROMPT ----------
prompt = f"""
You are an expert reverse engineer.

Reconstruct the original C++ source code.

Function Name:
{func['name']}

CFG:
Nodes: {func['cfg']['num_nodes']}
Edges: {func['cfg']['num_edges']}

Semantics:
{func['semantics']}

Assembly:
{func['asm']}

Output ONLY C++ code.
"""

# ---------- CALL GEMINI (NEW API) ----------
response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents=prompt,
)

result = response.text

print("\n===== GEMINI OUTPUT =====\n")
print(result)

# ---------- CLEAN ----------
clean_code = result.replace("```cpp", "").replace("```", "").strip()

filename = f"{func['name']}_gemini.cpp"

with open(filename, "w") as f:
    f.write(clean_code)

print(f"\n✅ Saved to {filename}")