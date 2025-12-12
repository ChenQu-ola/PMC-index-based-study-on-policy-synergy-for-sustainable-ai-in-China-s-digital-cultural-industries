import os
import fitz  # PyMuPDF
import docx
import re

# 文件夹路径
folder_path = r"C:\Users\chenqu\OneDrive - The University of Melbourne\Desktop\AI_Policies\AI_Policies_Collection"

# 保存所有文本内容的变量
all_text = ""

# 处理每个文件
for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)

    if filename.endswith('.pdf'):
        try:
            doc = fitz.open(file_path)
            for page in doc:
                all_text += page.get_text()
            doc.close()
        except Exception as e:
            print(f"读取 PDF 文件出错：{filename}，错误：{e}")

    elif filename.endswith('.docx'):
        try:
            doc = docx.Document(file_path)
            for para in doc.paragraphs:
                all_text += para.text + "\n"
        except Exception as e:
            print(f"读取 Word 文件出错：{filename}，错误：{e}")

# 文本清洗：去掉多余空格和换行
all_text = re.sub(r'\s+', ' ', all_text)

# 将合并后的文本保存到文件
output_path = "all_ai_policy_text.txt"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(all_text)

print("✅ 所有文件内容提取完成，保存为 all_ai_policy_text.txt")
