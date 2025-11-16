import matplotlib.pyplot as plt

categories = ['Карие', 'Голубые', 'Зеленые', 'Остальные']
preferences = [79, 8, 2, 11]

colors = ['#964B00', '#66b3ff', '#99ff99', '#808080']

fig, ax = plt.subplots(figsize=(10, 8))

ax.pie(preferences,labels=categories, colors=colors)

ax.set_title('Цвет глаз населения земли',
             fontsize=14, fontweight='bold', pad=20)

plt.show()