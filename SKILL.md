# Skill: openclaw-duckgo

## 描述
集成 DuckDuckGo 搜索功能，让 OpenClaw 具有联网搜索能力。可以搜索最新资讯、资料、代码示例、新闻等任何网络内容。

## 权限
- bash
- web_fetch  
- web_search

## 功能

### 1. 网页搜索 (text)
使用 DuckDuckGo 搜索网页内容，获取最新资讯和信息。

### 2. 实时资讯 (news)
获取最新新闻、热点话题、实时事件进展。

### 3. 图片搜索 (images)
搜索高质量图片和视觉内容。

### 4. 视频搜索 (videos)  
搜索教学视频、演示和其他视频内容。

### 5. 资料查询
查询任何你想知道的信息，如历史知识、科学常识、人物介绍等。

### 6. 网站内容检索
搜索特定网站的内容（通过 site: 参数）。

## 配置说明

### 依赖安装
```bash
pip install ddgs
```

### 配置文件
技能会自动创建配置文件 `~/.openclaw/duckduckgo_config.json`，支持以下配置：
```json
{
  "max_results": 10,
  "timeout": 30,
  "retries": 3,
  "language": "zh-CN",
  "region": "cn"
}
```

## 使用示例

### 基本网页搜索
```
skill: openclaw-duckgo
action: search
query: 最新AI技术趋势 2024
limit: 10
```

### 新闻搜索
```
skill: openclaw-duckgo  
action: news
query: 科技新闻
limit: 5
```

### 图片搜索
```
skill: openclaw-duckgo
action: images
query: 风景照片
limit: 10
```

### 视频搜索
```
skill: openclaw-duckgo
action: videos
query: Python 教程
limit: 5
```

### 多语言搜索
```
skill: openclaw-duckgo
action: search
query: machine learning tutorial
language: en
limit: 10
```

## 输出格式

### 统一 JSON 格式
所有搜索类型都返回统一的 JSON 格式：

```json
{
  "query": "搜索关键词",
  "search_type": "text|news|images|videos",
  "results": [
    {
      // 根据搜索类型不同，字段略有差异
      "title": "结果标题",
      "url": "结果链接",
      "snippet": "结果摘要",
      // news 特有字段: source, time, summary
      // images 特有字段: thumbnail, width, height  
      // videos 特有字段: duration, platform
    }
  ],
  "total": 10,
  "time": "2026-03-01 21:48:00"
}
```

## 高级特性

### 1. 自动重试机制
- 搜索失败时自动重试最多 3 次
- 指数退避策略避免被封禁

### 2. 超时控制
- 默认 30 秒超时
- 可在配置文件中调整

### 3. 错误处理
- 完善的异常捕获
- 返回结构化错误信息

### 4. 配置灵活
- 支持运行时参数覆盖
- 配置文件持久化设置

## 注意事项

1. **搜索延迟**: 搜索结果实时获取，可能需要几秒钟时间
2. **结果数量**: 建议每次搜索不超过 20 个结果，避免响应过长  
3. **关键词优化**: 使用更具体的关键词可以获得更准确的结果
4. **网站限制**: 可以使用 `site:` 参数限定搜索特定网站
5. **语言支持**: 支持多语言搜索，默认中文

## 更新日志

### v2.0.0 (2026-03-01)
- **重构架构**: 模块化设计，分离搜索逻辑和配置管理
- **增强功能**: 支持新闻、图片、视频搜索
- **改进稳定性**: 添加重试机制和超时控制
- **统一输出**: 所有搜索类型返回标准 JSON 格式
- **配置支持**: 支持配置文件和运行时参数

### v1.0.0 (2024-01-15)
- 初始版本发布
- 实现基础网页搜索功能

## 许可证
MIT License

## 作者
zhaokera

## 相关链接
- [DuckDuckGo 搜索](https://duckduckgo.com/)
- [ddgs Python 包](https://pypi.org/project/ddgs/)