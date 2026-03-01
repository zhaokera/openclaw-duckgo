# openclaw-duckgo

集成 DuckDuckGo 搜索功能的 OpenClaw Skill，让 OpenClaw 具有联网搜索能力。

## 功能特性

### 🔍 网页搜索
使用 DuckDuckGo 搜索网页内容，获取最新资讯和信息。

### 📰 实时资讯
获取最新新闻、热点话题、实时事件进展。

### 💻 代码搜索
搜索技术文档、代码示例、解决方案。

### 📚 资料查询
查询任何你想知道的信息，如历史知识、科学常识、人物介绍等。

### 🖼️ 图片搜索
搜索图片并获取图片链接、尺寸等信息。

### ▶️ 视频搜索
搜索视频内容，获取视频链接和基本信息。

## 安装使用

### 安装到 OpenClaw

1. 将 `openclaw-duckgo.md` 文件复制到 OpenClaw 的 skills 目录
   - macOS: `~/Library/Application Support/OpenClaw/skills/`
   - Windows: `%APPDATA%\OpenClaw\skills/`
   - Linux: `~/.config/OpenClaw/skills/`

2. 重启 OpenClaw 或重新加载 skills

### 依赖安装

需要先安装 duckduckgo-mcp-server：

```bash
# 方式一：通过 npm
npm install -g duckduckgo-mcp-server

# 方式二：通过 Python pip
pip install duckduckgo-search

# 方式三：使用 npx（无需安装）
npx duckduckgo-mcp-server
```

### 配置 MCP 服务器

在 OpenClaw 配置文件中添加：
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
```

## 输出格式

### 搜索结果示例
```json
{
  "query": "最新AI技术趋势 2024",
  "results": [
    {
      "title": "2024年AI技术发展趋势预测",
      "url": "https://example.com/ai-trends-2024",
      "snippet": "2024年AI技术将继续快速发展...",
      "favicon": "https://example.com/favicon.ico"
    }
  ],
  "total": 10,
  "time": "2024-01-15 14:30:00"
}
```

## 相关项目

- [duckduckgo-mcp-server](https://github.com/nickclyde/duckduckgo-mcp-server)

## 更新日志

### v1.0.0 (2024-01-15)
- 初始版本发布
- 实现网页搜索、新闻搜索、图片搜索、视频搜索、网站搜索等功能

## 许可证

MIT License

## 作者

zhaokera

## 相关链接

- [DuckDuckGo 搜索](https://duckduckgo.com/)
- [GitHub](https://github.com/zhaokera/openclaw-duckgo)
