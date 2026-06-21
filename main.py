import numpy as np
import matplotlib.pyplot as plt
from channel import rayleigh_channel, rician_channel

h1 = rayleigh_channel(10000)
h2 = rician_channel(10000)

plt.hist(np.abs(h1), bins=50, alpha=0.5, label="Rayleigh")
plt.hist(np.abs(h2), bins=50, alpha=0.5, label="Rician")

plt.legend()
plt.title("Fading Channel Distribution")
plt.show()