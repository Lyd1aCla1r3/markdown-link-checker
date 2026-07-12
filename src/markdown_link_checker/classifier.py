from enum import Enum
from urllib.parse import urlparse

class LinkType(Enum):
    INTERNAL = "internal"
    EXTERNAL = "external"
    IGNORED = "ignored"

def classify_link(url: str) -> LinkType:
    """
    Classifies a URL as internal, external, or ignored based on its scheme.
    """
    if not url:
        return LinkType.IGNORED
        
    try:
        parsed = urlparse(url)
    except Exception:
        return LinkType.IGNORED
    
    # Check for ignored schemes
    if parsed.scheme in ('mailto', 'ftp', 'tel', 'javascript', 'data'):
        return LinkType.IGNORED
        
    if parsed.scheme in ('http', 'https'):
        return LinkType.EXTERNAL
        
    # If there is no scheme, or it's a file scheme, it's considered internal/local
    if not parsed.scheme or parsed.scheme == 'file':
        return LinkType.INTERNAL
        
    # Catch-all for other unknown schemes
    return LinkType.IGNORED
