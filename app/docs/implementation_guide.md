# 一天实施指南

## ⏰ 时间规划

### 上午 09:00-12:00（3小时）

#### 第一阶段：环境准备（30分钟）

**1. 启动 RAGFlow 服务**
```bash
# 确保 Docker Desktop 正在运行
cd D:\Sansui\Code\ragflow\docker
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志（如果有问题）
docker-compose logs -f
```

**2. 访问管理界面**
- 打开浏览器访问：http://localhost
- 首次访问需要注册管理员账号
- 登录后进入管理界面

#### 第二阶段：创建知识库（30分钟）

**方式一：通过 Web 界面（推荐新手）**

1. 点击"知识库" -> "创建知识库"
2. 填写信息：
   - 名称：医保政策知识库
   - 描述：包含全国及各地区医保政策文档
   - 语言：中文
   - Embedding 模型：BAAI/bge-large-zh-v1.5（推荐）

3. 配置解析参数：
   - 分块方式：智能分块
   - 分块大小：800 tokens
   - 启用表格识别：✅
   - 启用布局识别：✅

4. 保存并记录知识库 ID（在 URL 或详情页可以看到）

**方式二：使用脚本（推荐熟练用户）**

```bash
# 先获取 API Key
# 在 RAGFlow 界面：设置 -> API Keys -> 创建新 Key

# 编辑配置文件
notepad D:\Sansui\Code\MedicalInsuranceQA\config\config.json
# 填入 api_key

# 运行导入脚本
cd D:\Sansui\Code\MedicalInsuranceQA
python scripts/import_data.py
```

#### 第三阶段：上传文档（90分钟）

**批量上传步骤：**

1. 在知识库页面点击"上传文档"
2. 选择 `D:\Sansui\Code\MedicalRAG_Data\Beijing\policy_raw` 下的所有 PDF
3. 添加标签：北京
4. 点击上传

5. 重复以上步骤，上传其他地区：
   - 河南（Henan）
   - 江西（Jiangxi）
   - 山东（Shandong）
   - 上海（Shanghai）
   - 全国（Notional）

**注意事项：**
- 首次上传会下载模型，可能需要 10-20 分钟
- 文档解析需要时间，可以在"文档管理"中查看进度
- 建议先上传少量文档测试效果

#### 第四阶段：测试 API（30分钟）

**1. 获取 API Key**
- RAGFlow 界面 -> 设置 -> API Keys -> 创建

**2. 测试对话接口**
```bash
# 测试连接
curl http://localhost:9380/api/v1/health

# 测试问答（替换 YOUR_API_KEY 和 YOUR_KB_ID）
curl -X POST http://localhost:9380/api/v1/chat \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "kb_id": "YOUR_KB_ID",
    "question": "北京医保报销比例是多少？",
    "stream": false
  }'
```

**3. 更新配置文件**
```json
{
  "ragflow_api": "http://localhost:9380/api/v1",
  "knowledge_base_id": "你的知识库ID",
  "api_key": "你的API_KEY"
}
```

---

### 下午 14:00-18:00（4小时）

#### 第五阶段：部署前端（30分钟）

**1. 启动前端服务**
```bash
cd D:\Sansui\Code\MedicalInsuranceQA\frontend

# 方式一：使用 Python
python -m http.server 8080

# 方式二：使用 Node.js（如果已安装）
npx http-server -p 8080

# 方式三：使用 VS Code Live Server 插件
# 右键 index.html -> Open with Live Server
```

**2. 访问界面**
- 打开浏览器：http://localhost:8080
- 应该能看到医保问答界面

#### 第六阶段：功能测试（60分钟）

**测试清单：**

- [ ] 基础问答
  - 输入："北京职工医保报销比例是多少？"
  - 检查回答是否准确

- [ ] 地区筛选
  - 选择"北京"
  - 询问："医保报销比例是多少？"
  - 确认返回北京的政策

- [ ] 多轮对话
  - 第一轮："什么是职工医保？"
  - 第二轮："报销比例是多少？"
  - 检查上下文是否连贯

- [ ] 跨地区对比
  - 询问："北京和上海的医保政策有什么区别？"

- [ ] 边界情况
  - 询问无关问题："今天天气怎么样？"
  - 检查是否能正确拒绝

**记录问题：**
- 回答不准确的问题
- 检索失败的情况
- 界面交互问题

#### 第七阶段：优化调整（90分钟）

**1. 优化检索效果**

如果回答不准确，在 RAGFlow 中调整：
- 增加检索文档数量（Top K）
- 调整相似度阈值
- 优化分块大小
- 重新解析文档

**2. 优化提示词**

编辑 `config/config.json` 中的 `system_prompt`：
```json
{
  "system_prompt": "你是一个专业的医保政策咨询助手。请基于提供的医保政策文档，准确、清晰地回答用户的问题。\n\n回答要求：\n1. 准确引用政策条款和具体数字\n2. 使用通俗易懂的语言解释专业术语\n3. 明确告知政策的适用范围、时间和地区\n4. 如果文档中没有相关信息，明确告知用户\n5. 涉及金额时，请说明是否包含起付线、封顶线等限制\n\n回答格式：\n- 先给出直接答案\n- 再提供详细说明\n- 最后注明政策来源和时效"
}
```

**3. 界面优化**

根据测试反馈调整：
- 修改 `style.css` 调整样式
- 修改 `app.js` 增加功能
- 添加常见问题快捷按钮

#### 第八阶段：文档整理（30分钟）

**1. 更新 README**
- 记录实际的配置参数
- 添加常见问题解答
- 补充使用说明

**2. 创建演示文档**
```bash
# 截图保存到 docs 目录
D:\Sansui\Code\MedicalInsuranceQA\docs\screenshots\
```

**3. 准备演示数据**
- 整理 10 个典型问题和答案
- 准备演示脚本

---

## 🎯 成功标准

完成以下所有项即可交付：

- [ ] RAGFlow 服务正常运行
- [ ] 所有地区的医保政策文档已导入
- [ ] 前端界面可以正常访问
- [ ] 能够准确回答至少 80% 的测试问题
- [ ] 地区筛选功能正常工作
- [ ] 文档完整，包含使用说明

---

## ⚠️ 常见问题

### 1. Docker 启动失败
```bash
# 检查 Docker Desktop 是否运行
docker version

# 查看端口占用
netstat -ano | findstr "9380"

# 重启 Docker Desktop
```

### 2. 文档解析很慢
- 首次运行需要下载模型（5-10GB），耐心等待
- 可以先上传少量文档测试
- 检查磁盘空间是否充足

### 3. API 调用失败
- 检查 API Key 是否正确
- 确认知识库 ID 是否正确
- 查看 RAGFlow 日志：`docker-compose logs -f`

### 4. 回答不准确
- 增加检索文档数量
- 调整相似度阈值
- 优化提示词
- 检查文档是否正确解析

### 5. 前端无法连接后端
- 检查 CORS 设置
- 确认 API 地址是否正确
- 使用浏览器开发者工具查看网络请求

---

## 📞 获取帮助

- RAGFlow 文档：https://github.com/infiniflow/ragflow
- 问题反馈：在项目 Issues 中提问
- 配置参考：查看 `config/config.json` 注释

---

## 🚀 后续扩展

完成基础版本后，可以考虑：

1. **功能增强**
   - 添加政策对比功能
   - 支持文档下载
   - 添加收藏和历史记录
   - 支持语音输入

2. **性能优化**
   - 添加缓存机制
   - 优化检索算法
   - 支持流式输出

3. **部署上线**
   - 配置域名和 HTTPS
   - 添加用户认证
   - 部署到云服务器
   - 配置 CDN 加速

4. **数据扩展**
   - 添加更多地区政策
   - 定期更新政策文档
   - 添加政策变更提醒
