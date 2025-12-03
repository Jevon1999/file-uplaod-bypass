class Detector:
    def __init__(self, response):
        self.response = response

    def is_upload_successful(self):
        """
        Analyze the response to determine if the file upload was successful.
        This can be based on status codes, response body content, or headers.
        """
        if self.response.status_code == 200:
            return "File uploaded successfully" in self.response.text
        return False

    def is_upload_blocked(self):
        """
        Check if the upload was blocked based on the response.
        This can include checking for specific error messages or status codes.
        """
        if self.response.status_code in [403, 404]:
            return True
        return "Upload failed" in self.response.text

    def analyze_response(self):
        """
        Analyze the response body for additional information about the upload status.
        This can include extracting error messages or success confirmations.
        """
        if self.is_upload_successful():
            return "Upload successful"
        elif self.is_upload_blocked():
            return "Upload blocked"
        else:
            return "Unknown response"