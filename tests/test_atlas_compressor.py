#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for AtlasCompressor
"""

import pytest
import os
import tempfile
from PIL import Image
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from imagecompresspython.core.atlas_compressor import AtlasCompressor


class TestAtlasCompressor:
    """Test cases for AtlasCompressor"""
    
    def setup_method(self):
        """Setup for each test"""
        self.compressor = AtlasCompressor()
        self.temp_dir = tempfile.mkdtemp()
    
    def teardown_method(self):
        """Cleanup after each test"""
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def create_test_image(self, filename, size=(100, 100), mode='RGBA'):
        """Create a test image"""
        img = Image.new(mode, size, (255, 0, 0, 128))
        path = os.path.join(self.temp_dir, filename)
        img.save(path)
        return path
    
    def test_compress_image_png(self):
        """Test PNG compression"""
        input_path = self.create_test_image('test.png')
        output_path = os.path.join(self.temp_dir, 'compressed.png')
        
        result = self.compressor.compress_image(
            input_path=input_path,
            output_path=output_path,
            quality=95,
            output_format='PNG'
        )
        
        assert result is True
        assert os.path.exists(output_path)
        
        # Check if transparent is preserved
        with Image.open(output_path) as img:
            assert img.mode == 'RGBA'
    
    def test_compress_image_webp(self):
        """Test WebP compression"""
        input_path = self.create_test_image('test.png')
        output_path = os.path.join(self.temp_dir, 'compressed.webp')
        
        result = self.compressor.compress_image(
            input_path=input_path,
            output_path=output_path,
            quality=95,
            output_format='WEBP'
        )
        
        assert result is True
        assert os.path.exists(output_path)
        
        # Check if transparent is preserved
        with Image.open(output_path) as img:
            assert img.mode == 'RGBA'
    
    def test_compress_image_jpeg(self):
        """Test JPEG compression (should lose transparent)"""
        input_path = self.create_test_image('test.png')
        output_path = os.path.join(self.temp_dir, 'compressed.jpg')
        
        result = self.compressor.compress_image(
            input_path=input_path,
            output_path=output_path,
            quality=95,
            output_format='JPEG'
        )
        
        assert result is True
        assert os.path.exists(output_path)
        
        # Check if converted to RGB
        with Image.open(output_path) as img:
            assert img.mode == 'RGB'
    
    def test_spine_optimize(self):
        """Test spine optimization"""
        input_path = self.create_test_image('test.png')
        output_path = os.path.join(self.temp_dir, 'optimized.png')
        
        result = self.compressor.optimize_atlas_for_spine(
            input_path=input_path,
            output_path=output_path,
            quality=95,
            remove_alpha=False
        )
        
        assert result is True
        assert os.path.exists(output_path)
        
        # Check if transparent is preserved
        with Image.open(output_path) as img:
            assert img.mode == 'RGBA'
    
    def test_invalid_input_path(self):
        """Test with invalid input path"""
        result = self.compressor.compress_image(
            input_path='nonexistent.png',
            output_path='output.png'
        )
        
        assert result is False
    
    def test_quality_range(self):
        """Test quality parameter range"""
        input_path = self.create_test_image('test.png')
        output_path = os.path.join(self.temp_dir, 'compressed.png')
        
        # Test minimum quality
        result = self.compressor.compress_image(
            input_path=input_path,
            output_path=output_path,
            quality=0,
            output_format='PNG'
        )
        
        assert result is True
        
        # Test maximum quality
        result = self.compressor.compress_image(
            input_path=input_path,
            output_path=output_path,
            quality=100,
            output_format='PNG'
        )
        
        assert result is True 