# OpenClaw DuckDuckGo Search Skill

## 🚀 功能特性

- **网页搜索**: 获取最新资讯和信息
- **新闻搜索**: 实时热点和新闻事件  
- **图片搜索**: 高质量图片资源
- **视频搜索**: 教学和娱乐视频
- **网站限定搜索**: 在特定域名内搜索
- **多语言支持**: 中英文自动识别
- **时间范围筛选**: 按天/周/月筛选结果
- **智能摘要**: 自动为长内容生成摘要

## ⚙️ 安装配置

### 依赖安装
```bash
# 创建虚拟环境
python3 -m venv /tmp/duckduckgo-env

# 激活虚拟环境并安装依赖
source /tmp/duckduckgo-env/bin/activate
pip install ddgs lxml fake-useragent
```

### OpenClaw 配置
在 `~/.openclaw/openclaw.json` 中添加：
```json
{
  "skills": {
    "paths": ["/Users/zhaok/.openclaw/skills"]
  }
}
```

## 📝 使用示例

### 基础搜索
```bash
# 网页搜索
skill: openclaw-duckgo
action: search
query: 最新AI技术趋势 2024
limit: 10
```

### 高级搜索
```bash
# 新闻搜索（最近24小时）
skill: openclaw-duckgo  
action: news
query: 科技新闻
time_range: day
limit: 5

# 图片搜索
skill: openclaw-duckgo
action: images
query: 自然风光
limit: 10

# 特定网站搜索
skill: openclaw-duckgo
action: site_search
query: Python教程
site: github.com
limit: 10
```

## 📊 输出格式

### 搜索结果
```json
{
  "query": "搜索关键词",
  "results": [
    {
      "title": "页面标题",
      "url": "页面链接", 
      "snippet": "内容摘要",
      "favicon": "网站图标"
    }
  ],
  "total": 10,
  "time": "2024-01-15 14:30:00",
  "search_type": "web"
}
```

## 🔒 安全特性

- **内容过滤**: 自动过滤不安全内容
- **请求限制**: 防止过度请求
- **隐私保护**: 不存储用户搜索历史
- **HTTPS优先**: 优先返回安全链接

## 📈 性能优化

- **结果缓存**: 相同查询15分钟内缓存
- **异步处理**: 非阻塞搜索请求
- **智能截断**: 自动优化结果长度
- **错误重试**: 网络错误自动重试

## 📄 许可证

MIT License

## 👤 作者

zhaokera