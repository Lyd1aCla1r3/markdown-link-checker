from unittest.mock import patch
from markdown_link_checker.checker import LinkChecker
from markdown_link_checker.parser import Link
import os
import tempfile

class MockResponse:
    def __init__(self, status_code):
        self.status_code = status_code

@patch('requests.Session.head')
def test_check_external_url_success(mock_head):
    mock_head.return_value = MockResponse(200)
    checker = LinkChecker()
    res = checker.check_external_url("https://example.com")
    assert res.ok
    assert res.status_code == 200

@patch('requests.Session.head')
@patch('requests.Session.get')
def test_check_external_url_fallback(mock_get, mock_head):
    mock_head.return_value = MockResponse(405)
    mock_get.return_value = MockResponse(200)
    checker = LinkChecker()
    res = checker.check_external_url("https://example.com")
    assert res.ok
    assert res.status_code == 200

@patch('requests.Session.head')
def test_check_external_url_fail(mock_head):
    mock_head.return_value = MockResponse(404)
    checker = LinkChecker()
    res = checker.check_external_url("https://example.com")
    assert not res.ok
    assert res.status_code == 404

def test_check_internal_path():
    with tempfile.TemporaryDirectory() as tmpdir:
        checker = LinkChecker()
        
        # Create a test file
        test_file = os.path.join(tmpdir, "test.md")
        with open(test_file, "w") as f:
            f.write("test")
            
        res = checker.check_internal_path("test.md", tmpdir)
        assert res.ok
        
        res = checker.check_internal_path("missing.md", tmpdir)
        assert not res.ok
        
        res = checker.check_internal_path("#fragment-only", tmpdir)
        assert res.ok
