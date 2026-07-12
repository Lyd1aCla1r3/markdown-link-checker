from typing import List, Dict
import json
from .parser import Link
from .checker import CheckResult

def generate_audit_report(links: List[Link], results: Dict[str, CheckResult], output_format: str = 'text') -> str:
    """
    Generates a deterministic audit report.
    output_format can be 'text' or 'json'.
    """
    broken_links = []
    healthy_links = []
    
    for link in links:
        res = results.get(link.url)
        if not res:
            continue
            
        data = {
            "url": link.url,
            "text": link.text,
            "line": link.line_number,
            "is_image": link.is_image,
            "status_code": res.status_code,
            "error_msg": res.error_msg
        }
        
        if res.ok:
            healthy_links.append(data)
        else:
            broken_links.append(data)
            
    if output_format == 'json':
        return json.dumps({
            "summary": {
                "total": len(links),
                "healthy": len(healthy_links),
                "broken": len(broken_links)
            },
            "broken_links": broken_links,
            "healthy_links": healthy_links
        }, indent=2)
        
    # Text format
    lines = []
    lines.append(f"Audit Summary: {len(links)} links checked.")
    lines.append(f"Healthy: {len(healthy_links)} | Broken: {len(broken_links)}")
    lines.append("-" * 40)
    
    if broken_links:
        lines.append("\n❌ BROKEN LINKS:")
        for item in broken_links:
            loc = f"Line {item['line']}" if item['line'] else "Unknown line"
            tag = "IMG" if item['is_image'] else "LINK"
            msg = item['error_msg'] or f"HTTP {item['status_code']}"
            lines.append(f"[{loc}] {tag}: {item['url']} -> {msg}")
            
    if healthy_links:
        lines.append("\n✅ HEALTHY LINKS:")
        for item in healthy_links:
            loc = f"Line {item['line']}" if item['line'] else "Unknown line"
            tag = "IMG" if item['is_image'] else "LINK"
            msg = f"HTTP {item['status_code']}" if item['status_code'] else "OK"
            lines.append(f"[{loc}] {tag}: {item['url']} -> {msg}")
            
    return "\n".join(lines)
