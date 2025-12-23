"""
Installation script for llama-cpp-python with CUDA support.
This uses pre-built wheels to avoid build errors on Windows.
"""

import subprocess
import sys

def run_command(cmd):
    """Run a command and print output."""
    print(f"\n{'='*60}")
    print(f"Running: {cmd}")
    print('='*60)
    result = subprocess.run(cmd, shell=True, capture_output=False, text=True)
    return result.returncode

def main():
    commands = [
        # Install llama-cpp-python with CUDA support using pre-built wheels
        "pip install llama-cpp-python --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cu122",

        # Install huggingface_hub (not 'hugging_face')
        "pip install huggingface_hub",

        # Install numpy
        "pip install numpy",

        # Verify installations
        "pip list | findstr \"llama-cpp-python numpy huggingface\"",
    ]

    for cmd in commands:
        returncode = run_command(cmd)
        if returncode != 0 and "findstr" not in cmd:
            print(f"\n❌ Command failed with exit code {returncode}")
            sys.exit(1)

    print("\n" + "="*60)
    print("✅ Installation completed successfully!")
    print("="*60)

if __name__ == "__main__":
    main()
