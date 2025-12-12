import os
import jieba
import networkx as nx
import matplotlib.pyplot as plt
from docx import Document
from collections import Counter
from itertools import combinations

# 设置字体（避免中文乱码）
plt.rcParams['font.sans-serif'] = ['Simsun']
plt.rcParams['axes.unicode_minus'] = False

# 停用词表
def load_stopwords(file_path='cn_stopwords.txt'):
    with open(file_path, 'r', encoding='utf-8') as f:
        return set([line.strip() for line in f if line.strip()])

# 分词 + 去停用词
def tokenize(documents, stopwords):
    all_words = []
    for text in documents:
        words = [w for w in jieba.lcut(text) if w.strip() and w not in stopwords]
        all_words.append(words)
    return all_words

# 共现矩阵构建
def build_cooccurrence(words_list, window_size=2):
    cooccurrence = Counter()
    for words in words_list:
        for i in range(len(words) - window_size + 1):
            window = words[i:i+window_size]
            for pair in combinations(set(window), 2):
                cooccurrence[tuple(sorted(pair))] += 1
    return cooccurrence

# 可视化网络图谱
def draw_network(cooccurrence, top_k=50):
    G = nx.Graph()
    for (w1, w2), freq in cooccurrence.most_common(top_k):
        G.add_edge(w1, w2, weight=freq)

    pos = nx.spring_layout(G,  k=1.5, iterations=100)
    plt.figure(figsize=(12, 9))
    nx.draw_networkx_nodes(G, pos, node_size=500, node_color='lightblue')
    nx.draw_networkx_edges(G, pos, width=[max(d['weight'] * 0.03, 0.5) for u, v, d in G.edges(data=True)])
    nx.draw_networkx_labels(G, pos, font_size=12)
    plt.title('语义网络图谱（关键词共现）')
    plt.axis('off')
    plt.show()

# 主程序
def main():
    # data_path = r'C:\Users\chenqu\OneDrive - The University of Melbourne\Desktop\DISEA2\answers'
    data_path = r'C:\Users\chenqu\OneDrive - The University of Melbourne\Desktop\DISEA2\answers_english'
    stopwords = load_stopwords()

    # 读取 Word 文档
    documents = []
    for filename in os.listdir(data_path):
        if filename.endswith('.docx'):
            path = os.path.join(data_path, filename)
            doc = Document(path)
            full_text = "\n".join([p.text for p in doc.paragraphs])
            documents.append(full_text)

    print(f"读取 {len(documents)} 份文档")

    # 分词去停用词
    texts = tokenize(documents, stopwords)

    # 计算共现关系
    co_matrix = build_cooccurrence(texts, window_size=3)

    # 可视化网络图谱
    draw_network(co_matrix, top_k=400)

if __name__ == '__main__':
    main()
