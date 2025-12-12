import os
import pandas as pd
from docx import Document

# === 一、PMC指标体系关键词定义 ===
PMC_INDEX = {
    "X1_政策目标": {
        "1_目标明确": ["目标明确", "目标清晰", "战略目标", "顶层设计"],
        "2_导向鲜明": ["发展方向", "引导", "导向", "价值导向"],
        "3_可评估性": ["阶段目标", "指标体系", "成效评估", "评估机制"]
    },
    "X2_政策工具": {
        "1_法律规范": ["法律", "规范", "标准", "规则"],
        "2_财政支持": ["财政", "资助", "补贴", "专项资金"],
        "3_能力建设": ["基础设施", "平台建设", "培训", "能力提升"]
    },
    "X3_政策执行": {
        "1_主体明确": ["主管部门", "执行单位", "责任主体", "牵头单位"],
        "2_路径清晰": ["实施方案", "行动计划", "推进路径", "操作流程"],
        "3_监督机制": ["监督", "问责", "审查", "绩效考核"]
    },
    "X4_技术属性": {
        "1_AI适配": ["算法", "大模型", "神经网络", "AI技术"],
        "2_数据处理": ["数据采集", "数据使用", "数据隐私", "数据安全"],
        "3_透明可解释": ["可解释性", "透明性", "可控性", "信任机制"]
    },
    "X5_风险治理": {
        "1_伦理规范": ["伦理", "道德", "伦理框架", "伦理审查"],
        "2_风险识别": ["风险", "风险评估", "风险预警", "安全隐患"],
        "3_应急响应": ["应急机制", "应对方案", "危机处理", "补救机制"]
    },
    "X6_多元协同": {
        "1_多方参与": ["企业参与", "公众参与", "高校参与", "多元主体"],
        "2_权责清晰": ["责任划分", "权责一致", "职责明确"],
        "3_公众机制": ["社会反馈", "公众意见", "参与机制", "听证机制"]
    },
    "X7_可持续发展": {
        "1_持续优化": ["持续发展", "优化机制", "滚动修订", "动态调整"],
        "2_前瞻布局": ["前瞻性", "预见性", "趋势分析"],
        "3_国际合作": ["国际合作", "全球协同", "国际规则"]
    },
    "X8_政策覆盖面": {
        "1_行业广度": ["医疗AI", "教育AI", "智能制造", "政务智能化"],
        "2_群体包容": ["老年人", "残障人士", "数字鸿沟", "包容性"],
        "3_场景应用": ["典型应用场景", "应用落地", "试点示范"]
    },
    "X9_创新驱动": {
        "1_技术创新": ["核心技术", "创新成果", "原创技术"],
        "2_人才发展": ["人才培养", "教育体系", "高端人才"],
        "3_转化机制": ["技术转化", "产业化", "成果转化", "知识产权"]
    }
}

# === 二、读取Word文档内容的函数 ===
def read_docx(file_path):
    doc = Document(file_path)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

# === 三、计算每个政策文本的PMC得分 ===
def calculate_policy_score(text):
    scores = {}
    total_score = 0
    for first_index, second_level in PMC_INDEX.items():
        first_score = 0
        for second_index, keywords in second_level.items():
            hit = any(kw in text for kw in keywords)
            score = 1 if hit else 0
            scores[f"{first_index}_{second_index}"] = score
            first_score += score
        scores[first_index] = first_score
        total_score += first_score
    scores["Total_Score"] = total_score
    return scores

# === 四、主函数入口 ===
def main():
    folder_path = r"C:\Users\chenqu\OneDrive - The University of Melbourne\Desktop\AI_Policies\5Policy_for_PMC"
    results = []

    # 遍历所有docx文件
    for filename in os.listdir(folder_path):
        if filename.endswith(".docx"):
            filepath = os.path.join(folder_path, filename)
            print(f"正在处理文件: {filename}")
            text = read_docx(filepath)
            score = calculate_policy_score(text)
            score["Policy_Name"] = filename
            results.append(score)

    # 转成DataFrame，Policy_Name为列
    df = pd.DataFrame(results)
    df = df.set_index("Policy_Name")

    # 保存结果CSV
    save_path = r"C:\Users\chenqu\PycharmProjects\PythonProject7_AI_Policy_TextAnalysis\pmc_scores.csv"
    df.to_csv(save_path, encoding="utf-8-sig")
    print(f"✅ PMC得分表格已保存到: {save_path}")

if __name__ == "__main__":
    main()
