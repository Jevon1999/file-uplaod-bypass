import pytest
from src.core.uploader import Uploader
from src.utils.request_handler import send_file
from src.utils.response_parser import parse_response

class TestUploader:
    def setup_method(self):
        self.uploader = Uploader()
        self.target_url = "http://example.com/upload"
    
    def test_extension_bypass(self):
        payload = "shell.php.jpg"
        response = send_file(self.target_url, payload)
        result = parse_response(response)
        assert result['success'] == True

    def test_content_type_bypass(self):
        payload = "shell.php"
        response = send_file(self.target_url, payload, content_type="image/jpeg")
        result = parse_response(response)
        assert result['success'] == True

    def test_magic_byte_bypass(self):
        payload = "shell_magic.jpg"
        response = send_file(self.target_url, payload)
        result = parse_response(response)
        assert result['success'] == True

    def test_null_byte_injection(self):
        payload = "shell.php%00.jpg"
        response = send_file(self.target_url, payload)
        result = parse_response(response)
        assert result['success'] == True

    def test_special_character_bypass(self):
        payload = "shell.php."
        response = send_file(self.target_url, payload)
        result = parse_response(response)
        assert result['success'] == True

    def test_upload_failure(self):
        payload = "not_a_shell.txt"
        response = send_file(self.target_url, payload)
        result = parse_response(response)
        assert result['success'] == False