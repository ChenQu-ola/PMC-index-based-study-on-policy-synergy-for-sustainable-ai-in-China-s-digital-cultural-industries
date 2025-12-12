import jieba
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import matplotlib.cm as cm
import numpy as np

# 读取文本
with open("all_ai_policy_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

# 加载停用词
with open("cn_stopwords.txt", "r", encoding="utf-8") as f:
    stopwords = set(line.strip() for line in f)
# 添加自定义停用词
custom_stopwords = {"通用", "系统", "人员", "行业","领域","开展","标准","建设","产品","相关","能力"}
stopwords.update(custom_stopwords)

# 分词 + 去除停用词 + 去除单个字
words = jieba.cut(text)
filtered_words = [word for word in words if word not in stopwords and len(word) > 1]

# 统计词频
word_counts = Counter(filtered_words)
top_words = word_counts.most_common(60)

# 保存为 Excel 表格
df = pd.DataFrame(top_words, columns=["词语", "频次"])
df.to_excel("word_frequency_top60.xlsx", index=False)

print("✅ 词频统计完成，并已保存为 word_frequency_top60.xlsx")
# 设置字体，解决中文显示和负号显示问题
plt.rcParams['font.sans-serif'] = ['SimSun']  # 宋体
plt.rcParams['axes.unicode_minus'] = False   # 负号正常显示

# 可视化：渐变色柱状图
labels = [w[0] for w in top_words]
values = [w[1] for w in top_words]

# 生成 viridis 渐变色
colors = cm.viridis(np.linspace(0.2, 0.9, len(values)))  # 控制色带深浅区间

plt.figure(figsize=(12, 6))
bars = plt.bar(labels, values, color=colors)
plt.xticks(rotation=45)
plt.title("人工智能政策文本 Top 60 高频词")
plt.xlabel("词语")
plt.ylabel("频次")
plt.tight_layout()
plt.savefig("word_frequency_top30_chart.png", dpi=300)
plt.show()