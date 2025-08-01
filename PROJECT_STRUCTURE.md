# 📁 Cấu trúc dự án ImageCompressPython

## Tổng quan

Dự án được tổ chức theo chuẩn Python package chuyên nghiệp với cấu trúc rõ ràng và dễ bảo trì.

```
ImageCompressPython/
├── 📁 src/                          # Source code chính
│   └── 📁 imagecompresspython/      # Package chính
│       ├── 📁 core/                 # Core functionality
│       │   ├── __init__.py
│       │   └── atlas_compressor.py  # AtlasCompressor class
│       ├── 📁 utils/                # Utility functions
│       │   ├── __init__.py
│       │   └── image_utils.py       # Image utility functions
│       ├── 📁 scripts/              # Command line scripts
│       │   ├── __init__.py
│       │   └── compress_atlas.py    # CLI script
│       └── __init__.py              # Package init
├── 📁 tests/                        # Unit tests
│   ├── __init__.py
│   └── test_atlas_compressor.py     # Tests cho AtlasCompressor
├── 📁 docs/                         # Tài liệu
│   └── README.md                    # API documentation
├── 📁 examples/                     # Ví dụ sử dụng
│   └── basic_usage.py               # Ví dụ cơ bản
├── 📁 scripts/                      # Scripts bổ sung (empty)
├── 📄 compress_atlas.py             # CLI script đơn giản
├── 📄 setup.py                      # Setup script (legacy)
├── 📄 pyproject.toml                # Modern Python project config
├── 📄 requirements.txt              # Dependencies
├── 📄 README.md                     # Main documentation
├── 📄 QUICK_START.md                # Hướng dẫn nhanh
├── 📄 CONTRIBUTING.md               # Hướng dẫn đóng góp
├── 📄 MANIFEST.in                   # Package manifest
├── 📄 .gitignore                    # Git ignore rules
└── 📄 PROJECT_STRUCTURE.md          # File này
```

## Chi tiết từng thư mục

### 📁 `src/imagecompresspython/`

Package chính chứa tất cả code logic:

#### 📁 `core/`
- **`atlas_compressor.py`**: Class chính `AtlasCompressor` với các phương thức:
  - `compress_image()`: Nén file đơn lẻ
  - `compress_directory()`: Nén hàng loạt
  - `optimize_atlas_for_spine()`: Tối ưu hóa spine atlas

#### 📁 `utils/`
- **`image_utils.py`**: Các utility functions:
  - `get_file_info()`: Lấy thông tin file
  - `calculate_compression_stats()`: Tính toán thống kê
  - `generate_report()`: Tạo báo cáo
  - `format_file_size()`: Format kích thước file

#### 📁 `scripts/`
- **`compress_atlas.py`**: Command line interface chính

### 📁 `tests/`
Unit tests cho tất cả functionality:
- **`test_atlas_compressor.py`**: Tests cho AtlasCompressor

### 📁 `docs/`
Tài liệu chi tiết:
- **`README.md`**: API documentation và hướng dẫn sử dụng

### 📁 `examples/`
Ví dụ sử dụng:
- **`basic_usage.py`**: Ví dụ cơ bản cho người mới

## Cách sử dụng

### 1. Sử dụng như library

```python
# Import package
from imagecompresspython import AtlasCompressor

# Sử dụng
compressor = AtlasCompressor()
compressor.compress_image("input.png", "output.png")
```

### 2. Sử dụng CLI

```bash
# Sử dụng script đơn giản
python3 compress_atlas.py --input atlas.png --output compressed.png

# Hoặc sau khi cài đặt package
compress-atlas --input atlas.png --output compressed.png
```

### 3. Development

```bash
# Cài đặt development dependencies
pip install -e ".[dev]"

# Chạy tests
pytest

# Format code
black src/ tests/

# Type checking
mypy src/
```

## Cấu hình dự án

### 📄 `pyproject.toml`
- Cấu hình hiện đại cho Python package
- Build system, dependencies, development tools
- Black, pytest, mypy configuration

### 📄 `setup.py`
- Setup script legacy (backup)
- Entry points cho console scripts

### 📄 `requirements.txt`
- Dependencies cơ bản: Pillow, numpy

### 📄 `.gitignore`
- Git ignore rules chuyên nghiệp
- Loại bỏ file tạm, cache, build artifacts

## Quy tắc đặt tên

- **Files**: snake_case (ví dụ: `atlas_compressor.py`)
- **Classes**: PascalCase (ví dụ: `AtlasCompressor`)
- **Functions**: snake_case (ví dụ: `compress_image`)
- **Constants**: UPPER_CASE (ví dụ: `SUPPORTED_FORMATS`)

## Import conventions

```python
# Internal imports (relative)
from ..core.atlas_compressor import AtlasCompressor

# External imports (absolute)
from PIL import Image
import numpy as np

# Standard library imports
import os
import sys
from typing import Optional, Dict
```

## Testing strategy

- **Unit tests**: Mỗi function/class có test riêng
- **Integration tests**: Test toàn bộ workflow
- **Mock objects**: Sử dụng cho external dependencies
- **Coverage**: Đảm bảo >80% code coverage

## Documentation

- **Docstrings**: Tất cả functions/classes có docstrings
- **Type hints**: Sử dụng type hints cho tất cả parameters
- **Examples**: Ví dụ sử dụng trong docstrings
- **API docs**: Tài liệu chi tiết trong `docs/`

## Deployment

### Local development
```bash
pip install -e .
```

### Production
```bash
pip install imagecompresspython
```

### Building package
```bash
python -m build
```

## Contributing

Xem `CONTRIBUTING.md` để biết chi tiết về:
- Quy tắc code
- Quy trình đóng góp
- Testing guidelines
- Documentation standards 