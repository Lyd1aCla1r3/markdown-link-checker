# Markdown Link Checker

A robust, multi-threaded command-line tool designed to parse Markdown files and validate all internal and external links. Built as a "clean-room" implementation of enterprise documentation pipeline concepts.

## Why This Exists

In large-scale technical documentation, broken links are one of the most common causes of customer frustration. While many simple regex-based link checkers exist, they often fail by:
1. Flagging "links" that are actually inside code blocks or inline code snippets.
2. Getting rate-limited (HTTP 429) or IP-banned when checking hundreds of external links simultaneously.
3. Ignoring broken image links.
4. Failing to properly validate relative, local file paths on the disk.

This tool solves those problems through a rigorous, AST-based approach and a resilient network validation engine.

## How It Works (Under the Hood)

This checker is split into four distinct, testable modules:

1. **The Parser (AST over Regex)**: Instead of using fragile regular expressions, it uses the Python `markdown` library to compile the raw text into a true HTML Abstract Syntax Tree (AST). It then extracts all `<a>` (hyperlinks) and `<img>` (images) tags, guaranteeing 100% accuracy and ignoring code blocks.
2. **The Classifier**: It analyzes the URL schemes and categorizes them into `EXTERNAL` (HTTP/HTTPS), `INTERNAL` (local files and relative paths), or `IGNORED` (e.g., `mailto:`, `javascript:`).
3. **The Checker (Bifurcated Engine)**:
   - *External Links*: Unique URLs are deduplicated and sent to a concurrent ThreadPool. The engine uses a custom `requests.Session` wrapped in an exponential backoff retry adapter. If a site returns a 429 (Too Many Requests) or a 5xx server error, the tool automatically waits and retries. It also spoofs a standard browser User-Agent to bypass rudimentary anti-bot filters (403 Forbidden).
   - *Internal Links*: Validates relative paths directly against your local filesystem to ensure the target document or image actually exists.
4. **The Auditor**: Consolidates the results and prints a deterministic, easy-to-read audit summary to the terminal, separating healthy links from broken ones.

## Installation

You can install this tool directly into your virtual environment:

```bash
# Clone the repository
git clone https://github.com/Lyd1aCla1r3/markdown-link-checker.git
cd markdown-link-checker

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install the tool
pip install .
```

## Usage

Run the checker against any Markdown file or directory:

```bash
markdown-link-checker /path/to/your/docs/README.md
```

### Options

- `--format [text|json]`: Choose how the audit trail is outputted (default is `text`).
- `--workers INT`: Configure the number of concurrent threads used for external network requests (default is 10).
- `--timeout INT`: Configure the strict timeout for network requests in seconds (default is 10).

## Testing

This project maintains a robust test suite utilizing `unittest.mock` to simulate network failures, timeouts, and rate limits without actually hitting external servers.

```bash
pip install -e ".[dev]"
pytest tests/
```
