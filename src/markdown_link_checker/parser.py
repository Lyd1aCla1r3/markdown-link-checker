from dataclasses import dataclass
import markdown
from bs4 import BeautifulSoup
from typing import List, Optional

@dataclass
class Link:
    url: str
    text: str
    line_number: Optional[int]
    is_image: bool = False

def parse_markdown(markdown_text: str) -> List[Link]:
    """
    Parses raw Markdown text, converts it to HTML, and extracts all links and images.
    """
    # Convert markdown to HTML
    html = markdown.markdown(markdown_text, extensions=['fenced_code', 'tables'])
    soup = BeautifulSoup(html, 'html.parser')
    
    links = []
    
    # Extract <a> tags
    for a_tag in soup.find_all('a'):
        href = a_tag.get('href')
        if href:
            text = a_tag.get_text(strip=True)
            # Approximate line number finding
            index = markdown_text.find(href)
            line_num = markdown_text[:index].count('\n') + 1 if index != -1 else None
            links.append(Link(url=href, text=text, line_number=line_num, is_image=False))
            
    # Extract <img> tags
    for img_tag in soup.find_all('img'):
        src = img_tag.get('src')
        if src:
            alt_text = img_tag.get('alt', '')
            index = markdown_text.find(src)
            line_num = markdown_text[:index].count('\n') + 1 if index != -1 else None
            links.append(Link(url=src, text=alt_text, line_number=line_num, is_image=True))
            
    return links
