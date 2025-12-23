"""
Hugging Face Login Solution
============================

The 'huggingface_cli' command doesn't work because the new CLI uses 'hf' instead.
However, the easiest solution is to use the Python API directly.

Option 1: Interactive Login (Recommended - use this in your notebook)
----------------------------------------------------------------------
"""

from huggingface_hub import login

# This will prompt you for your token
login()

# Or if you have your token, you can pass it directly:
# login(token="your_hf_token_here")

"""
Option 2: Using the new 'hf' CLI from command line
---------------------------------------------------
The installation output showed that the new CLI is available at:
C:\Users\sozha\.local\bin\hf.exe

To use it, run in a new cell:
!hf auth login

Or from a regular terminal (not in notebook):
hf auth login


Option 3: Set token as environment variable
--------------------------------------------
You can also set your token as an environment variable in your notebook:
"""

import os
# os.environ['HF_TOKEN'] = 'your_hf_token_here'

"""
Where to get your token:
------------------------
1. Go to https://huggingface.co/settings/tokens
2. Create a new token (or copy an existing one)
3. Use it in one of the methods above


For your notebook, I recommend adding this cell:
------------------------------------------------
"""
# Cell to add to your notebook:
# from huggingface_hub import login
# login()  # This will prompt you to paste your token
