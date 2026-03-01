#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DuckDuckGo Search Skill Configuration
"""

import os
import json
from typing import Dict, Any

class Config:
    """配置管理类"""
    
    def __init__(self):
        self.config_path = os.path.expanduser("~/.openclaw/duckduckgo_config.json")
        self.default_config = {
            "max_results": 10,
            "timeout": 30,
            "cache_enabled": True,
            "cache_ttl": 900,  # 15 minutes
            "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_7_2) AppleWebKit/537.36",
            "language": "zh-CN",
            "region": "cn"
        }
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        """加载配置文件"""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    user_config = json.load(f)
                    # 合并默认配置和用户配置
                    config = self.default_config.copy()
                    config.update(user_config)
                    return config
            except Exception as e:
                print(f"警告: 加载配置文件失败，使用默认配置: {e}")
                return self.default_config
        else:
            # 创建默认配置文件
            self.save_config(self.default_config)
            return self.default_config
    
    def save_config(self, config: Dict[str, Any]) -> None:
        """保存配置文件"""
        try:
            os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"警告: 保存配置文件失败: {e}")
    
    def get(self, key: str, default=None):
        """获取配置值"""
        return self.config.get(key, default)

# 全局配置实例
config = Config()