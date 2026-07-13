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

## Expected Output

When you run the demonstration script, you should see the following output in your terminal:

```
======================================================
 Running Markdown Link Checker - Edge Case Demo       
======================================================

Auditing file: edge_cases.md

Checking: edge_cases.md
Audit Summary: 4 links checked.
Healthy: 3 | Broken: 1
----------------------------------------

❌ BROKEN LINKS:
[Line 26] LINK: legacy_provisioning.md -> File not found

✅ HEALTHY LINKS:
[Line 6] LINK: supplemental.md -> OK
[Line 7] LINK: https://docs.python.org/3/ -> HTTP 200
[Line 22] LINK: mailto:support@internal-domain.invalid -> OK

======================================================
 Demonstration Summary                                
======================================================
Notice how the tool:
1. Correctly identified the local relative file 'supplemental.md'.
2. Successfully verified the public Python documentation URL.
3. Ignored the fake URLs inside the API code blocks and inline code.
4. Accurately targeted the single genuinely broken link ('legacy_provisioning.md').
======================================================
```
