import numpy as np
import plotly.graph_objects as go

# 5个政策对应的9个指标得分
scores = {
    'P1': [1, 3, 1, 2, 1, 0, 1, 2, 3],
    'P2': [1, 2, 0, 2, 0, 1, 1, 1, 3],
    'P3': [0, 1, 1, 2, 2, 0, 1, 1, 0],
    'P4': [1, 1, 2, 3, 3, 0, 1, 1, 1],
    'P5': [3, 3, 2, 3, 2, 1, 3, 3, 3]
}

# 把9个指标按3*3排布
def to_3x3(arr):
    return np.array(arr).reshape((3, 3))

# 分层颜色表（地质图风格）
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
bounds_max = 3  # 你数据最高分3

# 网格坐标
x = np.arange(3)
y = np.arange(3)
x, y = np.meshgrid(x, y)

fig = go.Figure()

for policy, vals in scores.items():
    z = to_3x3(vals)
    # 归一化z，用于颜色映射
    z_norm = (z - bounds_min) / (bounds_max - bounds_min)

    fig.add_trace(go.Surface(
        z=z,
        x=x,
        y=y,
        surfacecolor=z_norm,
        colorscale=colorscale,
        cmin=0,
        cmax=1,
        name=policy,
        showscale=False,
        opacity=0.9,
        visible=True if policy == 'P1' else False  # 初始只显示P1，下面加按钮切换
    ))
# 先定义标签列表
x_labels = ['X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'X7', 'X8', 'X9']

# 加交互按钮切换显示不同政策
buttons = []
for i, policy in enumerate(scores.keys()):
    visible = [False]*len(scores)
    visible[i] = True
    buttons.append(dict(
        label=policy,
        method="update",
        args=[{"visible": visible},
              {"title": f"政策PMC曲面图: {policy}"}]
    ))
for i in range(3):
    for j in range(3):
        idx = i * 3 + j
        fig.add_trace(go.Scatter3d(
            x=[x[i, j]],
            y=[y[i, j]],
            z=[0],  # 放到底面
            mode='text',
            text=[x_labels[idx]],
            textposition='bottom center',
            showlegend=False
        ))
# 先定义标签列表
x_labels = ['X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'X7', 'X8', 'X9']

for i in range(3):
    for j in range(3):
        idx = i * 3 + j
        fig.add_trace(go.Scatter3d(
            x=[x[i, j]],
            y=[y[i, j]],
            z=[0],  # 底面高度
            mode='text',
            text=[x_labels[idx]],
            textposition='bottom center',
            showlegend=False
        ))

fig.update_layout(
    width=800,
    height=600,
    title={
        'text': "政策PMC曲面图: P1",
        'y': 0.98,  # 越接近1越靠近顶部，默认0.9，调大点更贴顶
        'x': 0.5,  # 横向居中
        'xanchor': 'center',
        'yanchor': 'top',
        'font': {'size': 24}
    },
    scene=dict(
        xaxis=dict(
            title='X1-X9一级指标',
            showticklabels=False,
            showgrid=True,
            zeroline=True
        ),
        yaxis=dict(
            title='X1-X9一级指标',
            showticklabels=False,
            showgrid=True,
            zeroline=True
        ),
        zaxis=dict(
            title='得分',
            range=[0, 3]
        )
    ),
    updatemenus=[dict(
        type="dropdown",
        showactive=True,
        buttons=buttons,
        x=0.1,
        y=1.15
    )]
)


fig.show()
#加一张五个图合并成一张图
from plotly.subplots import make_subplots

# 创建一个包含5个子图的布局（1行5列）
fig_all = make_subplots(
    rows=1, cols=5,
    specs=[[{'type': 'surface'}]*5],
    subplot_titles=[f"政策: {p}" for p in scores.keys()]
)

# 添加每个政策的PMC曲面图到对应子图中
for i, (policy, vals) in enumerate(scores.items()):
    z = to_3x3(vals)
    z_norm = (z - bounds_min) / (bounds_max - bounds_min)
    fig_all.add_trace(
        go.Surface(
            z=z,
            x=x,
            y=y,
            surfacecolor=z_norm,
            colorscale=colorscale,
            cmin=0,
            cmax=1,
            showscale=False,
            opacity=0.9
        ),
        row=1,
        col=i+1
    )

# 调整总体布局参数
fig_all.update_layout(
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

fig_all.show()
fig.write_html("five_policies_surface.html")


