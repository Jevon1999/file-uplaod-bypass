"""
Test script to verify tool structure and basic functionality
Run this before installing full dependencies
"""

import sys
import os

print("=" * 60)
print("FILE UPLOAD BYPASS TOOL - Structure Verification")
print("=" * 60)

# Check directory structure
base_dir = os.path.dirname(os.path.abspath(__file__))
print(f"\n✓ Base directory: {base_dir}")

required_dirs = [
    'config',
    'src',
    'src/payloads',
    'src/core',
    'src/techniques',
    'src/utils',
    'src/reports',
    'output',
    'tests'
]

print("\nChecking directory structure:")
for dir_path in required_dirs:
    full_path = os.path.join(base_dir, dir_path)
    exists = os.path.exists(full_path)
    status = "✓" if exists else "✗"
    print(f"  {status} {dir_path}")

# Check configuration files
print("\nChecking configuration files:")
config_files = [
    'config/settings.yaml',
    'config/payloads.json'
]

for config_file in config_files:
    full_path = os.path.join(base_dir, config_file)
    exists = os.path.exists(full_path)
    status = "✓" if exists else "✗"
    print(f"  {status} {config_file}")

# Check source files
print("\nChecking source files:")
source_files = [
    'src/main.py',
    'src/payloads/extensions.py',
    'src/payloads/magic_bytes.py',
    'src/payloads/htaccess.py',
    'src/payloads/shells.py',
    'src/utils/request_handler.py'
]

for source_file in source_files:
    full_path = os.path.join(base_dir, source_file)
    exists = os.path.exists(full_path)
    status = "✓" if exists else "✗"
    print(f"  {status} {source_file}")

# Test imports
print("\nTesting module imports:")
sys.path.insert(0, base_dir)

try:
    from src.payloads.extensions import ExtensionPayloadGenerator
    print("  ✓ ExtensionPayloadGenerator")
except Exception as e:
    print(f"  ✗ ExtensionPayloadGenerator: {e}")

try:
    from src.payloads.shells import ShellGenerator
    print("  ✓ ShellGenerator")
except Exception as e:
    print(f"  ✗ ShellGenerator: {e}")

try:
    from src.payloads.magic_bytes import MagicBytesGenerator
    print("  ✓ MagicBytesGenerator")
except Exception as e:
    print(f"  ✗ MagicBytesGenerator: {e}")

try:
    from src.payloads.htaccess import HtaccessGenerator
    print("  ✓ HtaccessGenerator")
except Exception as e:
    print(f"  ✗ HtaccessGenerator: {e}")

# Test payload generation
print("\nTesting payload generation:")
try:
    from src.payloads.shells import ShellGenerator
    shell_gen = ShellGenerator()
    shell = shell_gen.get_basic_shell()
    print(f"  ✓ Basic shell: {shell[:30]}...")
except Exception as e:
    print(f"  ✗ Shell generation: {e}")

try:
    from src.payloads.extensions import ExtensionPayloadGenerator
    ext_gen = ExtensionPayloadGenerator()
    extensions = ext_gen.get_all_extensions()
    print(f"  ✓ Generated {len(extensions)} extension payloads")
except Exception as e:
    print(f"  ✗ Extension generation: {e}")

print("\n" + "=" * 60)
print("Verification complete!")
print("=" * 60)
print("\nNext steps:")
print("  1. Install dependencies: pip install -r requirements.txt")
print("  2. Run the tool: python src/main.py")
print("=" * 60)
