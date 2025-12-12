import os
import string
import networkx as nx
import matplotlib.pyplot as plt
from docx import Document
from collections import Counter
from itertools import combinations
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk

# 下载英文停用词和分词器
nltk.download('punkt')
nltk.download('stopwords')

# 设置字体（避免乱码）
plt.rcParams['font.sans-serif'] = ['Arial']
plt.rcParams['axes.unicode_minus'] = False

# 加载英文停用词
stop_words = set(stopwords.words('english'))

# 分词 + 文本清洗
def tokenize_english(documents):
    all_tokens = []
    for text in documents:
        # 小写化 + 去标点
        text = text.lower().translate(str.maketrans('', '', string.punctuation))
        # 分词
        tokens = word_tokenize(text)
        # 去停用词和空白
        tokens = [w for w in tokens if w.isalpha() and w not in stop_words]
        all_tokens.append(tokens)
    return all_tokens

# 共现关系构建
def build_cooccurrence(words_list, window_size=2):
    cooccurrence = Counter()
    for words in words_list:
        for i in range(len(words) - window_size + 1):
            window = words[i:i + window_size]
            for pair in combinations(set(window), 2):
                cooccurrence[tuple(sorted(pair))] += 1
    return cooccurrence

# 绘制语义网络图谱
def draw_network(cooccurrence, top_k=50):
    G = nx.Graph()
    for (w1, w2), freq in cooccurrence.most_common(top_k):
        G.add_edge(w1, w2, weight=freq)

    pos = nx.spring_layout(G, k=1.2, iterations=100)
    plt.figure(figsize=(14, 10))
    nx.draw_networkx_nodes(G, pos, node_size=600, node_color='skyblue')
    nx.draw_networkx_edges(G, pos, width=[max(d['weight'] * 0.03, 0.5) for u, v, d in G.edges(data=True)])
    nx.draw_networkx_labels(G, pos, font_size=10)
    plt.title('Semantic Network Graph (English Keyword Co-occurrence)', fontsize=16)
    plt.axis('off')
    plt.show()

# 主程序
def main():
    data_path = r'C:\Users\chenqu\OneDrive - The University of Melbourne\Desktop\DISEA2\answers_english'

    # 读取 Word 文档
    documents = []
    for filename in os.listdir(data_path):
        if filename.endswith('.docx'):
            path = os.path.join(data_path, filename)
            doc = Document(path)
            full_text = "\n".join([p.text for p in doc.paragraphs])
            documents.append(full_text)

    print(f"Loaded {len(documents)} documents.")

    # 文本清洗与分词
    tokenized_texts = tokenize_english(documents)

    # 构建共现矩阵
    co_matrix = build_cooccurrence(tokenized_texts, window_size=3)

    # 可视化图谱
    draw_network(co_matrix, top_k=400)

if __name__ == '__main__':
    main()
