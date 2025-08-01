#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ImageCompressPython - Professional image compression for spine animation atlases
"""

import os
import logging
from typing import Optional, Dict, Any
from PIL import Image

logger = logging.getLogger(__name__)

class AtlasCompressor:
    """Professional image compressor for spine animation atlases"""
    
    def __init__(self):
        self.supported_formats = ['.png', '.jpg', '.jpeg', '.webp', '.tiff', '.bmp']
    
    def compress_image(self, 
                      input_path: str, 
                      output_path: str, 
                      quality: int = 95,  # Increased default quality
                      resize_percent: int = 100,
                      max_width: Optional[int] = None,
                      max_height: Optional[int] = None,
                      keep_metadata: bool = False,
                      output_format: str = 'PNG') -> bool:  # Changed default to PNG
        """
        Compress a single image file
        
        Args:
            input_path: Input file path
            output_path: Output file path
            quality: Compression quality (0-100, default: 95 - prioritize quality)
            resize_percent: Resize ratio (0-100, default: 100)
            max_width: Maximum width
            max_height: Maximum height
            keep_metadata: Keep metadata
            output_format: Output format (PNG, JPEG, WebP)
            
        Returns:
            bool: True if successful
        """
        try:
            # Open image
            with Image.open(input_path) as img:
                original_size = os.path.getsize(input_path)
                original_width, original_height = img.size
                
                # Preserve alpha channel for PNG and WebP
                if output_format.upper() == 'PNG':
                    if img.mode not in ('RGBA', 'LA'):
                        img = img.convert('RGBA')
                elif output_format.upper() == 'WEBP':
                    if img.mode not in ('RGBA', 'LA'):
                        img = img.convert('RGBA')
                # Convert to RGB for JPEG only
                elif output_format.upper() == 'JPEG' and img.mode in ('RGBA', 'LA', 'P'):
                    # Create white background for images with alpha channel
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                    img = background
                elif output_format.upper() == 'JPEG':
                    img = img.convert('RGB')
                
                # Resize image if needed
                if resize_percent != 100:
                    new_width = int(original_width * resize_percent / 100)
                    new_height = int(original_height * resize_percent / 100)
                    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                    logger.info(f"Resized from {original_width}x{original_height} to {new_width}x{new_height}")
                
                # Resize according to maximum dimensions if specified
                if max_width or max_height:
                    img = self._resize_with_constraints(img, max_width, max_height)
                
                # Prepare save parameters
                save_kwargs = {'optimize': True}
                
                # Add parameters for WebP
                if output_format.upper() == 'WEBP':
                    save_kwargs['method'] = 6  # Best compression method
                    save_kwargs['lossless'] = False
                    save_kwargs['quality'] = quality
                
                # Add parameters for PNG - optimize for size
                elif output_format.upper() == 'PNG':
                    save_kwargs = {
                        'optimize': True, 
                        'compress_level': 9,  # Increase compress level to reduce size
                        'pnginfo': None,  # Don't add metadata to reduce size
                        'bits': 8  # Reduce bit depth if possible
                    }
                
                # Add parameters for JPEG
                elif output_format.upper() == 'JPEG':
                    save_kwargs['quality'] = quality
                    save_kwargs['optimize'] = True
                
                # Save image
                img.save(output_path, format=output_format, **save_kwargs)
                
                # Calculate results
                compressed_size = os.path.getsize(output_path)
                compression_ratio = (1 - compressed_size / original_size) * 100
                
                logger.info(f"Compressed: {input_path} -> {output_path}")
                logger.info(f"Size: {original_size:,} bytes -> {compressed_size:,} bytes")
                logger.info(f"Compression: {compression_ratio:.1f}% reduction")
                
                return True
                
        except Exception as e:
            logger.error(f"Error compressing {input_path}: {str(e)}")
            return False
    
    def _resize_with_constraints(self, img: Image.Image, max_width: Optional[int], max_height: Optional[int]) -> Image.Image:
        """Resize image with size constraints"""
        width, height = img.size
        
        if max_width and width > max_width:
            ratio = max_width / width
            height = int(height * ratio)
            width = max_width
            
        if max_height and height > max_height:
            ratio = max_height / height
            width = int(width * ratio)
            height = max_height
            
        if width != img.size[0] or height != img.size[1]:
            img = img.resize((width, height), Image.Resampling.LANCZOS)
            logger.info(f"Resized to {width}x{height}")
            
        return img
    
    def compress_directory(self, 
                          input_dir: str, 
                          output_dir: str, 
                          quality: int = 95,  # Increased default quality
                          resize_percent: int = 100,
                          max_width: Optional[int] = None,
                          max_height: Optional[int] = None,
                          output_format: str = 'PNG') -> dict:  # Changed default to PNG
        """
        Compress all images in a directory
        
        Returns:
            dict: Compression statistics
        """
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        stats = {
            'total_files': 0,
            'successful': 0,
            'failed': 0,
            'total_original_size': 0,
            'total_compressed_size': 0
        }
        
        # Find all image files
        image_files = []
        for root, dirs, files in os.walk(input_dir):
            for file in files:
                if any(file.lower().endswith(ext) for ext in self.supported_formats):
                    image_files.append(os.path.join(root, file))
        
        logger.info(f"Found {len(image_files)} image files to compress")
        
        for input_path in image_files:
            # Create output path
            rel_path = os.path.relpath(input_path, input_dir)
            output_path = os.path.join(output_dir, rel_path)
            
            # Create output directory if needed
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # Change extension if format is different
            if output_format.upper() != 'PNG':
                name, _ = os.path.splitext(output_path)
                output_path = f"{name}.{output_format.lower()}"
            
            stats['total_files'] += 1
            
            # Compress image
            if self.compress_image(
                input_path, output_path, quality, resize_percent, 
                max_width, max_height, output_format=output_format
            ):
                stats['successful'] += 1
                stats['total_original_size'] += os.path.getsize(input_path)
                stats['total_compressed_size'] += os.path.getsize(output_path)
            else:
                stats['failed'] += 1
        
        # Calculate overall compression ratio
        if stats['total_original_size'] > 0:
            total_compression = (1 - stats['total_compressed_size'] / stats['total_original_size']) * 100
            logger.info(f"Total compression: {total_compression:.1f}%")
            logger.info(f"Original size: {stats['total_original_size']:,} bytes")
            logger.info(f"Compressed size: {stats['total_compressed_size']:,} bytes")
            logger.info(f"Space saved: {stats['total_original_size'] - stats['total_compressed_size']:,} bytes")
            
            # Print summary
            logger.info("COMPRESSION SUMMARY:")
            logger.info(f"   Total files: {stats['total_files']}")
            logger.info(f"   Successful: {stats['successful']}")
            logger.info(f"   Failed: {stats['failed']}")
            logger.info(f"   Overall compression ratio: {total_compression:.1f}%")
            logger.info(f"   Original size: {stats['total_original_size']:,} bytes")
            logger.info(f"   Compressed size: {stats['total_compressed_size']:,} bytes")
            logger.info(f"   Space saved: {stats['total_original_size'] - stats['total_compressed_size']:,} bytes")
        
        return stats
    
    def optimize_atlas_for_spine(self, 
                                input_path: str, 
                                output_path: str,
                                quality: int = 95,  # Increased default quality
                                remove_alpha: bool = False) -> bool:
        """
        Optimize atlas specifically for spine animation
        
        Args:
            input_path: Input file path
            output_path: Output file path
            quality: Compression quality (0-100)
            remove_alpha: Remove alpha channel to reduce size
            
        Returns:
            bool: True if successful
        """
        try:
            with Image.open(input_path) as img:
                original_size = os.path.getsize(input_path)
                
                # Remove alpha channel if requested
                if remove_alpha and img.mode in ('RGBA', 'LA'):
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    background.paste(img, mask=img.split()[-1])
                    img = background
                
                # Optimize for game - optimize for size
                if output_path.lower().endswith('.jpg') or output_path.lower().endswith('.jpeg'):
                    save_kwargs = {
                        'quality': quality,
                        'optimize': True,
                        'progressive': True  # Progressive JPEG for web
                    }
                else:
                    # PNG or WebP - optimize for size
                    save_kwargs = {
                        'optimize': True,
                        'compress_level': 9  # Increase compress to reduce size
                    }
                
                img.save(output_path, **save_kwargs)
                
                compressed_size = os.path.getsize(output_path)
                compression_ratio = (1 - compressed_size / original_size) * 100
                
                logger.info(f"Spine optimized: {compression_ratio:.1f}% reduction")
                logger.info(f"Size: {original_size:,} bytes -> {compressed_size:,} bytes")
                
                return True
                
        except Exception as e:
            logger.error(f"Error optimizing spine atlas {input_path}: {str(e)}")
            return False

    def compress_for_web(self, 
                        input_path: str, 
                        output_path: str,
                        quality: int = 85,
                        max_width: Optional[int] = None,
                        max_height: Optional[int] = None,
                        remove_alpha: bool = True) -> bool:
        """
        Maximum compression for web - reduce file size as much as possible
        
        Args:
            input_path: Input file path
            output_path: Output file path
            quality: Compression quality (lower to reduce size)
            max_width: Maximum width
            max_height: Maximum height
            remove_alpha: Remove alpha channel to reduce size
            
        Returns:
            bool: True if successful
        """
        try:
            with Image.open(input_path) as img:
                original_size = os.path.getsize(input_path)
                
                # Resize if needed
                if max_width or max_height:
                    img = self._resize_with_constraints(img, max_width, max_height)
                
                # Remove alpha channel if requested
                if remove_alpha and img.mode in ('RGBA', 'LA'):
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    background.paste(img, mask=img.split()[-1])
                    img = background
                
                # Maximum optimization for web
                if output_path.lower().endswith('.png'):
                    # PNG with maximum compression
                    save_kwargs = {
                        'optimize': True,
                        'compress_level': 9,
                        'pnginfo': None,
                        'bits': 8
                    }
                elif output_path.lower().endswith('.webp'):
                    # WebP with maximum compression
                    save_kwargs = {
                        'method': 6,
                        'quality': quality,
                        'lossless': False,
                        'exact': False
                    }
                else:
                    # JPEG with maximum compression
                    save_kwargs = {
                        'quality': quality,
                        'optimize': True,
                        'progressive': True
                    }
                
                img.save(output_path, **save_kwargs)
                
                compressed_size = os.path.getsize(output_path)
                compression_ratio = (1 - compressed_size / original_size) * 100
                
                logger.info(f"Web optimized: {compression_ratio:.1f}% reduction")
                logger.info(f"Size: {original_size:,} bytes -> {compressed_size:,} bytes")
                
                return True
                
        except Exception as e:
            logger.error(f"Error in web compression {input_path}: {str(e)}")
            return False

def main():
    """Entry point for command line"""
    import argparse
    
    parser = argparse.ArgumentParser(description="ImageCompressPython - Professional image compression")
    parser.add_argument("input", help="Input image file")
    parser.add_argument("output", help="Output image file")
    parser.add_argument("--quality", "-q", type=int, default=95, help="Compression quality (0-100)")
    parser.add_argument("--format", "-f", choices=['PNG', 'JPEG', 'WEBP'], default='PNG', help="Output format")
    
    args = parser.parse_args()
    
    compressor = AtlasCompressor()
    success = compressor.compress_image(args.input, args.output, args.quality, output_format=args.format)
    
    if success:
        print(f"SUCCESS: {args.output}")
    else:
        print(f"FAILED: {args.input}")
        exit(1)

if __name__ == "__main__":
    main()