# 📚 Tài liệu ImageCompressPython

## Tổng quan

ImageCompressPython là một thư viện Python chuyên nghiệp để nén hình ảnh atlas cho spine animation, được thiết kế đặc biệt cho game development.

## Cài đặt

```bash
pip install imagecompresspython
```

## Sử dụng cơ bản

### Import thư viện

```python
from imagecompresspython import AtlasCompressor
from imagecompresspython import get_file_info, format_file_size
```

### Nén file đơn lẻ

```python
compressor = AtlasCompressor()

# Nén với PNG (giữ transparent)
success = compressor.compress_image(
    input_path="atlas.png",
    output_path="compressed.png",
    quality=95,
    output_format='PNG'
)

# Nén với WebP (nén tốt hơn)
success = compressor.compress_image(
    input_path="atlas.png", 
    output_path="compressed.webp",
    quality=95,
    output_format='WEBP'
)
```

### Nén hàng loạt

```python
stats = compressor.compress_directory(
    input_dir="./atlases",
    output_dir="./compressed",
    quality=95,
    output_format='PNG'
)

print(f"Đã nén {stats['successful']}/{stats['total_files']} files")
```

### Tối ưu hóa spine atlas

```python
success = compressor.optimize_atlas_for_spine(
    input_path="spine_atlas.png",
    output_path="optimized.png",
    quality=95,
    remove_alpha=False  # Giữ transparent
)
```

## Command Line Interface

### Cài đặt script

```bash
pip install imagecompresspython
```

### Sử dụng

```bash
# Nén file đơn lẻ
compress-atlas --input atlas.png --output compressed.png

# Nén hàng loạt
compress-atlas --input-dir ./atlases --output-dir ./compressed

# Tối ưu hóa spine
compress-atlas --input spine_atlas.png --spine-optimize --quality 95
```

## API Reference

### AtlasCompressor

#### compress_image()

```python
compress_image(
    input_path: str,
    output_path: str,
    quality: int = 95,
    resize_percent: int = 100,
    max_width: Optional[int] = None,
    max_height: Optional[int] = None,
    output_format: str = 'PNG'
) -> bool
```

#### compress_directory()

```python
compress_directory(
    input_dir: str,
    output_dir: str,
    quality: int = 95,
    resize_percent: int = 100,
    max_width: Optional[int] = None,
    max_height: Optional[int] = None,
    output_format: str = 'PNG'
) -> dict
```

#### optimize_atlas_for_spine()

```python
optimize_atlas_for_spine(
    input_path: str,
    output_path: str,
    quality: int = 95,
    remove_alpha: bool = False
) -> bool
```

### Utility Functions

#### get_file_info()

```python
get_file_info(file_path: str) -> Dict
```

#### format_file_size()

```python
format_file_size(size_bytes: int) -> str
```

#### generate_report()

```python
generate_report(stats: Dict, output_file: str = None) -> str
```

## Ví dụ nâng cao

### Tạo báo cáo nén

```python
from imagecompresspython import generate_report

stats = {
    'total_files': 10,
    'successful': 9,
    'failed': 1,
    'total_original_size': 50 * 1024 * 1024,
    'total_compressed_size': 15 * 1024 * 1024
}

report = generate_report(stats, "compression_report.txt")
print(report)
```

### Kiểm tra thông tin file

```python
from imagecompresspython import get_file_info, format_file_size

info = get_file_info("atlas.png")
print(f"Kích thước: {format_file_size(info['size_bytes'])}")
print(f"Độ phân giải: {info['width']}x{info['height']}")
print(f"Định dạng: {info['format']}")
print(f"Có transparent: {info['has_alpha']}")
```

## Troubleshooting

### Lỗi thường gặp

1. **File không tồn tại**: Kiểm tra đường dẫn file đầu vào
2. **Không có quyền ghi**: Kiểm tra quyền thư mục đầu ra
3. **Định dạng không hỗ trợ**: Chỉ hỗ trợ PNG, JPEG, WebP, TIFF

### Debug mode

```bash
compress-atlas --input atlas.png --output compressed.png --verbose
```

## Contributing

Xem [CONTRIBUTING.md](../CONTRIBUTING.md) để biết cách đóng góp. 