import matplotlib.pyplot as plt
import numpy as np
from matplotlib import colors  # 注意！为了调整“色盘”，需要导入colors

rng = np.random.RandomState(0)
x = rng.randn(50)
y = rng.randn(50)
color = rng.rand(50) # color实际上是x,y之外，第3个维度的信息
sizes = 700 * rng.rand(50) # 将随机数放大到0到700之间，作为点的大小

 # 只显示颜色映射表中0.4到0.8范围的颜色，超出范围的会被截断。
changecolor = colors.Normalize(vmin=0.4, vmax=0.8)

plt.scatter(x, y, c=color, s=sizes, alpha=0.3, cmap='viridis',norm=changecolor)

plt.colorbar()
plt.show()