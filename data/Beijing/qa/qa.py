import json
import re

# ---------- 配置 ----------
txt_file = "qa.txt"           # 你的原始 txt 文件路径
json_file = "beijing_qa.json" # 输出 JSON 文件路径
city_name = "beijing"         # 城市名，可修改
default_type = "医保咨询"     # QA 类型，可根据实际修改

# ---------- 读取文本 ----------
with open(txt_file, "r", encoding="utf-8") as f:
    text = f.read()

# ---------- 正则提取 QA 对 ----------
# (?s) 等价于 re.S，匹配换行
pairs = re.findall(r"q:(.*?)\na:(.*?)(?=\nq:|\Z)", text, re.S)

data = []

for q, a in pairs:
    # 去掉首尾空格和换行
    question = q.strip()
    answer = a.strip()

    # 可选：清理一些客服模板废话
    answer = re.sub(r"您好！?您咨询的.*?答复如下:?", "", answer)
    answer = re.sub(r"感谢您.*?$", "", answer, flags=re.S)

    item = {
        "question": question,
        "answer": answer,
        "city": city_name,
        "type": default_type
    }
    data.append(item)

# ---------- 保存为 JSON ----------
with open(json_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"转换完成，共 {len(data)} 条 QA，保存到 {json_file}")