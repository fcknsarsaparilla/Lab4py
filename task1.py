import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 5, 100)
y1 = np.cos(x) + np.cos(3*x) + np.sin(3*x)
y2 = 2 * np.sqrt(2) * np.cos(x) * np.sin(np.pi/4 + 2*x)

fig, ax1 = plt.subplots(figsize=(10,6))
ax2 = ax1.twinx()
ax1.plot(x, y1, 'b-', linewidth=2, label='cos(x) + cos(3*x) + sin(3*x)')
ax2.plot(x, y2, 'g--', linewidth=2.5, label='2*sqrt(2) * cos(x) * sin(pi/4 + 2*x)')
plt.title('Task1')
ax1.set_ylabel('y1')
ax1.set_xlabel('x')
ax2.set_ylabel('y2')
plt.grid(True)
ax1.legend(loc='upper left')
ax2.legend(loc='upper right')
plt.show()
print(")")