import json
from groq import Groq

# 🔑 STEP 1: PUT YOUR API KEY HERE (ONLY THIS LINE YOU CHANGE)
client = Groq(api_key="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")

# ---------- STEP 2: LOAD JSON ----------
with open("program_001_sr_v3_final.json", "r") as f:
    data = json.load(f)

# ---------- STEP 3: PICK FUNCTION ----------
func = data["functions"][0]

# ---------- STEP 4: GET DATA ----------
func_name = func["name"]
cfg_nodes = func["cfg"]["num_nodes"]
cfg_edges = func["cfg"]["num_edges"]
semantics = func["semantics"]
asm_code = func["asm"][:2000]   # limit size

# ---------- STEP 5: BUILD PROMPT ----------
prompt = f"""
You are an expert reverse engineer.

Reconstruct clean C/C++ code from this:

Function Name: {func_name}

CFG:
Nodes: {cfg_nodes}
Edges: {cfg_edges}

Semantics:
{semantics}

Assembly:
{asm_code}

Rules:
- Output ONLY C/C++ code
- Use meaningful variable names
- Add comments
"""

# ---------- STEP 6: CALL GROQ ----------
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": prompt}
    ],
    temperature=0.2
)

# ---------- STEP 7: GET RESULT ----------
result = response.choices[0].message.content

print("\n===== GENERATED CODE =====\n")
print(result)

# ---------- STEP 8: CLEAN ----------
clean_code = result.replace("```cpp", "").replace("```", "").strip()

# ---------- STEP 9: SAVE ----------
filename = f"{func_name}_groq.cpp"

with open(filename, "w") as f:
    f.write(clean_code)

print(f"\n✅ Saved to {filename}")