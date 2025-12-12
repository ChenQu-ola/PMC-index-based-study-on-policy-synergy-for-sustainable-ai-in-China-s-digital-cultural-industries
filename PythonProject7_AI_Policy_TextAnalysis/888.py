# 导入绘图、数学和数据处理的相关库
import plotly.graph_objects as go  # Plotly 用于绘制交互式图形
import numpy as np  # 数组处理库
import pandas as pd  # 数据框处理库
from scipy.interpolate import make_interp_spline  # 用于平滑曲线插值

# 定义政策名称列表
policies = ["P1", "P2", "P3", "P4", "P5"]

# 定义一级指标名称列表
indicators = ["X1", "X2", "X3", "X4", "X5", "X6", "X7", "X8", "X9"]

# 构造每个政策在各指标下的得分数据，按字典形式组织
data = {
    "P1": [1, 3, 1, 2, 1, 0, 1, 2, 3],
    "P2": [1, 2, 0, 2, 0, 1, 1, 1, 3],
    "P3": [0, 1, 1, 2, 2, 0, 1, 1, 0],
    "P4": [1, 1, 2, 3, 3, 0, 1, 1, 1],
    "P5": [3, 3, 2, 3, 2, 1, 3, 3, 3]
}

# 将数据转换为 Pandas 的 DataFrame，指标为行，政策为列
df = pd.DataFrame(data, index=indicators)

# 初始化一个 3D 图对象
fig = go.Figure()

# 遍历每一个政策，绘制其切片图
for i, policy in enumerate(policies):
    y = np.arange(len(indicators))  # y轴为指标索引（0~8）
    z = df[policy].values  # z轴为该政策在各指标下的得分
    x = np.full_like(y, i)  # x轴为当前政策索引（重复的整数）

    # 对 y 和 z 做三次样条插值，让曲线更平滑
    y_smooth = np.linspace(y.min(), y.max(), 100)  # y轴平滑采样点（更多、更细）
    spline = make_interp_spline(y, z, k=3)  # 拟合三次样条函数
    z_smooth = spline(y_smooth)  # 得到平滑后的 z 值
    x_smooth = np.full_like(y_smooth, i)  # 保持 x 不变

    # 构造一个二维 surface 表面：x（政策）、y（指标）、z（得分）
    X, Y = np.meshgrid([i - 0.2, i + 0.2], y_smooth)  # 为每个政策构造左右偏移的小平面
    Z = np.tile(z_smooth, (2, 1)).T  # 把 z_smooth 扩展成两列，形状匹配 X、Y

    # 添加一个表面图到 figure 中
    fig.add_trace(go.Surface(
        x=X, y=Y, z=Z,  # 三个轴的数据
        colorscale='Rainbow',  # 色带类型
        cmin=0, cmax=3,  # z 值范围，用于控制颜色映射
        showscale=False,  # 不显示颜色刻度条
        opacity=0.85,  # 透明度
        name=policy  # 图例名称
    ))

# 设置整体图形的布局样式
fig.update_layout(
    title='P1-P5人工智能政策X1-X9一级指标对比切片图',  # 图形标题
    scene=dict(
        xaxis=dict(title="政策", tickvals=list(range(len(policies))), ticktext=policies),  # x轴显示政策名
        yaxis=dict(title="一级指标", tickvals=list(range(len(indicators))), ticktext=indicators),  # y轴显示指标名
        zaxis=dict(title="指标得分", range=[-1, 4], dtick=0.5)  # z轴显示得分
    ),
    margin=dict(l=0, r=0, b=0, t=50)  # 设置图形边缘空白
)

# 显示图形（在浏览器中打开交互式图）
fig.show()
fig.write_html("five_policy_slice__plot.html")  # 保存为网页文件
