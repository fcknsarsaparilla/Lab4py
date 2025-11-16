import matplotlib.pyplot as plt
import numpy as np

data = np.random.rand(10, 10)

plt.figure(figsize=(10, 8))

im = plt.imshow(data, cmap='viridis', interpolation='nearest')


plt.title('Тепловая карта 10x10 случайных чисел', fontsize=14, pad=20)
plt.xticks(range(10))
plt.yticks(range(10))

plt.colorbar()
plt.show()