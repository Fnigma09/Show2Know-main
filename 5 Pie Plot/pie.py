import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = 'SimHei'  # 设置中文显示
plt.figure(figsize=(6, 6))  # 将画布设定为正方形，则绘制的饼图是正圆
label = ['第一', '第二', '第三']  # 定义饼图的标签，标签是列表
explode = [0.01, 0.2, 0.01]  # 设定各项距离圆心n个半径(就是爆炸出来的程度)
# plt.pie(values[-1,3:6],explode=explode,labels=label,autopct='%1.1f%%')#绘制饼图

values = [4, 7, 9]
plt.pie(values, explode=explode, labels=label, autopct='%1.1f%%')  # 绘制饼图
plt.title('2018年饼图')
plt.savefig('./2018年饼图')
plt.show()

# 各参数详解：
# values
# 传入一个数组，表示各部分的数值（如销量、数量等）。饼图会自动计算每个数值占总和的比例（例如 [35,25,25,15] 总和为 100，各部分占比就是 35%、25%、25%、15%）。
# explode=explode
# 控制是否让某部分 “突出” 显示（像被从饼图中 “掰出来” 一样）。
# explode 是一个与 values 长度相同的数组，每个元素表示对应部分的突出距离（0 表示不突出，数值越大突出越明显）。
# 示例中 explode=[0.1,0,0,0] 表示让第一部分（苹果）轻微突出。
# labels=label
# 为饼图的每个部分添加文字标签（如示例中的水果名称），标签位置会自动对应到各部分旁边。
# autopct='%1.1f%%'
# 自动在饼图上显示各部分的百分比：
# %1.1f%% 是格式化字符串，表示 “保留 1 位小数的百分比”（例如 35.0%）。
# 若不需要百分比，可省略此参数。
