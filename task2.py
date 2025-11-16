import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 20)
y1 = np.random.normal(2, 0.5, 20)
y2 = np.random.normal(5, 0.5, 20)
y3 = np.random.normal(8, 0.5, 20)

fig, ax1 = plt.subplots(figsize=(10, 6))
ax2 = ax1.twinx()
ax3 = ax1.twinx()

ax1.scatter(x, y1, color='r', label='y1', marker='*')
ax2.scatter(x, y2, color='g', label='y2', marker='o')
ax3.scatter(x, y3, color='b', label='y3', marker='^')

ax1.set_ylabel('y1', color='r')
ax2.set_ylabel('y2', color='g')
ax3.set_ylabel('y3', color='b')

ax1.tick_params(axis='y', labelcolor='r')
ax2.tick_params(axis='y', labelcolor='g')
ax3.tick_params(axis='y', labelcolor='b')

ax1.set_title('Task2')
ax1.set_xlabel('x')
ax1.grid(True)

ax1.legend(loc='upper left')
ax2.legend(loc='upper right')
ax3.legend(loc='center right')

plt.tight_layout()
plt.show()
print(")")