import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0, 2 * np.pi, 2000)
k = 4  # petal parameter (k odd -> k petals, k even -> 2k petals)
r = np.cos(k * theta)

fig, ax = plt.subplots(subplot_kw={"projection": "polar"}, figsize=(6, 6))
ax.plot(theta, r, color="crimson", linewidth=2)
ax.fill(theta, r, color="crimson", alpha=0.3)

ax.set_facecolor("black")
fig.patch.set_facecolor("black")
ax.set_xticks([])
ax.set_yticks([])
ax.spines["polar"].set_visible(False)
ax.set_title("My Rose", color="white", fontsize=14, pad=20)

plt.tight_layout()
plt.savefig("rose.png", dpi=200, facecolor=fig.get_facecolor())
print("Saved rose.png")
