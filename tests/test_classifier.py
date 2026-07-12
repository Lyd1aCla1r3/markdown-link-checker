from markdown_link_checker.classifier import classify_link, LinkType

def test_classify_link():
    assert classify_link("https://example.com") == LinkType.EXTERNAL
    assert classify_link("http://example.com") == LinkType.EXTERNAL
    assert classify_link("/local/file.md") == LinkType.INTERNAL
    assert classify_link("relative/file.md") == LinkType.INTERNAL
    assert classify_link("#section") == LinkType.INTERNAL
    assert classify_link("mailto:test@test.com") == LinkType.IGNORED
    assert classify_link("ftp://server") == LinkType.IGNORED
    assert classify_link("javascript:void(0)") == LinkType.IGNORED
    assert classify_link("") == LinkType.IGNORED
    assert classify_link(None) == LinkType.IGNORED
