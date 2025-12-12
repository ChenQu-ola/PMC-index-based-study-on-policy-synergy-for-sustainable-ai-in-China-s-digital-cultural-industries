
import jieba
import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd
from collections import Counter
from itertools import combinations

# 使用微软雅黑字体全局设置
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# === 1. 输入文本 ===
text = """
 本规范旨在将伦理道德融入人工智能全生命周期，促进公平、公正、和谐、安全，避免偏见、歧视、隐私和信息泄露等问题。 
　　 本规范适用于从事人工智能管理、研发、供应、使用等相关活动的自然人、法人和其他相关机构等。管理活动主要指人工智能相关的战略规划、政策法规和技术标准制定实施，资源配置以及监督审查等。研发活动主要指人工智能相关的科学研究、技术开发、产品研制等。供应活动主要指人工智能产品与服务相关的生产、运营、销售等。使用活动主要指人工智能产品与服务相关的采购、消费、操作等。
　　 人工智能各类活动应遵循以下基本伦理规范。增进人类福祉。坚持以人为本，遵循人类共同价值观，尊重人权和人类根本利益诉求，遵守国家或地区伦理道德。坚持公共利益优先，促进人机和谐友好，改善民生，增强获得感幸福感，推动经济、社会及生态可持续发展，共建人类命运共同体。促进公平公正。坚持普惠性和包容性，切实保护各相关主体合法权益，推动全社会公平共享人工智能带来的益处，促进社会公平正义和机会均等。在提供人工智能产品和服务时，应充分尊重和帮助弱势群体、特殊群体，并根据需要提供相应替代方案。保护隐私安全。充分尊重个人信息知情、同意等权利，依照合法、正当、必要和诚信原则处理个人信息，保障个人隐私与数据安全，不得损害个人合法数据权益，不得以窃取、篡改、泄露等方式非法收集利用个人信息，不得侵害个人隐私权。（四）确保可控可信。保障人类拥有充分自主决策权，有权选择是否接受人工智能提供的服务，有权随时退出与人工智能的交互，有权随时中止人工智能系统的运行，确保人工智能始终处于人类控制之下。（五）强化责任担当。坚持人类是最终责任主体，明确利益相关者的责任，全面增强责任意识，在人工智能全生命周期各环节自省自律，建立人工智能问责机制，不回避责任审查，不逃避应负责任。（六）提升伦理素养。积极学习和普及人工智能伦理知识，客观认识伦理问题，不低估不夸大伦理风险。主动开展或参与人工智能伦理问题讨论，深入推动人工智能伦理治理实践，提升应对能力。
　　 人工智能特定活动应遵守的伦理规范包括管理规范、研发规范、供应规范和使用规范。
 管理规范
　　 推动敏捷治理。尊重人工智能发展规律，充分认识人工智能的潜力与局限，持续优化治理机制和方式，在战略决策、制度建设、资源配置过程中，不脱离实际、不急功近利，有序推动人工智能健康和可持续发展。
　　 积极实践示范。遵守人工智能相关法规、政策和标准，主动将人工智能伦理道德融入管理全过程，率先成为人工智能伦理治理的实践者和推动者，及时总结推广人工智能治理经验，积极回应社会对人工智能的伦理关切。
　　 正确行权用权。明确人工智能相关管理活动的职责和权力边界，规范权力运行条件和程序。充分尊重并保障相关主体的隐私、自由、尊严、安全等权利及其他合法权益，禁止权力不当行使对自然人、法人和其他组织合法权益造成侵害。
　　 加强风险防范。增强底线思维和风险意识，加强人工智能发展的潜在风险研判，及时开展系统的风险监测和评估，建立有效的风险预警机制，提升人工智能伦理风险管控和处置能力。
　　 促进包容开放。充分重视人工智能各利益相关主体的权益与诉求，鼓励应用多样化的人工智能技术解决经济社会发展实际问题，鼓励跨学科、跨领域、跨地区、跨国界的交流与合作，推动形成具有广泛共识的人工智能治理框架和标准规范。
 研发规范
　　 强化自律意识。加强人工智能研发相关活动的自我约束，主动将人工智能伦理道德融入技术研发各环节，自觉开展自我审查，加强自我管理，不从事违背伦理道德的人工智能研发。
　　 提升数据质量。在数据收集、存储、使用、加工、传输、提供、公开等环节，严格遵守数据相关法律、标准与规范，提升数据的完整性、及时性、一致性、规范性和准确性等。
　　 增强安全透明。在算法设计、实现、应用等环节，提升透明性、可解释性、可理解性、可靠性、可控性，增强人工智能系统的韧性、自适应性和抗干扰能力，逐步实现可验证、可审核、可监督、可追溯、可预测、可信赖。
　　 避免偏见歧视。在数据采集和算法开发中，加强伦理审查，充分考虑差异化诉求，避免可能存在的数据与算法偏见，努力实现人工智能系统的普惠性、公平性和非歧视性。
 供应规范
　　 尊重市场规则。严格遵守市场准入、竞争、交易等活动的各种规章制度，积极维护市场秩序，营造有利于人工智能发展的市场环境，不得以数据垄断、平台垄断等破坏市场有序竞争，禁止以任何手段侵犯其他主体的知识产权。
　　 加强质量管控。强化人工智能产品与服务的质量监测和使用评估，避免因设计和产品缺陷等问题导致的人身安全、财产安全、用户隐私等侵害，不得经营、销售或提供不符合质量标准的产品与服务。
　　 保障用户权益。在产品与服务中使用人工智能技术应明确告知用户，应标识人工智能产品与服务的功能与局限，保障用户知情、同意等权利。为用户选择使用或退出人工智能模式提供简便易懂的解决方案，不得为用户平等使用人工智能设置障碍。
　　 强化应急保障。研究制定应急机制和损失补偿方案或措施，及时监测人工智能系统，及时响应和处理用户的反馈信息，及时防范系统性故障，随时准备协助相关主体依法依规对人工智能系统进行干预，减少损失，规避风险。
 使用规范
　　 提倡善意使用。加强人工智能产品与服务使用前的论证和评估，充分了解人工智能产品与服务带来的益处，充分考虑各利益相关主体的合法权益，更好促进经济繁荣、社会进步和可持续发展。
　　 避免误用滥用。充分了解人工智能产品与服务的适用范围和负面影响，切实尊重相关主体不使用人工智能产品或服务的权利，避免不当使用和滥用人工智能产品与服务，避免非故意造成对他人合法权益的损害。
　　 禁止违规恶用。禁止使用不符合法律法规、伦理道德和标准规范的人工智能产品与服务，禁止使用人工智能产品与服务从事不法活动，严禁危害国家安全、公共安全和生产安全，严禁损害社会公共利益等。
　　 及时主动反馈。积极参与人工智能伦理治理实践，对使用人工智能产品与服务过程中发现的技术安全漏洞、政策法规真空、监管滞后等问题，应及时向相关主体反馈，并协助解决。
"""  # 可将完整文本粘贴替换此处

# === 2. 加载停用词表 ===
def load_stopwords(file_path="cn_stopwords.txt"):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            stopwords = set(line.strip() for line in f)
    except FileNotFoundError:
        stopwords = set([
            "的", "了", "和", "是", "在", "就", "不", "都", "而", "及", "与", "等", "中", "对", "以","以下","第一条",
            "本", "相关", "各", "进行", "从事", "包括", "人工智能", "产品", "服务", "活动"
        ])
    return stopwords

stopwords = load_stopwords()

# === 3. 文本分句并分词 ===
sentences = text.split("。")
tokenized_sentences = []
for sent in sentences:
    words = [word for word in jieba.lcut(sent) if word.strip() and word not in stopwords and len(word) > 1]
    tokenized_sentences.append(words)

# === 4. 统计共现词对 ===
window_size = 3
co_occurrence = Counter()
for sentence in tokenized_sentences:
    for pair in combinations(set(sentence), 2):  # 不重复组合
        co_occurrence[tuple(sorted(pair))] += 1

# === 5. 构建共现网络图 ===
G = nx.Graph()
for (word1, word2), freq in co_occurrence.items():
    if freq >= 2:  # 过滤低频共现对
        G.add_edge(word1, word2, weight=freq)

# === 6. 可视化语义网络 ===
plt.figure(figsize=(20, 15))

# 换成 Kamada-Kawai 布局，通常布局更分散且美观
pos = nx.kamada_kawai_layout(G)

edges = G.edges(data=True)

# 过滤边：只显示权重大于等于2的边，去除低频弱边
filtered_edges = [(u, v, d) for u, v, d in edges if d['weight'] >= 2]

# 更新图只保留过滤后的边（防止边太多）
H = nx.Graph()
H.add_edges_from([(u, v, d) for u, v, d in filtered_edges])
# 节点保留图中的所有节点
H.add_nodes_from(G.nodes())

edge_weights = [d['weight'] for _, _, d in filtered_edges]

nx.draw_networkx_nodes(H, pos, node_size=3000, node_color='skyblue')

# 边宽映射权重，做个缩放，避免太粗
scaled_widths = [max(w * 0.5, 0.5) for w in edge_weights]
nx.draw_networkx_edges(H, pos, width=scaled_widths, alpha=0.4, edge_color='gray')

nx.draw_networkx_labels(H, pos, font_family="Simsun", font_size=24)

plt.title("人工智能伦理规范文本的语义网络图", fontsize=16)
plt.axis('off')
plt.tight_layout()

plt.savefig("semantic_network_improved.png", dpi=300)
plt.show()
# import matplotlib.pyplot as plt
# import networkx as nx
#
# # === 6. 可视化语义网络 ===
# plt.figure(figsize=(20, 15))
#
# # 换成 Kamada-Kawai 布局，通常布局更分散且美观
# pos = nx.kamada_kawai_layout(G)
#
# edges = G.edges(data=True)
#
# # 过滤边：只显示权重大于等于2的边，去除低频弱边
# filtered_edges = [(u, v, d) for u, v, d in edges if d['weight'] >= 2]
#
# # 更新图只保留过滤后的边（防止边太多）
# H = nx.Graph()
# H.add_edges_from([(u, v, d) for u, v, d in filtered_edges])
# # 节点保留图中的所有节点
# H.add_nodes_from(G.nodes())
#
# edge_weights = [d['weight'] for _, _, d in filtered_edges]
#
# nx.draw_networkx_nodes(H, pos, node_size=800, node_color='skyblue')
#
# # 边宽映射权重，做个缩放，避免太粗
# scaled_widths = [max(w * 0.5, 0.5) for w in edge_weights]
# nx.draw_networkx_edges(H, pos, width=scaled_widths, alpha=0.4, edge_color='gray')
#
# nx.draw_networkx_labels(H, pos, font_family="Simsun", font_size=12)
#
# plt.title("人工智能伦理规范文本的语义网络图", fontsize=16)
# plt.axis('off')
# plt.tight_layout()
#
# plt.savefig("semantic_network_improved.png", dpi=300)
# plt.show()
