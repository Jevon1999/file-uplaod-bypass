def parse_response(response):
    """
    Parses the HTTP response to determine if the file upload was successful.

    Args:
        response (requests.Response): The HTTP response object.

    Returns:
        dict: A dictionary containing the status of the upload and any relevant messages.
    """
    result = {
        'success': False,
        'message': '',
        'content': response.text
    }

    # Check for common success indicators in the response
    if response.status_code == 200:
        if "success" in response.text.lower() or "uploaded" in response.text.lower():
            result['success'] = True
            result['message'] = "File uploaded successfully."
        elif "error" in response.text.lower():
            result['message'] = "Upload failed: Error detected in response."
        else:
            result['message'] = "Upload response received, but no clear indication of success or failure."
    else:
        result['message'] = f"Upload failed with status code: {response.status_code}"

    return result


def extract_upload_info(response):
    """
    Extracts useful information from the response body for further analysis.

    Args:
        response (requests.Response): The HTTP response object.

    Returns:
        str: Extracted information from the response body.
    """
    # This function can be expanded to include more sophisticated parsing logic
    return response.text.strip()  # Basic extraction of response content