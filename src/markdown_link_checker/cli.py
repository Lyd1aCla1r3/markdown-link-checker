import argparse
import sys
import os
from pathlib import Path

from .parser import parse_markdown
from .checker import LinkChecker
from .auditor import generate_audit_report

def main():
    parser = argparse.ArgumentParser(description="A fast, resilient checker for markdown links.")
    parser.add_argument("path", help="Path to a markdown file or directory to check.")
    parser.add_argument("--format", choices=["text", "json"], default="text", help="Output format.")
    parser.add_argument("--workers", type=int, default=10, help="Number of concurrent workers for external checks.")
    parser.add_argument("--timeout", type=int, default=10, help="Timeout in seconds for external requests.")
    
    args = parser.parse_args()
    
    target_path = Path(args.path)
    if not target_path.exists():
        print(f"Error: Path '{args.path}' does not exist.", file=sys.stderr)
        sys.exit(1)
        
    md_files = []
    if target_path.is_file():
        md_files.append(target_path)
    elif target_path.is_dir():
        md_files.extend(target_path.rglob("*.md"))
        
    if not md_files:
        print(f"No markdown files found in '{args.path}'.", file=sys.stderr)
        sys.exit(0)
        
    checker = LinkChecker(max_workers=args.workers, timeout=args.timeout)
    
    has_broken_links = False
    
    for md_file in md_files:
        if args.format == 'text':
            print(f"\nChecking: {md_file}")
            
        with open(md_file, "r", encoding="utf-8") as f:
            content = f.read()
            
        links = parse_markdown(content)
        base_dir = str(md_file.parent.absolute())
        
        results = checker.check_links(links, base_dir)
        
        # Check if any broken
        for res in results.values():
            if not res.ok:
                has_broken_links = True
                
        report = generate_audit_report(links, results, output_format=args.format)
        print(report)
        
    if has_broken_links:
        sys.exit(1)
    else:
        sys.exit(0)

if __name__ == "__main__":
    main()
