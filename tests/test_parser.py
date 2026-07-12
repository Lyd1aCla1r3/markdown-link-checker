from markdown_link_checker.parser import parse_markdown

import textwrap

def test_parse_markdown():
    md = textwrap.dedent("""
    # Hello
    [Link 1](https://example.com)
    [Link 2](/local/path)
    ![Image](https://image.com/img.png)
    """)
    links = parse_markdown(md)
    assert len(links) == 3
    assert links[0].url == "https://example.com"
    assert not links[0].is_image
    assert links[0].text == "Link 1"
    
    assert links[1].url == "/local/path"
    assert not links[1].is_image
    
    assert links[2].url == "https://image.com/img.png"
    assert links[2].is_image
    assert links[2].text == "Image"
