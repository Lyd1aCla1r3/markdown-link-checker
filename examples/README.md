# Markdown Link Checker Demonstrations

This folder contains example files designed to showcase the advanced parsing capabilities of the Markdown Link Checker. 

## The Challenge

Generic link checkers rely on simple Regular Expressions to find links. This approach frequently results in "false positives" by flagging URLs inside code blocks or inline code snippets as broken links, forcing documentation teams to manually maintain ignore lists. They also often struggle to accurately resolve relative file paths on the local filesystem.

## Our Solution

This tool utilizes an Abstract Syntax Tree (AST) parser to intrinsically understand Markdown structure, ensuring it only audits true `<a>` tags and ignores code syntax entirely. 

## Step-by-Step Reproduction

1. **Ensure the tool is installed.** If you haven't already, install the checker from the root directory:
   ```bash
   cd ..
   pip install .
   cd examples
   ```

2. **Examine the test file.** Open `edge_cases.md` in your editor. Notice it contains:
   - Valid internal and external links.
   - Fake URLs inside a bash code block and inline code (which should be ignored).
   - An ignored `mailto:` link.
   - One genuinely broken relative link (`legacy_provisioning.md`).

3. **Run the demonstration script.** Execute the provided shell script to run the checker and view the results:
   ```bash
   ./run_demo.sh
   ```

4. **Observe the output.** The terminal will clearly show that the AST parser correctly ignored the fake URLs in the code blocks and accurately identified the single genuine broken link.
