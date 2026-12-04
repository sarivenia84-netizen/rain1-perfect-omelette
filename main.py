ENTRY_LINE = "3 eggs+salt, 15g butter, 40g gruyere, chives. Beat. Butter med-low. Pour, stir 45s, rest 45s, fold at wet top. Vary: feta-spinach, ham-peas. Tips: low heat, fresh eggs, no browning."

def write_entry():
    import os
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    stripped = ENTRY_LINE.strip()
    assert len(stripped) <= 200, f"ENTRY_LINE exceeds 200 chars: {len(stripped)}"
    with open(output_path, "w") as f:
        f.write(stripped)
    result = stripped
    print(result)
    print(len(result))

if __name__ == "__main__":
    write_entry()