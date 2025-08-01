#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ImageCompressPython - A professional image compression tool for spine animation atlases

A Python library for compressing image atlases used in spine animations,
optimized for game development with quality preservation and transparent support.
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your-email@example.com"
__description__ = "Professional image compression for spine animation atlases"

from .core.atlas_compressor import AtlasCompressor
from .utils.image_utils import (
    get_file_info,
    calculate_compression_stats,
    find_image_files,
    generate_report,
    format_file_size
)

__all__ = [
    'AtlasCompressor',
    'get_file_info',
    'calculate_compression_stats', 
    'find_image_files',
    'generate_report',
    'format_file_size'
] 