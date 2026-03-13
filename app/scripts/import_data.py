#!/usr/bin/env python3
"""
医保政策数据导入脚本
用于批量导入医保政策文档到 RAGFlow 知识库
"""

import os
import json
import requests
from pathlib import Path

# 配置
DATA_DIR = r"D:\Sansui\Code\MedicalRAG_Data"
CONFIG_FILE = r"D:\Sansui\Code\MedicalInsuranceQA\config\config.json"

def load_config():
    """加载配置文件"""
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def create_knowledge_base(api_url, api_key, name="MedicalInsuranceKB"):
    """创建知识库"""
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }

    data = {
        'name': name,
        'description': 'Medical insurance policy documents from various regions'
    }

    response = requests.post(
        f'{api_url}/datasets',
        headers=headers,
        json=data
    )

    if response.status_code == 200:
        result = response.json()
        # 处理不同的响应格式
        if 'data' in result and result['data']:
            kb_id = result['data']['id']
        elif 'id' in result:
            kb_id = result['id']
        else:
            print(f"[错误] 无法从响应中获取知识库ID: {response.text}")
            return None
        print(f"[成功] 知识库创建成功，ID: {kb_id}")
        return kb_id
    else:
        print(f"[错误] 知识库创建失败: {response.text}")
        return None

def upload_documents(api_url, api_key, kb_id, region_path, region_name):
    """上传指定地区的文档（PDF + QA JSON）"""
    headers = {
        'Authorization': f'Bearer {api_key}'
    }

      # ---------- 1️⃣PDF ----------
    pdf_dir = os.path.join(region_path, 'policy_raw')
    if os.path.exists(pdf_dir):
        pdf_files = list(Path(pdf_dir).glob('*.pdf'))
        print(f"\n[信息] 正在上传 {region_name} 的 PDF ({len(pdf_files)} 条)...")
        for file_path in pdf_files:
            try:
                with open(file_path, 'rb') as f:
                    files_data = {'file': (file_path.name, f, 'application/pdf')}
                    data = {'tags': [region_name]}
                    url = f'{api_url}/datasets/{kb_id}/documents'
                    response = requests.post(url, headers=headers, files=files_data, data=data)
                    if response.status_code == 200:
                        print(f"  [成功] {file_path.name}")
                    else:
                        print(f"  [错误] {file_path.name}: {response.text}")
            except Exception as e:
                print(f"  [错误] {file_path.name}: {str(e)}")
    else:
        print(f"[警告] PDF 目录不存在: {pdf_dir}")

    # ---------- 2️⃣QA JSON ----------
    qa_dir = os.path.join(region_path, 'qa')
    if os.path.exists(qa_dir):
        json_files = list(Path(qa_dir).glob('*.json'))
        print(f"\n[信息] 正在上传 {region_name} 的 QA JSON ({len(json_files)} 条)...")
        for file_path in json_files:
            try:
                with open(file_path, 'rb') as f:
                    files_data = {'file': (file_path.name, f, 'application/json')}
                    data = {'tags': [region_name, 'qa']}
                    url = f'{api_url}/datasets/{kb_id}/documents'
                    response = requests.post(url, headers=headers, files=files_data, data=data)
                    if response.status_code == 200:
                        print(f"  [成功] {file_path.name}")
                    else:
                        print(f"  [错误] {file_path.name}: {response.text}")
            except Exception as e:
                print(f"  [错误] {file_path.name}: {str(e)}")
    else:
        print(f"[警告] QA 目录不存在: {qa_dir}")

def main():
    """主函数"""
    print("=" * 60)
    print("医保政策数据导入工具")
    print("=" * 60)

    # 加载配置
    config = load_config()
    api_url = config['ragflow_api']
    api_key = config.get('api_key', '')
    kb_id = config.get('knowledge_base_id', '')

    if not api_key:
        print("\n[警告] 请先在 config/config.json 中配置 API Key")
        print("获取方式：登录 RAGFlow 管理界面 -> 设置 -> API Keys")
        return

    # 创建或使用现有知识库
    if not kb_id:
        print("\n[信息] 未配置知识库 ID，将创建新知识库...")
        kb_id = create_knowledge_base(api_url, api_key)
        if not kb_id:
            return

        # 更新配置文件
        config['knowledge_base_id'] = kb_id
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        print(f"[成功] 配置文件已更新")
    else:
        print(f"\n[信息] 使用现有知识库: {kb_id}")

    # 上传各地区文档
    regions = {
        'Beijing': '北京',
        'Henan': '河南',
        'Jiangxi': '江西',
        'Shandong': '山东',
        'Shanghai': '上海',
        'Notional': '全国'
    }

    for region_en, region_cn in regions.items():
        region_path = os.path.join(DATA_DIR, region_en)
        if os.path.exists(region_path):
            upload_documents(api_url, api_key, kb_id, region_path, region_cn)
        else:
            print(f"[警告] 跳过不存在的地区: {region_cn}")

    print("\n" + "=" * 60)
    print("[成功] 数据导入完成！")
    print("=" * 60)
    print(f"\n知识库 ID: {kb_id}")
    print(f"配置文件: {CONFIG_FILE}")
    print("\n下一步：")
    print("1. 访问 RAGFlow 管理界面检查文档解析状态")
    print("2. 启动前端界面进行测试")
    print("3. 根据效果调整分块和检索参数")

if __name__ == '__main__':
    main()