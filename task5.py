import matplotlib.pyplot as plt

categories = ['A', 'B', 'C', 'D']
values = [25, 40, 30, 35]

plt.figure(figsize=(10, 6))
plt.barh(categories, values)

plt.title('Horizontal diagram',fontsize=14, fontweight='bold')
plt.xlabel('x',fontsize=12)
plt.ylabel('y',fontsize=12)
plt.grid(axis='x')


plt.tight_layout()
plt.show()