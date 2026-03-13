# 医保政策智能问答助手 - 完整项目

## 📁 项目结构

```
MedicalInsuranceProject/
├── .venv/                    # Python虚拟环境
├── app/                      # 前端应用
│   ├── frontend/            # Web界面
│   ├── config/              # 配置文件
│   ├── scripts/             # 数据导入脚本
│   └── docs/                # 文档
├── data/                     # 医保政策数据
│   ├── Beijing/             # 北京地区数据
│   ├── Henan/               # 河南地区数据
│   ├── Jiangxi/             # 江西地区数据
│   ├── Shandong/            # 山东地区数据
│   └── Shanghai/            # 上海地区数据
└── ragflow/                  # RAGFlow服务
    └── docker/              # Docker配置
```

## 🚀 快速启动

### 1. 启动RAGFlow服务
```bash
cd ragflow/docker
docker-compose up -d
```

### 2. 激活虚拟环境
```bash
# Windows PowerShell
. .\.venv\Scripts\Activate.ps1

# 或使用 activate.bat
.venv\Scripts\activate.bat
```

### 3. 启动前端
```bash
cd app/frontend
python -m http.server 8080
```

### 4. 访问应用
- 前端界面: http://localhost:8080
- RAGFlow管理: http://localhost:9380

## 📊 数据状态

已成功导入的数据：
- 北京: 22个PDF + 1个QA JSON ✅
- 河南: 31个PDF + 1个QA JSON ✅
- 江西: 27个PDF + 1个QA JSON ✅
- 山东: 16个PDF + 1个QA JSON ✅
- 上海: 29个PDF + 1个QA JSON ✅

知识库ID: `1d5d4bf01d5c11f186b4710ddaab9c94`

## 🔧 维护说明

### 原始文件位置（保持不变）
- `D:\Sansui\Code\ragflow` - 原始RAGFlow配置（仍可使用）
- `D:\Sansui\Code\MedicalInsuranceQA` - 原始前端应用
- `D:\Sansui\Code\MedicalRAG_Data` - 原始数据文件

### 新项目位置
- `D:\Sansui\Code\MedicalInsuranceProject` - 统一项目目录

两套配置可以并存，互不影响。建议后续开发使用新的统一项目目录。

## 📝 下一步

1. 测试新项目目录下的服务启动
2. 确认功能正常后，可以删除原始分散的文件
3. 将项目目录加入版本控制（git）