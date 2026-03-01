#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OpenClaw DuckDuckGo Search Skill - Optimized Version
Enhanced with better error handling, multiple search types, and configuration support
"""

import sys
import json
import asyncio
from src.search import DuckDuckGoSearch

async def main_async():
    """Async main function"""
    if len(sys.argv) < 2:
        print("Usage: python main.py <query> [max_results] [search_type] [language]")
        print("Search types: text, news, images, videos")
        sys.exit(1)
    
    query = sys.argv[1]
    max_results = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    search_type = sys.argv[3] if len(sys.argv) > 3 else "text"
    language = sys.argv[4] if len(sys.argv) > 4 else "zh"
    
    # Initialize searcher
    searcher = DuckDuckGoSearch()
    
    try:
        # Perform search based on type
        if search_type == "news":
            results = await searcher.news_search(query, max_results)
        elif search_type == "images":
            results = await searcher.images_search(query, max_results)
        elif search_type == "videos":
            results = await searcher.videos_search(query, max_results)
        else:
            results = await searcher.text_search(query, max_results, language=language)
        
        # Format and output results
        formatted_results = searcher.format_results(query, results, search_type)
        print(json.dumps(formatted_results, ensure_ascii=False, indent=2))
        
    except Exception as e:
        error_response = {
            "error": str(e),
            "query": query,
            "search_type": search_type,
            "time": searcher.get_current_time()
        }
        print(json.dumps(error_response, ensure_ascii=False, indent=2))
        sys.exit(1)

def main():
    """Main entry point"""
    asyncio.run(main_async())

if __name__ == "__main__":
    main()