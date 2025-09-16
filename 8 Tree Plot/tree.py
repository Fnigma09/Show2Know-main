import matplotlib.pyplot as plt
import squarify
import pandas as pd

# 创建数据
df = pd.DataFrame({'nb_people': [8, 3, 4, 2], 'group': ["group A", "group B", "group C", "group D"]})

# 绘图显示
squarify.plot(sizes=df['nb_people'], label=df['group'], alpha=.8 )
plt.axis('off')
plt.show()

# 树形图是一种将层级(嵌套)数据可视化的方法,它使用嵌套的矩形来表示数据的层次结构。
# 每个矩形的大小与其代表的数据值成正比。

# 树形图最早由 Ben Shneiderman 在1990年代初期提出,目的是为了有效地展示硬盘空间使用情况。
# 从那时起,它已经成为数据可视化领域中一种广泛使用的技术,特别适合展示具有层次结构的大型数据集。