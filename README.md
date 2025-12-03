# File Upload Bypass Tool

## 🎯 Overview

**File Upload Bypass Tool** is an interactive penetration testing tool designed to test and exploit file upload vulnerabilities in web applications. The tool implements various bypass techniques based on common security misconfigurations and provides real-time feedback with an intuitive command-line interface.

## ✨ Features

- **🎨 Interactive CLI**: User-friendly workflow with colored output and progress tracking
- **🚀 Multiple Bypass Techniques**:
  - Extension Bypass (double extensions, case manipulation, null bytes)
  - Content-Type Spoofing
  - Magic Bytes Injection (JPEG, PNG, GIF, PDF)
  - .htaccess Configuration Injection
  - Combined Techniques
  
- **🎭 Multiple Shell Types**:
  - Basic PHP Shell
  - Advanced PHP Shell with formatting
  - Full Featured Shell with file upload
  - Obfuscated Shell for evasion
  
- **⚙️ Flexible Testing Modes**:
  - Auto Mode: Test all techniques automatically
  - Manual Mode: Select specific techniques
  - Stealth Mode: Slow testing to evade detection
  
- **🔍 Response Analysis**: Intelligent detection of upload success and execution capability
- **📊 Reporting**: Generate detailed reports in JSON, HTML, and Markdown formats
- **🎯 Post-Exploitation**: Interactive shell for command execution

## 📦 Installation

### Clone the repository:
```bash
git clone https://github.com/yourusername/fileupload-bypass-tool.git
cd fileupload-bypass-tool/fileupload-bypass-tool
```

### Install dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Quick Start

### Run the interactive tool:
```bash
python src/main.py
```

### Follow the interactive prompts:

1. **Enter target URL**: `http://target.com/upload.php`
2. **Select shell type**: Choose from 1-4
3. **Select test mode**: Auto, Manual, or Stealth
4. **Watch the magic happen!** ✨

## 📖 Usage Examples

### Example 1: Auto Mode Testing
```bash
$ python src/main.py

Enter target upload URL: http://target.com/upload.php
Enter file parameter name: file
Choose Shell Type: [2] Advanced PHP Shell
Select Test Mode: [1] Auto Mode

[*] Generating payloads...
[✓] Generated 30 payloads
[✓] shell.php.jpg     - UPLOADED (200 OK)
[✓]   └─> RCE CONFIRMED! ⭐
```

### Example 2: Manual Technique Selection
```bash
Select Test Mode: [2] Manual Mode
Select techniques: 1,3,4  # Extension, Magic Bytes, .htaccess
```

## 🛠️ Configuration

Edit `config/settings.yaml` to customize:

```yaml
general:
  timeout: 30
  delay_between_requests: 1
  user_agent: "Mozilla/5.0..."

detection:
  success_indicators:
    - "successfully uploaded"
    - "file uploaded"
```

Edit `config/payloads.json` for custom payloads:

```json
{
  "shells": {
    "custom": "<?php your_shell_here ?>"
  }
}
```

## 📁 Project Structure

```
fileupload-bypass-tool/
├── config/
│   ├── settings.yaml      # Tool configuration
│   └── payloads.json      # Payload definitions
├── src/
│   ├── main.py           # Interactive CLI
│   ├── core/             # Core logic
│   ├── payloads/         # Payload generators
│   ├── techniques/       # Bypass techniques
│   ├── utils/            # Utilities
│   └── reports/          # Report generators
├── output/               # Generated reports
└── tests/               # Unit tests
```

## 🎯 Workflow Phases

1. **Initialization**: Configure target and preferences
2. **Reconnaissance**: Analyze upload endpoint
3. **Technique Selection**: Choose bypass methods
4. **Execution**: Upload payloads and test
5. **Verification**: Confirm shell execution
6. **Post-Exploitation**: Interactive command execution
7. **Reporting**: Generate findings report

## 🧪 Testing

Run unit tests:
```bash
pytest tests/
```

Run specific test:
```bash
pytest tests/test_uploader.py -v
```

## ⚠️ Disclaimer

**FOR EDUCATIONAL AND AUTHORIZED TESTING ONLY**

This tool is designed for security professionals and researchers to test web applications for file upload vulnerabilities with proper authorization. Unauthorized use of this tool against systems you don't own or have explicit permission to test is illegal and unethical.

The developers assume no liability and are not responsible for any misuse or damage caused by this tool.

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

Based on the comprehensive guide from `guide-upshell.md` and industry-standard penetration testing methodologies.

## 📞 Contact

For questions or suggestions:
- Open an issue on GitHub
- Email: your.email@example.com

---

**Remember**: Always obtain proper authorization before testing any system! 🔒

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.

## Disclaimer

This tool is intended for educational and ethical hacking purposes only. Always obtain permission before testing any web application.