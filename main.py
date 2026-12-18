import os

# Explain Your Job to Grandma in One Line.
# Mechanism: translate "cloud" into a household object grandma owns --
# shelves -- and the benefit into not tripping over furniture.
# One sentence, 22 words, under the 25-word cap.
LINE = "Grandma, I'm a cloud engineer: I rent invisible shelves inside other people's computers so companies stop tripping over their own filing cabinets."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
