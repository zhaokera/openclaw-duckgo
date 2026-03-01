#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for DuckDuckGo search functionality
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from src.search import DuckDuckGoSearch

def test_basic_search():
    """Test basic text search functionality"""
    searcher = DuckDuckGoSearch()
    results = searcher.text_search("Python programming", max_results=5)
    
    assert isinstance(results, list)
    assert len(results) <= 5
    if results:
        assert 'title' in results[0]
        assert 'url' in results[0]
        assert 'snippet' in results[0]

def test_news_search():
    """Test news search functionality"""
    searcher = DuckDuckGoSearch()
    results = searcher.news_search("technology news", max_results=3)
    
    assert isinstance(results, list)
    assert len(results) <= 3

def test_images_search():
    """Test images search functionality"""
    searcher = DuckDuckGoSearch()
    results = searcher.images_search("nature landscape", max_results=3)
    
    assert isinstance(results, list)
    assert len(results) <= 3

if __name__ == "__main__":
    test_basic_search()
    test_news_search()
    test_images_search()
    print("All tests passed!")