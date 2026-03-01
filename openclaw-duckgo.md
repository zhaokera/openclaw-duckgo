# Skill: openclaw-duckgo

## 描述
集成 DuckDuckGo 搜索功能，让 OpenClaw 具有联网搜索能力。可以搜索最新资讯、资料、代码示例、新闻等任何网络内容。

## 权限
- bash
- web_fetch
- web_search

## 功能

### 1. 网页搜索
使用 DuckDuckGo 搜索网页内容，获取最新资讯和信息。

### 2. 实时资讯
获取最新新闻、热点话题、实时事件进展。

### 3. 代码搜索
搜索技术文档、代码示例、解决方案。

### 4. 资料查询
查询任何你想知道的信息，如历史知识、科学常识、人物介绍等。

### 5. 网站内容检索
搜索特定网站的内容。

## 配置说明

需要先安装并配置 duckduckgo-mcp-server：

```bash
# 安装方式一：通过 npm
npm install -g duckduckgo-mcp-server

# 安装方式二：通过 Python pip
pip install duckduckgo-search
```

在 OpenClaw 配置文件中添加 MCP 服务器：
```json
{
  "mcpServers": {
    "duckduckgo": {
      "command": "npx",
      "args": ["-y", "duckduckgo-mcp-server"]
    }
  }
}
```

## 使用示例

```
# 网页搜索
skill: openclaw-duckgo
action: search
query: 最新AI技术趋势 2024
limit: 10

# 搜索新闻
skill: openclaw-duckgo
action: news
query: 科技新闻
time_range: day
limit: 5

# 搜索代码示例
skill: openclaw-duckgo
action: search
query: Python 爬虫示例 code:python
limit: 5

# 搜索特定网站内容
skill: openclaw-duckgo
action: site_search
query: React hooks 教程
site: github.com
limit: 10

# 图片搜索
skill: openclaw-duckgo
action: images
query: 风景照片
limit: 10

# 视频搜索
skill: openclaw-duckgo
action: videos
query: 教学视频
limit: 5

# 资料查询
skill: openclaw-duckgo
action: info
query: 马斯克个人资料
```

## 输出格式

### 搜索结果输出
```json
{
  "query": "最新AI技术趋势 2024",
  "results": [
    {
      "title": "2024年AI技术发展趋势预测",
      "url": "https://example.com/ai-trends-2024",
      "snippet": "2024年AI技术将继续快速发展，主要趋势包括...",
      "favicon": "https://example.com/favicon.ico"
    },
    {
      "title": "AI大模型最新进展",
      "url": "https://example.com/llm-progress",
      "snippet": "大语言模型在2024年取得了显著进步...",
      "favicon": "https://example.com/favicon.ico"
    }
  ],
  "total": 10,
  "time": "2024-01-15 14:30:00"
}
```

### 新闻结果输出
```json
{
  "query": "科技新闻",
  "time_range": "day",
  "news": [
    {
      "title": "苹果发布新款iPhone",
      "url": "https://news.example.com/apple-iphone",
      "source": "科技日报",
      "time": "2024-01-15 10:00:00",
      "summary": "苹果公司在今日发布会上发布了新款iPhone..."
    }
  ],
  "total": 5,
  "time": "2024-01-15 14:30:00"
}
```

### 图片搜索输出
```json
{
  "query": "风景照片",
  "images": [
    {
      "title": "壮丽的自然风光",
      "url": "https://example.com/image1.jpg",
      "thumbnail": "https://example.com/thumb1.jpg",
      "width": 1920,
      "height": 1080
    }
  ],
  "total": 10,
  "time": "2024-01-15 14:30:00"
}
```

## 高级用法

### 1. 搜索并总结
```
skill: openclaw-duckgo
action: search_and_summarize
query:_quantum_computing
```

### 2. 多关键词搜索
```
skill: openclaw-duckgo
action: search
query: Python machine learning tutorial
site: github.com,stackoverflow.com
limit: 10
```

### 3. 搜索历史事件
```
skill: openclaw-duckgo
action: history
query: 2024年1月重大新闻
```

### 4. 价格查询
```
skill: openclaw-duckgo
action: price
query: iPhone 15 Pro Max 价格
location: 北京
```

### 5. 天气查询
```
skill: openclaw-duckgo
action: weather
query: 北京天气
```

### 6. 翻译
```
skill: openclaw-duckgo
action: translate
query: Hello, how are you?
from: en
to: zh
```

## 辅助函数

```bash
# 网页搜索
duckduckgo_search() {
  local query=$1
  local limit=${2:-10}
  ddgr "$query" --limit $limit
}

# 搜索新闻
duckduckgo_news() {
  local query=$1
  local time_range=${2:-day}
  ddgr "$query" -n --time $time_range
}

# 搜索图片
duckduckgo_images() {
  local query=$1
  local limit=${2:-10}
  ddgr "$query" -i --limit $limit
}

# 搜索视频
duckduckgo_videos() {
  local query=$1
  local limit=${2:-5}
  ddgr "$query" -v --limit $limit
}

# 网站搜索
duckduckgo_site_search() {
  local query=$1
  local site=$2
  local limit=${3:-10}
  ddgr "site:$site $query" --limit $limit
}

# 即时答案查询
duckduckgo_answer() {
  local query=$1
  ddgr -y "$query"
}
```

## 输出字段说明

| 字段 | 类型 | 说明 |
|------|------|------|
| query | string | 搜索关键词 |
| results/array | array | 搜索结果列表 |
| title | string | 页面标题 |
| url | string | 页面链接 |
| snippet | string | 页面摘要 |
| favicon | string | 网站图标 |
| total | int | 总数 |
| time | string | 搜索时间 |
| news | array | 新闻列表 |
| source | string | 新闻来源 |
| images | array | 图片列表 |
| thumbnail | string | 缩略图 |
| videos | array | 视频列表 |

## 注意事项

1. **搜索延迟**: 搜索结果实时获取，可能需要几秒钟时间
2. **结果数量**: 建议每次搜索不超过 20 个结果，避免响应过长
3. **关键词优化**: 使用更具体的关键词可以获得更准确的结果
4. **网站限制**: 可以使用 `site:` 参数限定搜索特定网站
5. **语言支持**: 默认使用中文搜索，也支持英文和其他语言

## 更新日志

### v1.0.0 (2024-01-15)
- 初始版本发布
- 实现网页搜索、新闻搜索、图片搜索、视频搜索、网站搜索等功能

## 许可证

MIT License

## 作者

zhaokera

## 相关链接

- [DuckDuckGo MCP Server](https://github.com/nickclyde/duckduckgo-mcp-server)
- [DuckDuckGo 搜索](https://duckduckgo.com/)
