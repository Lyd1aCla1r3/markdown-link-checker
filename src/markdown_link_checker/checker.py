import os
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from typing import List, Dict, Optional
from urllib.parse import urlparse

from .parser import Link
from .classifier import LinkType, classify_link

@dataclass
class CheckResult:
    ok: bool
    status_code: Optional[int] = None
    error_msg: Optional[str] = None

class LinkChecker:
    def __init__(self, max_workers: int = 10, timeout: int = 10):
        self.max_workers = max_workers
        self.timeout = timeout
        
        # Configure requests session with retry strategy
        self.session = requests.Session()
        # Spoof a standard browser user-agent
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        retry_strategy = Retry(
            total=3,
            status_forcelist=[429, 500, 502, 503, 504],
            backoff_factor=1,
            allowed_methods=["HEAD", "GET"]
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        
    def check_external_url(self, url: str) -> CheckResult:
        try:
            # Try HEAD first for efficiency
            response = self.session.head(url, timeout=self.timeout, allow_redirects=True)
            if response.status_code == 405 or response.status_code == 403:
                # Method not allowed or forbidden for HEAD, fallback to GET
                response = self.session.get(url, timeout=self.timeout, stream=True)
                
            if response.status_code < 400:
                return CheckResult(ok=True, status_code=response.status_code)
            else:
                return CheckResult(ok=False, status_code=response.status_code, error_msg=f"HTTP {response.status_code}")
        except requests.exceptions.Timeout:
            return CheckResult(ok=False, error_msg="Timeout")
        except requests.exceptions.RequestException as e:
            return CheckResult(ok=False, error_msg=str(e))
            
    def check_internal_path(self, url: str, base_dir: str) -> CheckResult:
        # Strip query params and fragments
        parsed = urlparse(url)
        path = parsed.path
        
        # If it's just a fragment (e.g., #section) in the same file
        if not path and parsed.fragment:
            return CheckResult(ok=True)
            
        if not path:
            return CheckResult(ok=False, error_msg="Empty path")
            
        # Resolve absolute path
        if path.startswith('/'):
            target_path = os.path.join(base_dir, path.lstrip('/'))
        else:
            target_path = os.path.join(base_dir, path)
            
        if os.path.exists(target_path):
            return CheckResult(ok=True)
        else:
            return CheckResult(ok=False, error_msg="File not found")

    def check_links(self, links: List[Link], base_dir: str) -> Dict[str, CheckResult]:
        """
        Takes a list of Links and a base directory for resolving local files.
        Returns a dictionary mapping the unique URLs to their CheckResult.
        """
        results: Dict[str, CheckResult] = {}
        external_urls = set()
        
        for link in links:
            # Skip if we already checked or scheduled it
            if link.url in results or link.url in external_urls:
                continue
                
            ltype = classify_link(link.url)
            if ltype == LinkType.IGNORED:
                results[link.url] = CheckResult(ok=True, error_msg="Ignored scheme")
            elif ltype == LinkType.INTERNAL:
                results[link.url] = self.check_internal_path(link.url, base_dir)
            elif ltype == LinkType.EXTERNAL:
                external_urls.add(link.url)
                
        # Deduplicate and check external urls in a thread pool
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_to_url = {executor.submit(self.check_external_url, url): url for url in external_urls}
            for future in as_completed(future_to_url):
                url = future_to_url[future]
                try:
                    results[url] = future.result()
                except Exception as e:
                    results[url] = CheckResult(ok=False, error_msg=f"Thread exception: {str(e)}")
                    
        return results
