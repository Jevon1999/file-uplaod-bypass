import pytest
from src.core.detector import Detector

class TestDetector:
    def setup_method(self):
        self.detector = Detector()

    def test_successful_upload_response(self):
        response_body = "<html><body>File uploaded successfully</body></html>"
        result = self.detector.analyze_response(response_body)
        assert result == True

    def test_failed_upload_response(self):
        response_body = "<html><body>Upload failed</body></html>"
        result = self.detector.analyze_response(response_body)
        assert result == False

    def test_partial_success_response(self):
        response_body = "<html><body>File uploaded, but with warnings</body></html>"
        result = self.detector.analyze_response(response_body)
        assert result == False

    def test_unexpected_response_format(self):
        response_body = "Unexpected response format"
        result = self.detector.analyze_response(response_body)
        assert result == False

    def test_empty_response(self):
        response_body = ""
        result = self.detector.analyze_response(response_body)
        assert result == False