import math
import matplotlib.pyplot as plt
import numpy as np
def f(x):
    return np.log(x + 6.1) - 2 * np.sin(x - 1.4)
x = np.linspace(-4.0, -2.0, 500)
y = f(x)
plt.figure(figsize=(8, 5))
plt.plot(x, y, label="f(x)", color="blue", linewidth=2)
plt.axhline(0, color="black", linestyle="--", linewidth=0.8)
plt.axvline(-2.7154, color="red", linestyle=":", label="Корень ~ -2.7154")
plt.grid(True)
plt.legend()
plt.savefig("lab1_plot.png", dpi=300)