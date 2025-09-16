import numpy as np
"""
sns.kdeplot 函数用于绘制核密度估计（Kernel Density Estimation, KDE）曲线，用于展示数据的概率密度分布。
参数说明：
- data: 输入的数据，可以是DataFrame、Series或数组。在本例中，传入的是一个包含多组数据的DataFrame。
- fill: 是否填充曲线下方的区域，True 表示填充，增加可视化效果。
- palette: 调色板，用于设置多组数据的颜色方案。"husl" 是一种常用的色彩方案。
用法介绍：
sns.kdeplot 适用于可视化一维或多维数据的分布情况，常用于探索数据的分布特征和比较不同组之间的分布差异。通过设置 fill=True，可以实现类似 Joy Plot（山峦图）的效果，适合展示多组数据的分布重叠情况。
"""
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 生成随机数据
np.random.seed(0)
data1 = np.random.normal(0, 1, 1000)
data2 = np.random.normal(1, 1, 1000)
data3 = np.random.normal(2, 1, 1000)

# 创建数据框
df = pd.DataFrame({'Group 1': data1, 'Group 2': data2, 'Group 3': data3})

# 绘制Joy Plot
sns.set(style="whitegrid")
plt.figure(figsize=(8, 6))
sns.kdeplot(data=df, fill=True, palette="husl")
plt.xlabel("Value")
plt.ylabel("Density")
plt.title("Joy Plot of Random Data")
plt.show()
