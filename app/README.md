# 医保政策智能问答助手

基于 RAGFlow 构建的医保政策问答系统，支持多地区医保政策查询。

## 项目结构

```
MedicalInsuranceQA/
├── frontend/           # 前端界面
│   ├── index.html     # 主页面
│   ├── app.js         # 核心逻辑
│   └── style.css      # 样式文件
├── config/            # 配置文件
│   └── config.json    # 系统配置
├── scripts/           # 工具脚本
│   └── import_data.py # 数据导入脚本
├── docs/              # 文档
└── README.md
```

## 快速开始

### 1. 启动 RAGFlow 服务

```bash
cd D:\Sansui\Code\ragflow\docker
docker-compose up -d
```

访问 http://localhost 确认服务正常运行。

### 2. 导入医保政策数据

**方式一：通过 Web 界面（推荐）**
1. 访问 RAGFlow 管理界面
2. 创建知识库："医保政策知识库"
3. 批量上传 `D:\Sansui\Code\MedicalRAG_Data` 下的文件
4. 记录知识库 ID，填入 `config/config.json`

**方式二：使用脚本**
```bash
python scripts/import_data.py
```

### 3. 配置系统

编辑 `config/config.json`：
```json
{
  "ragflow_api": "http://localhost:9380",
  "knowledge_base_id": "your_kb_id_here",
  "api_key": "your_api_key_here"
}
```

### 4. 启动前端

```bash
cd frontend
python -m http.server 8080
```

访问 http://localhost:8080

## 功能特性

- ✅ 多地区医保政策查询（北京、河南、江西、山东、上海、全国）
- ✅ 智能问答，基于 RAG 技术
- ✅ 地区筛选功能
- ✅ 对话历史记录
- ✅ API 接口支持

## API 使用

```bash
# 问答接口
curl -X POST http://localhost:8080/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "北京医保报销比例是多少？",
    "region": "Beijing"
  }'
```

## 一天实施计划

### 上午（4小时）
- [ ] 启动 RAGFlow 服务
- [ ] 创建知识库并导入数据
- [ ] 测试 API 接口

### 下午（4小时）
- [ ] 部署前端界面
- [ ] 测试问答功能
- [ ] 优化提示词和检索效果

## 技术栈

- **后端**: RAGFlow (Docker)
- **前端**: HTML + JavaScript + CSS
- **数据**: PDF 医保政策文档
- **AI**: LLM + RAG

## 注意事项

1. 确保 Docker Desktop 正在运行
2. RAGFlow 首次启动需要下载模型，可能需要 10-20 分钟
3. 建议使用 Chrome 或 Edge 浏览器
4. 数据导入时注意设置合适的分块大小（建议 500-1000 字符）

## 后续优化

- [ ] 添加用户认证
- [ ] 支持更多地区
- [ ] 优化检索算法
- [ ] 添加政策对比功能
- [ ] 移动端适配
