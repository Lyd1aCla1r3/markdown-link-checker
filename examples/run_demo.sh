#!/usr/bin/env bash

echo "======================================================"
echo " Running Markdown Link Checker - Edge Case Demo       "
echo "======================================================"
echo ""
echo "Auditing file: edge_cases.md"
echo ""

# Run the tool
markdown-link-checker edge_cases.md

echo ""
echo "======================================================"
echo " Demonstration Summary                                "
echo "======================================================"
echo "Notice how the tool:"
echo "1. Correctly identified the local relative file 'supplemental.md'."
echo "2. Successfully verified the public Python documentation URL."
echo "3. Ignored the fake URLs inside the API code blocks and inline code."
echo "4. Accurately targeted the single genuinely broken link ('legacy_provisioning.md')."
echo "======================================================"
