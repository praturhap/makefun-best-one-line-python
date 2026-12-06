import os

ENTRY = 'print(*(" ".join(" *"[k&i==i]for i in range(k+1)).center(63)for k in range(32)),sep="\\n")'

d = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(d, exist_ok=True)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
