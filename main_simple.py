#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple DuckDuckGo Search Skill - Working Version
"""

import sys
import json
from datetime import datetime
from ddgs import DDGS

def main():
    if len(sys.argv) < 2:
        print("Usage: python main_simple.py <query> [max_results]")
        sys.exit(1)
    
    query = sys.argv[1]
    max_results = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    
    try:
        # Use DDGS synchronously
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=max_results)
        
        # Format results
        formatted_results = []
        for result in results:
            formatted_result = {
                "title": result.get('title', ''),
                "url": result.get('href', ''),
                "snippet": result.get('body', ''),
                "favicon": ""
            }
            formatted_results.append(formatted_result)
        
        output = {
            "query": query,
            "results": formatted_results,
            "total": len(formatted_results),
            "time": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        print(json.dumps(output, ensure_ascii=False, indent=2))
        
    except Exception as e:
        error_output = {
            "error": str(e),
            "query": query,
            "time": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        print(json.dumps(error_output, ensure_ascii=False, indent=2))
        sys.exit(1)

if __name__ == "__main__":
    main()