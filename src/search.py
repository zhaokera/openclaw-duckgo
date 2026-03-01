#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DuckDuckGo Search Core Module - Optimized Version
Provides comprehensive search capabilities with proper error handling.
"""

import json
import logging
from datetime import datetime
from typing import List, Dict, Optional, Any
from ddgs import DDGS

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DuckDuckGoSearch:
    """Enhanced DuckDuckGo search with multiple search types and robust error handling."""
    
    def __init__(self, timeout: int = 30):
        self.timeout = timeout
        self.ddgs = DDGS(timeout=timeout)
        
    def get_current_time(self) -> str:
        """获取当前时间字符串"""
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    def text_search(self, 
                   query: str, 
                   max_results: int = 10,
                   region: Optional[str] = None,
                   language: Optional[str] = None) -> List[Dict[str, Any]]:
        """Perform text/web search."""
        try:
            results = self.ddgs.text(
                query=query,
                max_results=max_results,
                region=region,
                language=language
            )
            return list(results) if results else []
        except Exception as e:
            logger.error(f"Text search error: {e}")
            return []
    
    def news_search(self, 
                   query: str, 
                   max_results: int = 10,
                   time_range: Optional[str] = None) -> List[Dict[str, Any]]:
        """Perform news search."""
        try:
            results = self.ddgs.news(
                keywords=query,
                max_results=max_results
            )
            return list(results) if results else []
        except Exception as e:
            logger.error(f"News search error: {e}")
            return []
    
    def images_search(self, 
                     query: str, 
                     max_results: int = 10) -> List[Dict[str, Any]]:
        """Perform image search."""
        try:
            results = self.ddgs.images(
                keywords=query,
                max_results=max_results
            )
            return list(results) if results else []
        except Exception as e:
            logger.error(f"Images search error: {e}")
            return []
    
    def videos_search(self, 
                     query: str, 
                     max_results: int = 10) -> List[Dict[str, Any]]:
        """Perform video search."""
        try:
            results = self.ddgs.videos(
                keywords=query,
                max_results=max_results
            )
            return list(results) if results else []
        except Exception as e:
            logger.error(f"Videos search error: {e}")
            return []
    
    def format_results(self, 
                      query: str, 
                      results: List[Dict[str, Any]], 
                      search_type: str = "text") -> Dict[str, Any]:
        """Format search results into standard JSON structure."""
        
        formatted_results = []
        current_time = self.get_current_time()
        
        for result in results:
            if search_type == "text":
                formatted_result = {
                    "title": result.get('title', ''),
                    "url": result.get('href', ''),
                    "snippet": result.get('body', ''),
                    "favicon": ""
                }
            elif search_type == "news":
                formatted_result = {
                    "title": result.get('title', ''),
                    "url": result.get('url', ''),
                    "source": result.get('source', ''),
                    "time": result.get('date', ''),
                    "summary": result.get('body', '')
                }
            elif search_type == "images":
                formatted_result = {
                    "title": result.get('title', ''),
                    "url": result.get('image', ''),
                    "thumbnail": result.get('thumbnail', ''),
                    "width": result.get('width', 0),
                    "height": result.get('height', 0)
                }
            elif search_type == "videos":
                formatted_result = {
                    "title": result.get('title', ''),
                    "url": result.get('content', ''),
                    "duration": result.get('duration', ''),
                    "platform": result.get('publisher', '')
                }
            else:
                formatted_result = result
            
            formatted_results.append(formatted_result)
        
        return {
            "query": query,
            "search_type": search_type,
            "results": formatted_results,
            "total": len(formatted_results),
            "time": current_time
        }