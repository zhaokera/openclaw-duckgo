#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DuckDuckGo Search Core Module
Provides comprehensive search capabilities with proper error handling and configuration.
"""

import asyncio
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
    
    def __init__(self, timeout: int = 30, retries: int = 3):
        self.timeout = timeout
        self.retries = retries
        self.ddgs = DDGS()
        
    def _safe_search(self, search_func, *args, **kwargs):
        """Safely execute search with retry logic."""
        for attempt in range(self.retries):
            try:
                result = search_func(*args, **kwargs)
                return list(result) if result else []
            except Exception as e:
                logger.error(f"Search error (attempt {attempt + 1}/{self.retries}): {e}")
                if attempt == self.retries - 1:
                    raise
                import time
                time.sleep(1 * (attempt + 1))  # Exponential backoff
        
        return []
    
    def text_search(self, 
                   query: str, 
                   max_results: int = 10,
                   region: Optional[str] = None,
                   language: Optional[str] = None) -> List[Dict[str, Any]]:
        """Perform text/web search."""
        results = self._safe_search(
            self.ddgs.text,
            query,
            max_results=max_results,
            region=region,
            lang=language
        )
        return results or []
    
    def news_search(self, 
                   query: str, 
                   max_results: int = 10,
                   time_range: Optional[str] = None) -> List[Dict[str, Any]]:
        """Perform news search."""
        results = self._safe_search(
            self.ddgs.news,
            query,
            max_results=max_results
        )
        return results or []
    
    def images_search(self, 
                     query: str, 
                     max_results: int = 10) -> List[Dict[str, Any]]:
        """Perform image search."""
        results = self._safe_search(
            self.ddgs.images,
            query,
            max_results=max_results
        )
        return results or []
    
    def videos_search(self, 
                     query: str, 
                     max_results: int = 10) -> List[Dict[str, Any]]:
        """Perform video search."""
        results = self._safe_search(
            self.ddgs.videos,
            query,
            max_results=max_results
        )
        return results or []
    
    def format_results(self, 
                      query: str, 
                      results: List[Dict[str, Any]], 
                      search_type: str = "text") -> Dict[str, Any]:
        """Format search results into standard JSON structure."""
        
        formatted_results = []
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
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