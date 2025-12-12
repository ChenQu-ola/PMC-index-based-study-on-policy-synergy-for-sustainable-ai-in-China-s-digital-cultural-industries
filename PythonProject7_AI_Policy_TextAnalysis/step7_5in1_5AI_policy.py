import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

scores = {
    'P1': [1, 3, 1, 2, 1, 0, 1, 2, 3],
    'P2': [1, 2, 0, 2, 0, 1, 1, 1, 3],
    'P3': [0, 1, 1, 2, 2, 0, 1, 1, 0],
    'P4': [1, 1, 2, 3, 3, 0, 1, 1, 1],
    'P5': [3, 3, 2, 3, 2, 1, 3, 3, 3]
}

def to_3x3(arr):
    return np.array(arr).reshape((3, 3))

colorscale = [
    [0.0, 'rgb(255,255,178)'],
    [1/6, 'rgb(254,204,92)'],
    [2/6, 'rgb(253,141,60)'],
    [3/6, 'rgb(252,78,42)'],
    [4/6, 'rgb(227,26,28)'],
    [5/6, 'rgb(177,0,38)'],
    [1.0, 'rgb(128,0,38)']
]

bounds_min = 0
bounds_max = 3

x = np.arange(3)
y = np.arange(3)
x, y = np.meshgrid(x, y)

# 创建1行5列的子图，每个子图都是3D类型
fig = make_subplots(
    rows=1, cols=5,
    specs=[[{'type': 'surface'}]*5],
    subplot_titles=list(scores.keys())
)

for i, (policy, vals) in enumerate(scores.items(), start=1):
    z = to_3x3(vals)
    z_norm = (z - bounds_min) / (bounds_max - bounds_min)

    surface = go.Surface(
        z=z,
        x=x,
        y=y,
        surfacecolor=z_norm,
        colorscale=colorscale,
        cmin=0,
        cmax=1,
        showscale=False,
        opacity=0.9,
    )
    fig.add_trace(surface, row=1, col=i)

# 更新整体布局大小和标题等
fig.update_layout(
    title_text="人工智能政策的PMC曲面图比较分析",
    title_x=0.5,
    width=2000,  # 宽一点，五个图排开
    height=600,
    scene=dict(
        xaxis=dict(showticklabels=False, showgrid=True),
        yaxis=dict(showticklabels=False, showgrid=True),
        zaxis=dict(title='得分', range=[0, 3])
    )
)

# 隐藏所有子图的坐标轴刻度（可根据需求调整）
for i in range(1,6):
    fig.update_scenes(
        dict(
            xaxis=dict(showticklabels=False, title='X1-X9一级指标'),
            yaxis=dict(showticklabels=False, title='X1-X9一级指标'),
            zaxis=dict(range=[0, 3], title='得分')
        ),
        row=1, col=i
    )

# 保存为HTML网页
fig.write_html("five_policies_surfaces_side_by_side.html")

fig.show()
