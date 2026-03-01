#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for DuckDuckGo Search Skill
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.search import DuckDuckGoSearch

def test_text_search():
    """Test basic text search functionality"""
    searcher = DuckDuckGoSearch()
    results = searcher.text_search("AI technology", max_results=3)
    
    assert isinstance(results, list)
    assert len(results) <= 3
    if results:
        assert 'title' in results[0]
        assert 'href' in results[0] or 'url' in results[0]

def test_format_results():
    """Test result formatting"""
    searcher = DuckDuckGoSearch()
    mock_results = [
        {'title': 'Test', 'href': 'https://test.com', 'body': 'Test content'}
    ]
    
    formatted = searcher.format_results("test query", mock_results, "text")
    
    assert formatted['query'] == "test query"
    assert formatted['total'] == 1
    assert len(formatted['results']) == 1

if __name__ == "__main__":
    test_text_search()
    test_format_results()
    print("All tests passed!")