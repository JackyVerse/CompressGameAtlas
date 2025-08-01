#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Main entry point for ImageCompressPython
Professional image compression for spine animation atlases
"""

import os
import sys
import argparse
import logging

from ..core.atlas_compressor import AtlasCompressor

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description="Compress image atlas for spine animation - Reduce file size for deployment",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Usage examples:
  # Compress a single atlas file
  python main.py --input atlas.png --output atlas_compressed.jpg --quality 80

  # Batch compress from directory
  python main.py --input-dir ./spine_atlases --output-dir ./compressed --quality 75

  # Optimize specifically for spine atlas
  python main.py --input atlas.png --output atlas_optimized.jpg --spine-optimize --quality 80

  # Compress and resize
  python main.py --input large_atlas.png --output small_atlas.jpg --quality 85 --resize 50
        """
    )
    
    # Input/output parameters
    parser.add_argument("--input", "-i", help="Input image file path")
    parser.add_argument("--output", "-o", help="Output image file path")
    parser.add_argument("--input-dir", help="Input directory containing images")
    parser.add_argument("--output-dir", help="Output directory for compressed images")
    
    # Compression parameters
    parser.add_argument("--quality", "-q", type=int, default=95, 
                       help="Compression quality (0-100, default: 95 - prioritize quality)")
    parser.add_argument("--resize", "-r", type=int, default=100,
                       help="Resize ratio (0-100, default: 100)")
    parser.add_argument("--max-width", type=int, help="Maximum width")
    parser.add_argument("--max-height", type=int, help="Maximum height")
    
    # Format parameters
    parser.add_argument("--format", "-f", default="PNG", 
                       choices=["JPEG", "PNG", "WEBP"], help="Output format (default: PNG - preserve transparency)")
    parser.add_argument("--keep-metadata", action="store_true", 
                       help="Keep metadata")
    
    # Special parameters for spine
    parser.add_argument("--spine-optimize", action="store_true",
                       help="Optimize specifically for spine atlas")
    parser.add_argument("--web-optimize", action="store_true",
                       help="Maximum optimization for web (reduce size more)")
    parser.add_argument("--remove-alpha", action="store_true",
                       help="Remove alpha channel to reduce size")
    parser.add_argument("--max-compression", action="store_true",
                       help="Maximum compression mode (reduce quality to reduce size)")
    
    # Other parameters
    parser.add_argument("--verbose", "-v", action="store_true", help="Show detailed information")
    
    args = parser.parse_args()
    
    # Check input parameters
    if not args.input and not args.input_dir:
        logger.error("Must specify --input or --input-dir")
        parser.print_help()
        sys.exit(1)
    
    if args.input and args.input_dir:
        logger.error("Use either --input OR --input-dir, not both")
        sys.exit(1)
    
    # Setup logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    # Adjust quality if using max-compression
    if args.max_compression:
        args.quality = min(args.quality, 70)  # Reduce quality maximum
        logger.info(f"Maximum compression mode: Reduced quality to {args.quality}")
    
    # Initialize compressor
    compressor = AtlasCompressor()
    
    try:
        # Process single file
        if args.input:
            if not os.path.exists(args.input):
                logger.error(f"Input file does not exist: {args.input}")
                sys.exit(1)
            
            # Create default output path if not specified
            if not args.output:
                name, ext = os.path.splitext(args.input)
                if args.format.upper() == 'JPEG':
                    args.output = f"{name}_compressed.jpg"
                elif args.format.upper() == 'WEBP':
                    args.output = f"{name}_compressed.webp"
                else:
                    args.output = f"{name}_compressed.png"
            
            logger.info(f"Starting compression of file: {args.input}")
            
            if args.web_optimize:
                success = compressor.compress_for_web(
                    args.input, args.output, args.quality,
                    args.max_width, args.max_height, args.remove_alpha
                )
            elif args.spine_optimize:
                success = compressor.optimize_atlas_for_spine(
                    args.input, args.output, args.quality, args.remove_alpha
                )
            else:
                success = compressor.compress_image(
                    args.input, args.output, args.quality, args.resize,
                    args.max_width, args.max_height, output_format=args.format
                )
            
            if success:
                logger.info(f"SUCCESS: {args.output}")
            else:
                logger.error(f"FAILED: {args.input}")
                sys.exit(1)
        
        # Process directory
        elif args.input_dir:
            if not os.path.exists(args.input_dir):
                logger.error(f"Input directory does not exist: {args.input_dir}")
                sys.exit(1)
            
            # Create default output directory if not specified
            if not args.output_dir:
                args.output_dir = args.input_dir + "_compressed"
            
            logger.info(f"Starting compression of directory: {args.input_dir}")
            
            # Compress all images in directory
            stats = compressor.compress_directory(
                args.input_dir, args.output_dir, args.quality, args.resize,
                args.max_width, args.max_height, args.format
            )
            
            # Print final summary
            logger.info("COMPRESSION RESULTS:")
            logger.info(f"   Total files: {stats['total_files']}")
            logger.info(f"   Successful: {stats['successful']}")
            logger.info(f"   Failed: {stats['failed']}")
            logger.info(f"   Overall compression ratio: {stats.get('total_compression', 0):.1f}%")
            logger.info(f"   Original size: {stats['total_original_size']:,} bytes")
            logger.info(f"   Compressed size: {stats['total_compressed_size']:,} bytes")
            logger.info(f"   Space saved: {stats['total_original_size'] - stats['total_compressed_size']:,} bytes")
            logger.info(f"SUCCESS: Results saved to {args.output_dir}")
    
    except KeyboardInterrupt:
        logger.info("Compression interrupted by user")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main() 