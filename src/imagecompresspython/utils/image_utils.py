#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Utility functions for ImageCompressPython
"""

import os
import json
import hashlib
from typing import Dict, List, Tuple, Optional
from PIL import Image
import logging

# Add parent directory to path for imports
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

logger = logging.getLogger(__name__)

def get_file_info(file_path: str) -> Dict:
    """
    Get detailed information about an image file
    
    Args:
        file_path: File path
        
    Returns:
        Dict containing file information
    """
    try:
        with Image.open(file_path) as img:
            file_size = os.path.getsize(file_path)
            width, height = img.size
            format_name = img.format
            mode = img.mode
            
            return {
                'path': file_path,
                'size_bytes': file_size,
                'size_mb': file_size / (1024 * 1024),
                'width': width,
                'height': height,
                'format': format_name,
                'mode': mode,
                'has_alpha': mode in ('RGBA', 'LA', 'P')
            }
    except Exception as e:
        logger.error(f"Error getting file info for {file_path}: {str(e)}")
        return None

def calculate_compression_stats(original_path: str, compressed_path: str) -> Dict:
    """
    Calculate compression statistics
    
    Args:
        original_path: Original file path
        compressed_path: Compressed file path
        
    Returns:
        Dict containing compression statistics
    """
    try:
        original_size = os.path.getsize(original_path)
        compressed_size = os.path.getsize(compressed_path)
        
        compression_ratio = (1 - compressed_size / original_size) * 100
        bytes_saved = original_size - compressed_size
        
        return {
            'original_size': original_size,
            'compressed_size': compressed_size,
            'compression_ratio': compression_ratio,
            'bytes_saved': bytes_saved,
            'mb_saved': bytes_saved / (1024 * 1024)
        }
    except Exception as e:
        logger.error(f"Error calculating compression stats: {str(e)}")
        return None

def find_image_files(directory: str, recursive: bool = True) -> List[str]:
    """
    Find all image files in a directory
    
    Args:
        directory: Directory to search
        recursive: Search recursively in subdirectories
        
    Returns:
        List of image file paths
    """
    image_extensions = {'.png', '.jpg', '.jpeg', '.webp', '.tiff', '.bmp', '.gif'}
    image_files = []
    
    if recursive:
        for root, dirs, files in os.walk(directory):
            for file in files:
                if any(file.lower().endswith(ext) for ext in image_extensions):
                    image_files.append(os.path.join(root, file))
    else:
        for file in os.listdir(directory):
            if any(file.lower().endswith(ext) for ext in image_extensions):
                image_files.append(os.path.join(directory, file))
    
    return sorted(image_files)

def create_output_directory(output_path: str) -> bool:
    """
    Create output directory if it doesn't exist
    
    Args:
        output_path: Output directory path
        
    Returns:
        bool: True if successful
    """
    try:
        os.makedirs(output_path, exist_ok=True)
        return True
    except Exception as e:
        logger.error(f"Error creating output directory {output_path}: {str(e)}")
        return False

def generate_report(stats: Dict, output_file: str = None) -> str:
    """
    Generate a detailed compression report
    
    Args:
        stats: Compression statistics
        output_file: Output file path (optional)
        
    Returns:
        str: Report content
    """
    report_lines = []
    report_lines.append("=" * 60)
    report_lines.append("COMPRESSION REPORT")
    report_lines.append("=" * 60)
    report_lines.append("")
    
    # Summary
    report_lines.append("SUMMARY:")
    report_lines.append(f"  Total files processed: {stats.get('total_files', 0)}")
    report_lines.append(f"  Successful compressions: {stats.get('successful', 0)}")
    report_lines.append(f"  Failed compressions: {stats.get('failed', 0)}")
    report_lines.append("")
    
    # Size information
    original_size = stats.get('total_original_size', 0)
    compressed_size = stats.get('total_compressed_size', 0)
    
    if original_size > 0:
        compression_ratio = (1 - compressed_size / original_size) * 100
        bytes_saved = original_size - compressed_size
        
        report_lines.append("SIZE INFORMATION:")
        report_lines.append(f"  Original total size: {format_file_size(original_size)}")
        report_lines.append(f"  Compressed total size: {format_file_size(compressed_size)}")
        report_lines.append(f"  Space saved: {format_file_size(bytes_saved)}")
        report_lines.append(f"  Compression ratio: {compression_ratio:.1f}%")
        report_lines.append("")
    
    # Performance metrics
    if 'processing_time' in stats:
        report_lines.append("PERFORMANCE:")
        report_lines.append(f"  Processing time: {stats['processing_time']:.2f} seconds")
        if stats.get('total_files', 0) > 0:
            avg_time = stats['processing_time'] / stats['total_files']
            report_lines.append(f"  Average time per file: {avg_time:.2f} seconds")
        report_lines.append("")
    
    # Recommendations
    report_lines.append("RECOMMENDATIONS:")
    if compression_ratio < 20:
        report_lines.append("  Consider using WebP format for better compression")
        report_lines.append("  Try reducing quality to 70-80 for more compression")
    elif compression_ratio > 80:
        report_lines.append("  Excellent compression achieved!")
        report_lines.append("  Consider checking image quality")
    else:
        report_lines.append("  Good compression achieved")
        report_lines.append("  Balance between size and quality maintained")
    
    report_content = "\n".join(report_lines)
    
    # Save to file if specified
    if output_file:
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(report_content)
            logger.info(f"Report saved to: {output_file}")
        except Exception as e:
            logger.error(f"Error saving report to {output_file}: {str(e)}")
    
    return report_content

def validate_image_file(file_path: str) -> bool:
    """
    Validate if a file is a valid image
    
    Args:
        file_path: File path to validate
        
    Returns:
        bool: True if valid image
    """
    try:
        with Image.open(file_path) as img:
            img.verify()
        return True
    except Exception:
        return False

def get_optimal_quality(file_size_mb: float, target_size_mb: float) -> int:
    """
    Calculate optimal quality setting for target file size
    
    Args:
        file_size_mb: Current file size in MB
        target_size_mb: Target file size in MB
        
    Returns:
        int: Optimal quality setting (0-100)
    """
    if file_size_mb <= target_size_mb:
        return 95  # Already small enough
    
    # Simple heuristic for quality estimation
    ratio = target_size_mb / file_size_mb
    
    if ratio > 0.8:
        return 90
    elif ratio > 0.6:
        return 80
    elif ratio > 0.4:
        return 70
    elif ratio > 0.2:
        return 60
    else:
        return 50

def create_backup(original_path: str, backup_dir: str = "backup") -> str:
    """
    Create a backup of the original file
    
    Args:
        original_path: Original file path
        backup_dir: Backup directory
        
    Returns:
        str: Backup file path
    """
    try:
        os.makedirs(backup_dir, exist_ok=True)
        
        filename = os.path.basename(original_path)
        name, ext = os.path.splitext(filename)
        backup_path = os.path.join(backup_dir, f"{name}_backup{ext}")
        
        import shutil
        shutil.copy2(original_path, backup_path)
        
        logger.info(f"Backup created: {backup_path}")
        return backup_path
        
    except Exception as e:
        logger.error(f"Error creating backup: {str(e)}")
        return None

def format_file_size(size_bytes: int) -> str:
    """
    Format file size in human readable format
    
    Args:
        size_bytes: Size in bytes
        
    Returns:
        str: Formatted size string
    """
    if size_bytes < 1024:
        return f"{size_bytes} bytes"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.1f} GB"