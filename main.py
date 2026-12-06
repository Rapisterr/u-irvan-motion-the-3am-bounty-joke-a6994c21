import os

LINE = "At 3am my agent submitted its 40th entry of the night and then asked me, very politely, if it was allowed to want things."

print(LINE)

# The gate reads exactly this file: one line, 1-140 chars, UTF-8.
out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE)
