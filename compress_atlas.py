#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple CLI script for ImageCompressPython
Usage: python3 compress_atlas.py --input atlas.png --output compressed.png
"""

import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from imagecompresspython.scripts.compress_atlas import main

if __name__ == "__main__":
    main() 