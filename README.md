[![Competition](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/praturhap/makefun-best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/praturhap/makefun-best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

Entry for the [make.fun bounty](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875): one line of Python that does something surprising, clever, and genuinely useful.

`main.py` writes the entry — a single 89-character line — to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

```python
print(*(" ".join(" *"[k&i==i]for i in range(k+1)).center(63)for k in range(32)),sep="\n")
```

Run as written, it prints a 32-row Sierpinski triangle. The trick is Lucas' theorem: the binomial coefficient C(k, i) is odd exactly when `k & i == i`, so no binomial coefficients are ever computed — a fractal from a single bitwise test.
