#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script to compare different compression methods
"""

import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from imagecompresspython.core.atlas_compressor import AtlasCompressor
from imagecompresspython.utils.image_utils import get_file_info, format_file_size

def compare_compression_methods(input_file, output_dir="compression_comparison"):
    """Compare different compression methods"""
    
    if not os.path.exists(input_file):
        print(f"ERROR: File does not exist: {input_file}")
        return
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Get original file information
    original_info = get_file_info(input_file)
    original_size = original_info['size_bytes']
    
    print(f"FILE: {input_file}")
    print(f"   Size: {format_file_size(original_size)}")
    print(f"   Resolution: {original_info['width']}x{original_info['height']}")
    print(f"   Has transparency: {original_info['has_alpha']}")
    print()
    
    compressor = AtlasCompressor()
    results = []
    
    # Test 1: PNG normal (prioritize quality)
    print("TEST 1: PNG normal (prioritize quality)")
    output_png = os.path.join(output_dir, "compressed_png.png")
    success = compressor.compress_image(
        input_path=input_file,
        output_path=output_png,
        quality=95,
        output_format='PNG'
    )
    
    if success:
        png_size = os.path.getsize(output_png)
        png_ratio = (1 - png_size / original_size) * 100
        results.append(("PNG (95%)", png_size, png_ratio, "Preserve transparency"))
        print(f"   RESULT: {format_file_size(png_size)} (reduced {png_ratio:.1f}%)")
    else:
        print("   FAILED")
    
    # Test 2: PNG maximum compression
    print("\nTEST 2: PNG maximum compression")
    output_png_max = os.path.join(output_dir, "compressed_png_max.png")
    success = compressor.compress_image(
        input_path=input_file,
        output_path=output_png_max,
        quality=70,
        output_format='PNG'
    )
    
    if success:
        png_max_size = os.path.getsize(output_png_max)
        png_max_ratio = (1 - png_max_size / original_size) * 100
        results.append(("PNG (70%)", png_max_size, png_max_ratio, "Preserve transparency"))
        print(f"   RESULT: {format_file_size(png_max_size)} (reduced {png_max_ratio:.1f}%)")
    else:
        print("   FAILED")
    
    # Test 3: WebP normal
    print("\nTEST 3: WebP normal")
    output_webp = os.path.join(output_dir, "compressed_webp.webp")
    success = compressor.compress_image(
        input_path=input_file,
        output_path=output_webp,
        quality=95,
        output_format='WEBP'
    )
    
    if success:
        webp_size = os.path.getsize(output_webp)
        webp_ratio = (1 - webp_size / original_size) * 100
        results.append(("WebP (95%)", webp_size, webp_ratio, "Preserve transparency"))
        print(f"   RESULT: {format_file_size(webp_size)} (reduced {webp_ratio:.1f}%)")
    else:
        print("   FAILED")
    
    # Test 4: WebP maximum compression
    print("\nTEST 4: WebP maximum compression")
    output_webp_max = os.path.join(output_dir, "compressed_webp_max.webp")
    success = compressor.compress_image(
        input_path=input_file,
        output_path=output_webp_max,
        quality=70,
        output_format='WEBP'
    )
    
    if success:
        webp_max_size = os.path.getsize(output_webp_max)
        webp_max_ratio = (1 - webp_max_size / original_size) * 100
        results.append(("WebP (70%)", webp_max_size, webp_max_ratio, "Preserve transparency"))
        print(f"   RESULT: {format_file_size(webp_max_size)} (reduced {webp_max_ratio:.1f}%)")
    else:
        print("   FAILED")
    
    # Test 5: JPEG maximum compression
    print("\nTEST 5: JPEG maximum compression")
    output_jpeg = os.path.join(output_dir, "compressed_jpeg.jpg")
    success = compressor.compress_image(
        input_path=input_file,
        output_path=output_jpeg,
        quality=70,
        output_format='JPEG'
    )
    
    if success:
        jpeg_size = os.path.getsize(output_jpeg)
        jpeg_ratio = (1 - jpeg_size / original_size) * 100
        results.append(("JPEG (70%)", jpeg_size, jpeg_ratio, "Lose transparency"))
        print(f"   RESULT: {format_file_size(jpeg_size)} (reduced {jpeg_ratio:.1f}%)")
    else:
        print("   FAILED")
    
    # Display comparison table
    print("\n" + "=" * 80)
    print("COMPRESSION METHODS COMPARISON")
    print("=" * 80)
    print(f"{'Method':<15} {'Size':<12} {'Reduction':<10} {'Notes':<20}")
    print("-" * 80)
    
    # Sort by compression ratio
    results.sort(key=lambda x: x[2], reverse=True)
    
    for method, size, ratio, note in results:
        print(f"{method:<15} {format_file_size(size):<12} {ratio:>8.1f}% {note:<20}")
    
    print("-" * 80)
    print(f"{'Original':<15} {format_file_size(original_size):<12} {'0.0%':<10} {'-':<20}")
    
    # Recommendations
    print("\nRECOMMENDATIONS:")
    if results:
        best_method, best_size, best_ratio, best_note = results[0]
        print(f"   BEST OVERALL: {best_method} (reduced {best_ratio:.1f}%)")
        
        # Find best method that preserves transparency
        transparent_methods = [r for r in results if "Preserve transparency" in r[3]]
        if transparent_methods:
            best_transparent = transparent_methods[0]
            print(f"   BEST WITH TRANSPARENCY: {best_transparent[0]} (reduced {best_transparent[2]:.1f}%)")
    
    print(f"\nResults saved to: {output_dir}")

def main():
    """Main function"""
    if len(sys.argv) < 2:
        print("Usage: python3 compare_compression.py <image_file>")
        print("Example: python3 compare_compression.py spine_atlases/9799_bigwin.png")
        return
    
    input_file = sys.argv[1]
    compare_compression_methods(input_file)

if __name__ == "__main__":
    main() 