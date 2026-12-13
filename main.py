import os
# One-star wallet Yelp review: impulse buy plus an unused gym subscription.
SENTENCE = "★☆☆☆☆ — Emptied at 2 a.m. for a 'limited-edition' phone case, then billed monthly for a gym he's visited less often than me. Would not be carried again."
assert 1 <= len(SENTENCE) <= 199
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
path = os.environ.get("MAKEFUN_OUTPUT_DIR", "output") + "/entry.txt"
f = open(path, "w", encoding="utf-8"); f.write(SENTENCE); f.close()
os.chmod(path, 0o644)
print(SENTENCE)
