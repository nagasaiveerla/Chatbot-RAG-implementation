import os
import sys
import requests
import json
from typing import List, Dict
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config.config import SERPER_API_KEY

class WebSearchTool:
    def __init__(self):
        self.api_key = SERPER_API_KEY
        self.base_url = "https://google.serper.dev/search"
    
    def search(self, query: str, num_results: int = 5) -> List[Dict]:
        try:
            if not self.api_key or self.api_key == "your_serper_api_key_here":
                return []
            
            headers = {
                'X-API-KEY': self.api_key,
                'Content-Type': 'application/json'
            }
            
            payload = {
                'q': query,
                'num': num_results
            }
            
            response = requests.post(self.base_url, headers=headers, data=json.dumps(payload))
            
            if response.status_code == 200:
                results = response.json()
                search_results = []
                
                if 'organic' in results:
                    for result in results['organic'][:num_results]:
                        search_results.append({
                            'title': result.get('title', ''),
                            'snippet': result.get('snippet', ''),
                            'link': result.get('link', ''),
                            'source': 'web'
                        })
                
                return search_results
            else:
                return []
                
        except Exception as e:
            print(f"Web search error: {str(e)}")
            return []
    
    def should_search(self, query: str) -> bool:
        search_indicators = [
            'current', 'recent', 'latest', 'news', 'today', 'now',
            'what happened', 'breaking', 'update', '2024', '2025'
        ]
        return any(indicator in query.lower() for indicator in search_indicators)

def get_web_search_tool():
    return WebSearchTool()