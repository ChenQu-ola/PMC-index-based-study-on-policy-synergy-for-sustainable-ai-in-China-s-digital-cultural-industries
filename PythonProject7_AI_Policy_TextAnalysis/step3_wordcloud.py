import jieba
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# === 1. 读取文本文件 ===
with open("all_ai_policy_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

# === 2. 加载停用词 ===
with open("cn_stopwords.txt", "r", encoding="utf-8") as f:
    stopwords = set(line.strip() for line in f)
custom_stopwords = {"通用", "系统", "人员", "行业", "推动"}
stopwords.update(custom_stopwords)

# === 3. 中文分词、过滤停用词和长度短词 ===
words = jieba.cut(text)
filtered_words = [word for word in words if word not in stopwords and len(word) > 1]

# === 4. 拼接为字符串 ===
filtered_text = " ".join(filtered_words)
# 设置字体，解决中文显示和负号显示问题
plt.rcParams['font.sans-serif'] = ['SimSun']  # 宋体
plt.rcParams['axes.unicode_minus'] = False   # 负号正常显示

# === 5. 创建词云对象并生成图像 ===
font_path = "C:/Windows/Fonts/simsun.ttc"  # 适配中文
wc = WordCloud(
    font_path=font_path,
    background_color="white",
    width=800,
    height=400,
    max_words=100,
    colormap="viridis"  # 渐变色方案，可替换
)

wc.generate(filtered_text)

# === 6. 保存和展示词云图 ===
wc.to_file("wordcloud_ai_policy.png")
plt.figure(figsize=(10, 5))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.title("人工智能政策文本词云图", fontsize=16)
plt.tight_layout()
plt.show()
