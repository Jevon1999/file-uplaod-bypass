"""
Extension Bypass Payload Generator
Generates various file extension bypass payloads
"""

import json
import os
from typing import List, Dict


class ExtensionPayloadGenerator:
    """Generate extension bypass payloads"""
    
    def __init__(self, config_path: str = None):
        """
        Initialize with configuration
        
        Args:
            config_path: Path to payloads.json configuration file
        """
        if config_path is None:
            config_path = os.path.join(
                os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                'config', 'payloads.json'
            )
        
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = json.load(f)
        
        self.extensions = self.config.get('extensions', {})
    
    def generate_double_extension(self, base_name: str = "shell") -> List[str]:
        """
        Generate double extension payloads
        
        Args:
            base_name: Base filename without extension
            
        Returns:
            List of filenames with double extensions
        """
        double_exts = self.extensions.get('double_extensions', [])
        return [f"{base_name}{ext}" for ext in double_exts]
    
    def generate_case_manipulation(self, base_name: str = "shell") -> List[str]:
        """
        Generate case manipulation payloads
        
        Args:
            base_name: Base filename without extension
            
        Returns:
            List of filenames with case variations
        """
        case_vars = self.extensions.get('case_variations', [])
        return [f"{base_name}{ext}" for ext in case_vars]
    
    def generate_alternative_php(self, base_name: str = "shell") -> List[str]:
        """
        Generate alternative PHP extension payloads
        
        Args:
            base_name: Base filename without extension
            
        Returns:
            List of filenames with alternative PHP extensions
        """
        alt_exts = self.extensions.get('php_alternatives', [])
        return [f"{base_name}.{ext}" for ext in alt_exts]
    
    def generate_special_chars(self, base_name: str = "shell") -> List[str]:
        """
        Generate special character payloads
        
        Args:
            base_name: Base filename without extension
            
        Returns:
            List of filenames with special characters
        """
        special = self.extensions.get('special_chars', [])
        return [f"{base_name}{ext}" for ext in special]
    
    def generate_null_byte(self, base_name: str = "shell") -> List[str]:
        """
        Generate null byte injection payloads
        
        Args:
            base_name: Base filename without extension
            
        Returns:
            List of filenames with null byte injections
        """
        null_bytes = self.extensions.get('null_byte', [])
        return [f"{base_name}{ext}" for ext in null_bytes]
    
    def generate_url_encoded(self, base_name: str = "shell") -> List[str]:
        """
        Generate URL encoded extension payloads
        
        Args:
            base_name: Base filename without extension
            
        Returns:
            List of filenames with URL encoded extensions
        """
        url_encoded = self.extensions.get('url_encoded', [])
        return [f"{base_name}{ext}" for ext in url_encoded]
    
    def generate_all(self, base_name: str = "shell") -> Dict[str, List[str]]:
        """
        Generate all extension bypass payloads
        
        Args:
            base_name: Base filename without extension
            
        Returns:
            Dictionary with all payload types
        """
        return {
            'double_extension': self.generate_double_extension(base_name),
            'case_manipulation': self.generate_case_manipulation(base_name),
            'alternative_php': self.generate_alternative_php(base_name),
            'special_chars': self.generate_special_chars(base_name),
            'null_byte': self.generate_null_byte(base_name),
            'url_encoded': self.generate_url_encoded(base_name)
        }
    
    def get_all_extensions(self, base_name: str = "shell") -> List[str]:
        """
        Get flat list of all extension variants
        
        Args:
            base_name: Base filename without extension
            
        Returns:
            Flat list of all extension payloads
        """
        all_payloads = self.generate_all(base_name)
        flat_list = []
        for payloads in all_payloads.values():
            flat_list.extend(payloads)
        return flat_list


if __name__ == "__main__":
    # Test the generator
    generator = ExtensionPayloadGenerator()
    
    print("=== Extension Bypass Payloads ===\n")
    
    payloads = generator.generate_all()
    for technique, files in payloads.items():
        print(f"\n{technique.upper()}:")
        for filename in files:
            print(f"  - {filename}")
    
    print(f"\n\nTotal payloads: {len(generator.get_all_extensions())}")