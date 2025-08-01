# ImageCompressPython

A professional Python project for image compression with multiple options, helping reduce file size while maintaining image quality.

## 🚀 Features

- **Single image compression**: Compress a single image file with customizable quality
- **Batch compression**: Compress multiple images at once from a directory
- **Supported formats**: JPEG, PNG, WebP, TIFF
- **Customizable quality**: Adjust compression level from 0-100 (default: 95 - prioritize quality)
- **Preserve transparency**: Automatically preserve alpha channel for PNG and WebP
- **Game optimization**: Specifically designed for spine animation atlases
- **Image resizing**: Change image size by ratio or fixed dimensions

## 📋 System Requirements

- Python 3.7+
- Pillow (PIL)
- argparse (built-in Python)

## 🛠️ Installation

1. Clone repository:
```bash
git clone https://github.com/JackyVerse/CompressGameAtlas.git
cd CompressGameAtlas
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install Pillow
```

## 📖 Usage

### Using from command line

#### Compress a single atlas file (preserve transparency):
```bash
python3 compress_atlas.py --input atlas.png --output compressed_atlas.png --quality 95
```

#### Batch compress from directory:
```bash
python3 compress_atlas.py --input-dir ./spine_atlases --output-dir ./compressed --quality 95
```

#### Compress with WebP (better compression than PNG):
```bash
python3 compress_atlas.py --input atlas.png --output compressed_atlas.webp --quality 95 --format WEBP
```

#### Optimize specifically for spine atlas:
```bash
python3 compress_atlas.py --input atlas.png --output optimized_atlas.png --spine-optimize --quality 95
```

#### Maximum compression for web (reduce size the most):
```bash
python3 compress_atlas.py --input atlas.png --output compressed.webp --format WEBP --quality 70 --max-compression
```

#### Maximum JPEG compression (lose transparency but reduce the most):
```bash
python3 compress_atlas.py --input atlas.png --output compressed.jpg --format JPEG --quality 70 --max-compression --remove-alpha
```

### Using in Python code:

```python
from imagecompresspython import AtlasCompressor

# Initialize compressor
compressor = AtlasCompressor()

# Compress a single file
compressor.compress_image(
    input_path="input.jpg",
    output_path="output.jpg",
    quality=80,
    resize_percent=100
)

# Batch compress
compressor.compress_directory(
    input_dir="./images",
    output_dir="./compressed",
    quality=75
)

# Maximum compression for web
compressor.compress_for_web(
    input_path="atlas.png",
    output_path="atlas_web.webp",
    quality=70,
    remove_alpha=False
)
```

## 📁 Project Structure

```
ImageCompressPython/
├── src/imagecompresspython/
│   ├── core/atlas_compressor.py  # Main image compression module
│   ├── utils/image_utils.py      # Utility functions
│   └── scripts/compress_atlas.py # CLI script
├── compress_atlas.py             # Simple entry point
├── compare_compression.py        # Script to compare compression methods
├── requirements.txt              # Dependencies
├── pyproject.toml               # Modern project configuration
├── setup.py                     # Installation configuration
└── README.md                    # Project documentation
```

## ⚙️ Parameters

| Parameter | Description | Default Value |
|-----------|-------------|---------------|
| `--input` | Input image file path | - |
| `--output` | Output image file path | - |
| `--input-dir` | Input directory containing images | - |
| `--output-dir` | Output directory for compressed images | - |
| `--quality` | Compression quality (0-100) | 95 |
| `--resize` | Resize ratio (0-100) | 100 |
| `--format` | Output format (JPEG, PNG, WebP) | PNG |
| `--keep-metadata` | Keep metadata | False |

## 🔧 Usage Examples

### Example 1: Compress atlas with high quality (preserve transparency)
```bash
python3 compress_atlas.py --input atlas.png --output atlas_compressed.png --quality 95
```

### Example 2: Compress with WebP (better compression than PNG)
```bash
python3 compress_atlas.py --input atlas.png --output atlas_compressed.webp --quality 95 --format WEBP
```

### Example 3: Optimize specifically for spine atlas
```bash
python3 compress_atlas.py --input spine_atlas.png --output optimized_atlas.png --spine-optimize --quality 95
```

### Example 4: Compare compression methods
```bash
python3 compare_compression.py atlas.png
```

## 📊 Performance

- **Size reduction**: 
  - PNG: 20-40% (prioritize quality)
  - WebP: 80-90% (preserve transparency)
  - JPEG: 90-95% (lose transparency)
- **Speed**: Process approximately 10-50 images/second (depending on size)
- **Quality**: Maintain high image quality with quality >= 95
- **Transparency**: Automatically preserve alpha channel for PNG and WebP
- **Game optimization**: Specifically designed for spine animation atlases
- **Maximum compression**: Support maximum compression mode for web deployment

## 🤝 Contributing

All contributions are welcome! Please:

1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is distributed under the MIT License. See the `LICENSE` file for more details.

## 👨‍💻 Author

**Jacky** - [dogiaan91@gmail.com](mailto:dogiaan91@gmail.com)

GitHub: [@JackyVerse](https://github.com/JackyVerse)

## 🙏 Acknowledgments

- [Pillow](https://python-pillow.org/) - Python image processing library
- [Python](https://www.python.org/) - Programming language

## 📞 Support

If you encounter issues or have questions, please:
- Create an issue on GitHub
- Contact via GitHub: [@JackyVerse](https://github.com/JackyVerse)

---

⭐ If this project is helpful, please give us a star! 