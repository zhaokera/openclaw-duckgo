# Skill: openclaw-duckgo

## 描述
集成 DuckDuckGo 搜索功能，让 OpenClaw 具有联网搜索能力。支持网页搜索、新闻搜索、图片搜索、视频搜索等多种搜索类型，并提供投资分析专用功能。

## 权限
- bash
- web_fetch  
- web_search
- read
- write

## 功能增强

### 🚀 核心功能
- **智能网页搜索** - 支持多语言、时间范围、地区限制
- **实时新闻搜索** - 获取最新财经和科技新闻
- **多媒体搜索** - 图片、视频内容检索
- **投资专用搜索** - A股、港股、美股相关信息
- **安全内容过滤** - 自动过滤不安全内容

### ⚡ 性能优化
- **智能缓存** - 避免重复搜索相同内容
- **异步处理** - 提高搜索响应速度
- **错误重试** - 网络不稳定时自动重试
- **结果摘要** - 自动为长内容生成简洁摘要

### 🔧 高级配置
- **配置文件支持** - 可自定义搜索参数
- **虚拟环境管理** - 自动处理依赖环境
- **详细日志** - 完整的操作日志记录
- **JSON 标准输出** - 统一的 API 响应格式

## 使用示例

```bash
# 基础网页搜索
python main.py "A股投资策略 2024" --max_results 10

# 新闻搜索（最近7天）
python main.py "科技新闻" --search_type news --time_range week

# 图片搜索
python main.py "股票走势图" --search_type images

# 投资专用搜索
python main.py "贵州茅台 财务分析" --category investment

# 多语言搜索
python main.py "AI stocks" --language en --region US
```

## 输出格式

标准 JSON 格式，包含完整的元数据和结构化结果：

```json
{
  "query": "搜索关键词",
  "search_type": "搜索类型",
  "results": [...],
  "metadata": {
    "total": 10,
    "time": "2024-03-01 21:45:00",
    "language": "zh",
    "region": "CN",
    "cache_hit": false
  }
}
```

## 依赖要求
- Python 3.8+
- ddgs >= 9.0.0
- asyncio
- json

## 安装说明
```bash
pip install -r requirements.txt
```

## 投资分析集成
此技能已针对投资分析场景进行优化，可与 stock-analyzer 和 finance-news 技能无缝集成，提供实时市场信息和投资洞察。

## 许可证
MIT License

## 作者
zhaokera & yy (OpenClaw Assistant)