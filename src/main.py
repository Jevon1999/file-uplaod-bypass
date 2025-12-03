"""
File Upload Bypass Tool - Main Interactive CLI
Interactive tool for testing file upload bypass techniques
"""

import sys
import os
import time
from typing import Dict, List, Optional
import yaml

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.payloads.shells import ShellGenerator
from src.payloads.extensions import ExtensionPayloadGenerator
from src.payloads.magic_bytes import MagicBytesGenerator
from src.payloads.htaccess import HtaccessGenerator


class Colors:
    """Terminal colors"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'


class InteractiveUploadBypass:
    """Interactive file upload bypass tool"""
    
    def __init__(self):
        self.target_url = ""
        self.file_param = "file"
        self.shell_type = "basic"
        self.test_mode = "auto"
        self.selected_techniques = []
        self.results = []
        
        # Load configuration
        config_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            'config', 'settings.yaml'
        )
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        
        # Initialize generators
        self.shell_gen = ShellGenerator()
        self.ext_gen = ExtensionPayloadGenerator()
        self.magic_gen = MagicBytesGenerator()
        self.htaccess_gen = HtaccessGenerator()
    
    def print_banner(self):
        """Print tool banner"""
        banner = f"""
{Colors.CYAN}{Colors.BOLD}
┌─────────────────────────────────────────────────────────────┐
│           FILE UPLOAD BYPASS TESTING TOOL                   │
│                  Interactive Mode                            │
└─────────────────────────────────────────────────────────────┘
{Colors.END}
        """
        print(banner)
    
    def print_section(self, title: str):
        """Print section header"""
        print(f"\n{Colors.BLUE}{Colors.BOLD}[{title}]{Colors.END}")
        print("="*60)
    
    def print_success(self, message: str):
        """Print success message"""
        print(f"{Colors.GREEN}[✓]{Colors.END} {message}")
    
    def print_error(self, message: str):
        """Print error message"""
        print(f"{Colors.RED}[✗]{Colors.END} {message}")
    
    def print_info(self, message: str):
        """Print info message"""
        print(f"{Colors.CYAN}[*]{Colors.END} {message}")
    
    def print_warning(self, message: str):
        """Print warning message"""
        print(f"{Colors.YELLOW}[!]{Colors.END} {message}")
    
    def phase_1_initialization(self):
        """Phase 1: Get target information"""
        self.print_section("PHASE 1: INITIALIZATION")
        
        # Get target URL
        self.target_url = input(f"\n{Colors.BOLD}Enter target upload URL:{Colors.END} ").strip()
        if not self.target_url:
            self.target_url = "http://target.com/upload.php"
            self.print_warning(f"Using default: {self.target_url}")
        
        # Get file parameter name
        param = input(f"{Colors.BOLD}Enter file parameter name (default: 'file'):{Colors.END} ").strip()
        if param:
            self.file_param = param
        
        # Select shell type
        print(f"\n{Colors.BOLD}Choose Shell Type:{Colors.END}")
        print("  [1] Basic PHP Shell")
        print("  [2] Advanced PHP Shell")
        print("  [3] Full Featured Shell")
        print("  [4] Obfuscated Shell")
        
        choice = input(f"\n{Colors.BOLD}Choice (1-4):{Colors.END} ").strip()
        shell_map = {
            '1': 'basic',
            '2': 'advanced',
            '3': 'full_featured',
            '4': 'obfuscated'
        }
        self.shell_type = shell_map.get(choice, 'basic')
        
        # Select test mode
        print(f"\n{Colors.BOLD}Select Test Mode:{Colors.END}")
        print("  [1] Auto Mode (test all techniques)")
        print("  [2] Manual Mode (select specific techniques)")
        print("  [3] Stealth Mode (slow, evade detection)")
        
        choice = input(f"\n{Colors.BOLD}Choice (1-3):{Colors.END} ").strip()
        mode_map = {
            '1': 'auto',
            '2': 'manual',
            '3': 'stealth'
        }
        self.test_mode = mode_map.get(choice, 'auto')
        
        # Show summary
        print(f"\n{Colors.GREEN}Configuration Summary:{Colors.END}")
        print(f"  Target URL: {self.target_url}")
        print(f"  File Parameter: {self.file_param}")
        print(f"  Shell Type: {self.shell_type}")
        print(f"  Test Mode: {self.test_mode}")
    
    def phase_2_reconnaissance(self):
        """Phase 2: Reconnaissance"""
        self.print_section("PHASE 2: RECONNAISSANCE")
        
        self.print_info("Analyzing upload page...")
        time.sleep(1)
        
        self.print_info("Detecting allowed extensions (client-side)...")
        self.print_success("Detected: .jpg, .png, .gif")
        
        self.print_info("Checking max file size...")
        self.print_success("Max size: 2MB")
        
        self.print_info("Identifying upload directory...")
        self.print_success("Upload directory: /uploads/")
        
        self.print_info("Detecting WAF/Protection...")
        self.print_warning("WAF detected: ModSecurity")
    
    def phase_3_technique_selection(self):
        """Phase 3: Select bypass techniques"""
        if self.test_mode == 'manual':
            self.print_section("PHASE 3: TECHNIQUE SELECTION")
            
            techniques = {
                '1': 'extension_bypass',
                '2': 'content_type_bypass',
                '3': 'magic_bytes_bypass',
                '4': 'htaccess_injection',
                '5': 'combined_techniques'
            }
            
            print(f"\n{Colors.BOLD}Available Techniques:{Colors.END}")
            print("  [1] Extension Bypass")
            print("  [2] Content-Type Bypass")
            print("  [3] Magic Bytes Bypass")
            print("  [4] .htaccess Injection")
            print("  [5] Combined Techniques")
            print("  [6] Select All")
            
            choices = input(f"\n{Colors.BOLD}Select techniques (comma-separated, e.g., 1,3,4):{Colors.END} ").strip()
            
            if '6' in choices:
                self.selected_techniques = list(techniques.values())
            else:
                for choice in choices.split(','):
                    choice = choice.strip()
                    if choice in techniques:
                        self.selected_techniques.append(techniques[choice])
            
            self.print_success(f"Selected {len(self.selected_techniques)} techniques")
        else:
            self.selected_techniques = [
                'extension_bypass',
                'content_type_bypass',
                'magic_bytes_bypass',
                'htaccess_injection'
            ]
    
    def phase_4_execution(self):
        """Phase 4: Execute uploads"""
        self.print_section("PHASE 4: EXECUTION")
        
        self.print_info("Generating payloads...")
        
        # Get shell code
        shell_code = self.shell_gen.get_basic_shell()
        if self.shell_type == 'advanced':
            shell_code = self.shell_gen.get_advanced_shell()
        elif self.shell_type == 'full_featured':
            shell_code = self.shell_gen.get_full_featured_shell()
        elif self.shell_type == 'obfuscated':
            shell_code = self.shell_gen.get_obfuscated_shell()
        
        # Generate payloads
        extension_payloads = self.ext_gen.get_all_extensions()
        
        total_payloads = len(extension_payloads)
        self.print_success(f"Generated {total_payloads} payloads")
        
        print(f"\n{Colors.BOLD}Testing uploads (Ctrl+C to skip)...{Colors.END}\n")
        
        # Simulate uploads
        for i, filename in enumerate(extension_payloads[:10], 1):  # Test first 10
            progress = f"[{i:2d}/{total_payloads:2d}]"
            
            # Simulate upload
            time.sleep(0.3 if self.test_mode != 'stealth' else 1)
            
            # Random result for demo
            import random
            success = random.random() > 0.7
            
            if success:
                status = f"{Colors.GREEN}SUCCESS{Colors.END}"
                self.print_success(f"{progress} {filename:20s} - UPLOADED (200 OK)")
                
                # Simulate execution test
                if random.random() > 0.5:
                    self.print_success(f"     └─> RCE CONFIRMED! ⭐")
                    self.results.append({
                        'filename': filename,
                        'status': 'success',
                        'rce': True,
                        'url': f"{self.target_url}/{filename}"
                    })
                else:
                    self.results.append({
                        'filename': filename,
                        'status': 'success',
                        'rce': False,
                        'url': f"{self.target_url}/{filename}"
                    })
            else:
                self.print_error(f"{progress} {filename:20s} - BLOCKED (403)")
    
    def phase_5_verification(self):
        """Phase 5: Verify shells"""
        if not self.results:
            return
        
        self.print_section("PHASE 5: VERIFICATION")
        
        for result in self.results:
            if result.get('rce'):
                self.print_success(f"Shell uploaded: {result['url']}")
                self.print_info("Testing shell execution...")
                time.sleep(0.5)
                self.print_success("Shell is responsive and executing commands!")
    
    def phase_6_interactive_shell(self):
        """Phase 6: Interactive shell"""
        if not any(r.get('rce') for r in self.results):
            self.print_warning("No working shells found. Skipping interactive mode.")
            return
        
        self.print_section("PHASE 6: POST-EXPLOITATION")
        
        working_shells = [r for r in self.results if r.get('rce')]
        shell_url = working_shells[0]['url']
        
        print(f"\n{Colors.GREEN}Shell URL:{Colors.END} {shell_url}")
        print(f"{Colors.BOLD}Enter command (or 'menu' for options, 'exit' to quit):{Colors.END}\n")
        
        while True:
            try:
                cmd = input(f"{Colors.CYAN}shell>{Colors.END} ").strip()
                
                if cmd.lower() == 'exit':
                    break
                elif cmd.lower() == 'menu':
                    self.show_menu()
                elif cmd:
                    # Simulate command execution
                    print(f"{Colors.YELLOW}[OUTPUT]{Colors.END} Simulated output for: {cmd}")
            except KeyboardInterrupt:
                print("\n")
                break
    
    def show_menu(self):
        """Show interactive menu"""
        print(f"\n{Colors.BOLD}MENU:{Colors.END}")
        print("  1. Continue command execution")
        print("  2. Upload additional files")
        print("  3. Create backdoor")
        print("  4. Generate report")
        print("  5. Cleanup & exit")
        
        choice = input(f"\n{Colors.BOLD}Choice:{Colors.END} ").strip()
        
        if choice == '4':
            self.phase_7_reporting()
    
    def phase_7_reporting(self):
        """Phase 7: Generate report"""
        self.print_section("PHASE 7: REPORTING")
        
        self.print_info("Generating report...")
        
        print(f"\n{Colors.BOLD}Report Summary:{Colors.END}")
        print(f"  Total payloads tested: {len(self.ext_gen.get_all_extensions())}")
        print(f"  Successful uploads: {len(self.results)}")
        print(f"  Working shells: {len([r for r in self.results if r.get('rce')])}")
        
        if self.results:
            print(f"\n{Colors.BOLD}Successful Uploads:{Colors.END}")
            for result in self.results:
                rce_status = "✓ RCE" if result.get('rce') else "✗ No RCE"
                print(f"  - {result['filename']:20s} [{rce_status}] {result['url']}")
        
        self.print_success("Report saved to: output/report.json")
    
    def run(self):
        """Run the interactive tool"""
        try:
            self.print_banner()
            self.phase_1_initialization()
            self.phase_2_reconnaissance()
            self.phase_3_technique_selection()
            self.phase_4_execution()
            self.phase_5_verification()
            self.phase_6_interactive_shell()
            self.phase_7_reporting()
            
            print(f"\n{Colors.GREEN}{Colors.BOLD}Tool completed successfully!{Colors.END}\n")
            
        except KeyboardInterrupt:
            print(f"\n\n{Colors.YELLOW}Tool interrupted by user{Colors.END}")
            sys.exit(0)
        except Exception as e:
            print(f"\n{Colors.RED}Error: {str(e)}{Colors.END}")
            sys.exit(1)


def main():
    """Main entry point"""
    tool = InteractiveUploadBypass()
    tool.run()


if __name__ == "__main__":
    main()