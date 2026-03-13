# 医保政策智能问答助手 - API 文档

## 基础信息

- **Base URL**: `http://localhost:8080/api`
- **认证方式**: Bearer Token（可选）
- **数据格式**: JSON

## API 端点

### 1. 问答接口

**POST** `/chat`

发送问题并获取答案。

#### 请求参数

```json
{
  "question": "北京医保报销比例是多少？",
  "region": "Beijing",
  "conversation_id": "optional-conversation-id"
}
```

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| question | string | 是 | 用户问题 |
| region | string | 否 | 地区代码（Beijing/Henan/Jiangxi/Shandong/Shanghai/Notional） |
| conversation_id | string | 否 | 对话 ID，用于多轮对话 |

#### 响应示例

```json
{
  "code": 200,
  "message": "success",
  "data": {
    "answer": "北京职工医保报销比例如下：\n\n1. 在职职工：\n   - 门诊：社区医院 90%，其他医院 70%\n   - 住院：起付线以上部分 85%-97%\n\n2. 退休人员：\n   - 门诊：社区医院 90%，其他医院 85%\n   - 住院：起付线以上部分 90%-97.5%\n\n具体比例根据医院级别和费用区间有所不同。",
    "sources": [
      {
        "title": "2025北京职工医保报销比例最新规定",
        "page": 3,
        "score": 0.89
      }
    ],
    "conversation_id": "conv_123456",
    "region": "Beijing"
  }
}
```

#### 错误响应

```json
{
  "code": 400,
  "message": "问题不能为空",
  "data": null
}
```

---

### 2. 获取对话历史

**GET** `/conversations/{conversation_id}`

获取指定对话的历史记录。

#### 响应示例

```json
{
  "code": 200,
  "data": {
    "conversation_id": "conv_123456",
    "messages": [
      {
        "role": "user",
        "content": "北京医保报销比例是多少？",
        "timestamp": "2026-03-11T10:30:00Z"
      },
      {
        "role": "assistant",
        "content": "北京职工医保报销比例如下...",
        "timestamp": "2026-03-11T10:30:05Z"
      }
    ]
  }
}
```

---

### 3. 获取支持的地区列表

**GET** `/regions`

获取系统支持的所有地区。

#### 响应示例

```json
{
  "code": 200,
  "data": {
    "regions": [
      {
        "code": "Beijing",
        "name": "北京",
        "document_count": 45
      },
      {
        "code": "Shanghai",
        "name": "上海",
        "document_count": 38
      }
    ]
  }
}
```

---

## 使用示例

### cURL

```bash
# 基础问答
curl -X POST http://localhost:8080/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "如何办理异地就医？",
    "region": "Beijing"
  }'

# 多轮对话
curl -X POST http://localhost:8080/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "报销比例是多少？",
    "conversation_id": "conv_123456"
  }'
```

### Python

```python
import requests

# 问答请求
response = requests.post(
    'http://localhost:8080/api/chat',
    json={
        'question': '北京医保报销比例是多少？',
        'region': 'Beijing'
    }
)

result = response.json()
print(result['data']['answer'])
```

### JavaScript

```javascript
// 使用 fetch
async function askQuestion(question, region) {
  const response = await fetch('http://localhost:8080/api/chat', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      question: question,
      region: region
    })
  });

  const data = await response.json();
  return data.data.answer;
}

// 使用
askQuestion('北京医保报销比例是多少？', 'Beijing')
  .then(answer => console.log(answer));
```

---

## 错误码

| 错误码 | 说明 |
|--------|------|
| 200 | 成功 |
| 400 | 请求参数错误 |
| 401 | 未授权 |
| 404 | 资源不存在 |
| 500 | 服务器内部错误 |
| 503 | RAGFlow 服务不可用 |

---

## 限流规则

- 每个 IP 每分钟最多 60 次请求
- 每个对话每分钟最多 10 次请求
- 超出限制返回 429 状态码

---

## 注意事项

1. **问题长度限制**: 单次问题不超过 500 字符
2. **对话保留时间**: 对话历史保留 24 小时
3. **并发限制**: 建议单个客户端并发不超过 5 个请求
4. **超时设置**: API 超时时间为 30 秒

---

## 集成示例

### 在网页中集成

```html
<!DOCTYPE html>
<html>
<head>
    <title>医保问答</title>
</head>
<body>
    <input id="question" type="text" placeholder="输入问题">
    <button onclick="ask()">提问</button>
    <div id="answer"></div>

    <script>
    async function ask() {
        const question = document.getElementById('question').value;
        const response = await fetch('http://localhost:8080/api/chat', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({question: question})
        });
        const data = await response.json();
        document.getElementById('answer').innerText = data.data.answer;
    }
    </script>
</body>
</html>
```

### 在 Python 应用中集成

```python
class MedicalInsuranceQA:
    def __init__(self, api_url='http://localhost:8080/api'):
        self.api_url = api_url
        self.conversation_id = None

    def ask(self, question, region=None):
        payload = {'question': question}
        if region:
            payload['region'] = region
        if self.conversation_id:
            payload['conversation_id'] = self.conversation_id

        response = requests.post(
            f'{self.api_url}/chat',
            json=payload
        )
        data = response.json()

        if data['code'] == 200:
            self.conversation_id = data['data']['conversation_id']
            return data['data']['answer']
        else:
            raise Exception(data['message'])

# 使用
qa = MedicalInsuranceQA()
answer = qa.ask('北京医保报销比例是多少？', region='Beijing')
print(answer)
```

---

## 更新日志

### v1.0.0 (2026-03-11)
- 初始版本发布
- 支持基础问答功能
- 支持地区筛选
- 支持多轮对话
