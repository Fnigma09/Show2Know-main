
"""



变量说明（中文）:
    n_groups (int): x轴上显示的分组数量。
    means_men (tuple): 每组男性的平均分数。
    std_men (tuple): 每组男性分数的标准差，用于误差棒。
    means_women (tuple): 每组女性的平均分数。
    std_women (tuple): 每组女性分数的标准差，用于误差棒。
    fig (matplotlib.figure.Figure): 绘图的Figure对象。
    ax (matplotlib.axes.Axes): 绘图的Axes对象。
    index (numpy.ndarray): 分组的索引数组，用于在x轴上定位条形。
    bar_width (float): 每个条形的宽度。
    opacity (float): 条形的透明度（0为完全透明，1为完全不透明）。
    error_config (dict): 误差棒的配置，指定误差棒线条的颜色。
    rects1 (matplotlib.container.BarContainer): 男性分数的条形容器。
    rects2 (matplotlib.container.BarContainer): 女性分数的条形容器。
This script generates a grouped bar plot comparing the scores of men and women across five groups using matplotlib.

Variables:
    n_groups (int): Number of groups to display on the x-axis.
    means_men (tuple): Mean scores for men in each group.
    std_men (tuple): Standard deviations for men's scores in each group, used for error bars.
    means_women (tuple): Mean scores for women in each group.
    std_women (tuple): Standard deviations for women's scores in each group, used for error bars.
    fig (matplotlib.figure.Figure): The figure object for the plot.
    ax (matplotlib.axes.Axes): The axes object for the plot.
    index (numpy.ndarray): Array of indices for the groups, used to position the bars on the x-axis.
    bar_width (float): The width of each bar in the plot.
    opacity (float): The transparency level of the bars (0 is fully transparent, 1 is fully opaque).
    error_config (dict): Configuration for error bars, specifying the color of error bar lines.
    rects1 (matplotlib.container.BarContainer): The bar container for men's scores.
    rects2 (matplotlib.container.BarContainer): The bar container for women's scores.

Plot Details:
    - The x-axis represents different groups labeled 'A' through 'E'.
    - The y-axis represents the scores.
    - Each group contains two bars: one for men and one for women, with error bars indicating standard deviation.
    - The legend distinguishes between men's and women's scores.
    - The plot title and axis labels provide context for the data being visualized.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from collections import namedtuple

n_groups = 5

means_men = (20, 35, 30, 35, 27)
std_men = (2, 3, 4, 1, 2)

means_women = (25, 32, 34, 20, 25)
std_women = (3, 5, 2, 3, 3)

fig, ax = plt.subplots()

index = np.arange(n_groups)
bar_width = 0.35

opacity = 0.4
error_config = {'ecolor': '0.3'}

rects1 = ax.bar(index, means_men, bar_width,
                alpha=opacity, color='b',
                yerr=std_men, error_kw=error_config,
                label='Men')

rects2 = ax.bar(index + bar_width, means_women, bar_width,
                alpha=opacity, color='r',
                yerr=std_women, error_kw=error_config,
                label='Women')

ax.set_xlabel('Group')
ax.set_ylabel('Scores')
ax.set_title('Scores by group and gender')
ax.set_xticks(index + bar_width / 2)
ax.set_xticklabels(('A', 'B', 'C', 'D', 'E'))
ax.legend()

fig.tight_layout()
plt.show()