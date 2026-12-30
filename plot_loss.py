import re, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

log, freq, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
text = open(log, errors="ignore").read()
loss = [float(x) for x in re.findall(r"step:\S+.*?\bloss:([\d.]+)", text)]
steps = [freq * (i + 1) for i in range(len(loss))]
with open(out + ".csv", "w") as f:
    f.write("step,loss\n" + "".join(f"{s},{l}\n" for s, l in zip(steps, loss)))
plt.figure(figsize=(7, 4))
plt.plot(steps, loss)
plt.yscale("log")
plt.xlabel("Training step")
plt.ylabel("Training loss (log scale)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(out + ".png", dpi=200)
print(len(loss), "points, last loss", loss[-1])
