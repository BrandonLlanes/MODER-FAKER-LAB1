import matplotlib.pyplot as plt

categories = ['Barcelona', 'Real Madrid', 'Villareal', 'Elche', 'Atletico Madrid']
values = [19, 18, 16, 13, 12]

colors = ['green', 'blue', 'blue', 'blue', 'orange']

plt.bar(categories, values, color=colors)

plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Colored Bar Graph')
plt.show()