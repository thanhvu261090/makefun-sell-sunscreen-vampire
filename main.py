import os

# One-liner entry: sells SPF 5000 sunscreen to a vampire by flipping the
# vampire's worst fear (bursting into smoke in daylight) into a beach day.
LINE = "SPF 5000: finally, a sunscreen strong enough to let a vampire get a tan instead of turning into a small, embarrassed puff of smoke."

assert 1 <= len(LINE) <= 199, len(LINE)
assert "\n" not in LINE

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
