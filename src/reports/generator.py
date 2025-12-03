def generate_report(upload_results):
    report = "File Upload Bypass Report\n"
    report += "=" * 30 + "\n\n"
    
    for result in upload_results:
        report += f"Target URL: {result['url']}\n"
        report += f"Payload Used: {result['payload']}\n"
        report += f"Upload Status: {'Success' if result['success'] else 'Failed'}\n"
        report += f"Response Body: {result['response']}\n"
        report += "-" * 30 + "\n"
    
    return report

def save_report(report, filename="upload_report.txt"):
    with open(filename, "w") as file:
        file.write(report)

def main():
    # Example usage
    upload_results = [
        {
            "url": "http://example.com/upload",
            "payload": "shell.php.jpg",
            "success": True,
            "response": "File uploaded successfully."
        },
        {
            "url": "http://example.com/upload",
            "payload": "shell.php.png",
            "success": False,
            "response": "File type not allowed."
        }
    ]
    
    report = generate_report(upload_results)
    save_report(report)

if __name__ == "__main__":
    main()