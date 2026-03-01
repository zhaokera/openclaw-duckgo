# OpenClaw DuckDuckGo Search Skill (Optimized)

Enhanced DuckDuckGo search skill for OpenClaw with comprehensive features and robust error handling.

## Features

✅ **Multi-type Search**
- Text/Web search
- News search  
- Image search
- Video search

✅ **Enhanced Capabilities**
- Configurable parameters (max results, timeout, language, region)
- Error handling with retry logic
- Standardized JSON output format
- Caching support (planned)

✅ **Investment-Focused**
- Optimized for financial and investment research
- Supports Chinese market queries
- Real-time news and analysis

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Or install directly
pip install ddgs
```

## Usage

### Basic Text Search
```bash
python main.py "A股投资策略 2024"
```

### Specify Number of Results
```bash
python main.py "科技股分析" 10
```

### News Search
```bash
python main.py "财经新闻" 5 news
```

### Image Search
```bash
python main.py "股票图表" 10 images
```

### Video Search
```bash
python main.py "投资教程" 5 videos
```

### With Language Parameter
```bash
python main.py "AI stocks" 10 text en
```

## Output Format

### Text Search Results
```json
{
  "query": "A股投资策略 2024",
  "search_type": "text",
  "results": [
    {
      "title": "2024年A股投资策略报告",
      "url": "https://example.com/report",
      "snippet": "详细的投资策略分析...",
      "favicon": ""
    }
  ],
  "total": 10,
  "time": "2026-03-01 21:50:00"
}
```

### News Search Results
```json
{
  "query": "财经新闻",
  "search_type": "news", 
  "results": [
    {
      "title": "股市今日大涨",
      "url": "https://news.example.com/stock-rally",
      "source": "财经日报",
      "time": "2026-03-01",
      "summary": "今日股市大幅上涨..."
    }
  ],
  "total": 5,
  "time": "2026-03-01 21:50:00"
}
```

## Configuration

Create `~/.openclaw/duckduckgo_config.json` to customize behavior:

```json
{
  "max_results": 10,
  "timeout": 30,
  "retries": 3,
  "language": "zh-CN",
  "region": "cn",
  "cache_enabled": true,
  "cache_ttl": 900
}
```

## Integration with Investment Skills

This optimized DuckDuckGo skill works seamlessly with:
- `openclaw-stock-analyzer` - Enhanced stock analysis with real-time data
- `openclaw-finance-news` - Financial news aggregation and analysis

## Error Handling

The skill includes comprehensive error handling:
- Network timeouts with retry logic
- Invalid query handling
- Graceful degradation on API errors
- Detailed error reporting

## License

MIT License

## Author

zhaokera