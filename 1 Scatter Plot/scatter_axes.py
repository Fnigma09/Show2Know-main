import matplotlib.pyplot as plt
import numpy as np

# Fixing random state for reproducibility
np.random.seed(19680801)

# 当子图的行数和列数都小于 10 时，可以将 plt.subplot(行数, 列数, 序号) 简写为 plt.subplot(行数列数序号)。
# plt.subplot(211) 等价于 plt.subplot(2, 1, 1)
plt.subplot(211)
# 注意，random.random()和random.rand()作用一样，区别是对random()传入的参数是元组的形式，要套一层括号
plt.imshow(np.random.random((100, 100)))
plt.subplot(212)
plt.imshow(np.random.random((100, 100)))

# 调整子图间距，设置底部、右侧和顶部的边距
plt.subplots_adjust(bottom=0.1, right=0.8, top=0.9)
# 在图的右侧新建一个用于 colorbar 的轴，参数依次为(left, bottom, width, height)
cax = plt.axes((0.85, 0.1, 0.075, 0.8))
# 添加 colorbar，并指定其所在的轴
plt.colorbar(cax=cax)

# 这段代码主要用于精细调整 Matplotlib 图形的布局，特别是针对子图间距和颜色条（colorbar）的位置进行定制。以下是详细解释：
# 1. plt.subplots_adjust(bottom=0.1, right=0.8, top=0.9)
# 这是调整子图布局的核心函数，用于设置图形边缘与子图之间的留白距离，参数含义：

# bottom=0.1：图形底部边缘到子图的距离（占图形高度的 10%）
# right=0.8：子图到图形右侧边缘的距离（预留 20% 空间给右侧的 colorbar）
# top=0.9：图形顶部边缘到子图的距离（占图形高度的 10%）

# 其他常用参数还包括left（左侧边距）和wspace/hspace（子图之间的水平 / 垂直间距）。
# 2. cax = plt.axes((0.85, 0.1, 0.075, 0.8))
# 创建一个新的坐标轴（axes）用于放置 colorbar，参数是一个四元组(left, bottom, width, height)，以图形宽度和高度的相对比例表示：

# 0.85：新坐标轴左侧距离图形左侧边缘的距离（占图形宽度的 85%）
# 0.1：新坐标轴底部距离图形底部边缘的距离（占图形高度的 10%）
# 0.075：新坐标轴的宽度（占图形宽度的 7.5%）
# 0.8：新坐标轴的高度（占图形高度的 80%）

# 这样就在图形右侧预留区域创建了一个与子图高度匹配的细长坐标轴。
# 3. plt.colorbar(cax=cax)
# 将颜色条绑定到新建的坐标轴上：

# cax=cax：指定 colorbar 使用前面创建的cax坐标轴，而不是默认的子图区域

# 这三步配合使用的典型场景是：当默认的 colorbar 位置会遮挡子图或破坏布局时，手动调整位置使其更合理。

plt.show()