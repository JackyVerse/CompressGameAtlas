# 🚀 Hướng dẫn sử dụng nhanh

## Cài đặt
```bash
pip install Pillow numpy
```

## Sử dụng cơ bản

### 1. Nén atlas đơn lẻ (giữ transparent)
```bash
python3 compress_atlas.py --input your_atlas.png --output compressed_atlas.png
```

### 2. Nén với chất lượng cao
```bash
python3 compress_atlas.py --input atlas.png --output compressed.png --quality 98
```

### 3. Nén hàng loạt
```bash
python3 compress_atlas.py --input-dir ./atlases --output-dir ./compressed
```

### 4. Nén với WebP (nén tốt hơn PNG)
```bash
python3 compress_atlas.py --input atlas.png --output atlas.webp --format WebP
```

### 5. Tối ưu hóa đặc biệt cho spine
```bash
python3 compress_atlas.py --input spine_atlas.png --output optimized.png --spine-optimize
```

### 6. Nén tối đa cho web (giảm dung lượng nhiều nhất)
```bash
python3 compress_atlas.py --input atlas.png --output compressed.webp --format WEBP --quality 70 --max-compression
```

### 7. Nén JPEG tối đa (mất transparent nhưng giảm nhiều nhất)
```bash
python3 compress_atlas.py --input atlas.png --output compressed.jpg --format JPEG --quality 70 --max-compression --remove-alpha
```

## Lưu ý quan trọng

- **Sử dụng `python3`** thay vì `python` (tránh Python 2.7)
- **Mặc định giữ transparent** cho PNG và WebP
- **Chất lượng mặc định: 95** (ưu tiên chất lượng)
- **Định dạng mặc định: PNG** (giữ alpha channel)

## Kết quả mong đợi

### Chế độ thường (ưu tiên chất lượng):
- **PNG**: Giảm 20-30% kích thước, giữ transparent
- **WebP**: Giảm 30-50% kích thước, giữ transparent  
- **JPEG**: Giảm 50-80% kích thước, mất transparent

### Chế độ nén tối đa (ưu tiên dung lượng):
- **PNG**: Giảm 30-40% kích thước, giữ transparent
- **WebP**: Giảm 80-90% kích thước, giữ transparent
- **JPEG**: Giảm 90-95% kích thước, mất transparent

## Ví dụ thực tế

```bash
# Atlas gốc: 10 MB
python3 compress_atlas.py --input-dir ./atlases --output-dir ./compressed --quality 95

# Kết quả so sánh:
# PNG: 7.8 MB (giảm 22%), giữ transparent
# WebP: 1.3 MB (giảm 87%), giữ transparent  
# JPEG: 689 KB (giảm 93%), mất transparent
``` 