# 🤝 Đóng góp cho ImageCompressPython

Cảm ơn bạn quan tâm đến việc đóng góp cho ImageCompressPython! Dự án này được tạo ra để giúp cộng đồng game developer có công cụ nén hình ảnh atlas hiệu quả.

## 🚀 Cách đóng góp

### 1. Báo cáo lỗi (Bug Reports)

Nếu bạn tìm thấy lỗi, vui lòng:

1. Kiểm tra xem lỗi đã được báo cáo chưa trong [Issues](../../issues)
2. Tạo issue mới với:
   - Mô tả chi tiết lỗi
   - Các bước để tái tạo lỗi
   - Thông tin hệ thống (OS, Python version)
   - File log nếu có

### 2. Đề xuất tính năng (Feature Requests)

Chúng tôi luôn chào đón các đề xuất tính năng mới:

1. Kiểm tra xem tính năng đã được đề xuất chưa
2. Tạo issue với label "enhancement"
3. Mô tả chi tiết tính năng và lý do cần thiết

### 3. Đóng góp code

#### Chuẩn bị môi trường

```bash
# Fork và clone repository
git clone https://github.com/your-username/ImageCompressPython.git
cd ImageCompressPython

# Tạo virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# hoặc
venv\Scripts\activate  # Windows

# Cài đặt dependencies
pip install -e ".[dev]"
```

#### Quy tắc code

1. **Python Style**: Tuân thủ PEP 8, sử dụng Black formatter
2. **Type Hints**: Sử dụng type hints cho tất cả functions
3. **Docstrings**: Viết docstrings cho tất cả functions và classes
4. **Tests**: Viết tests cho code mới

#### Quy trình đóng góp

1. Tạo branch mới:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Thực hiện thay đổi và commit:
   ```bash
   git add .
   git commit -m "feat: add new feature description"
   ```

3. Chạy tests:
   ```bash
   pytest tests/
   ```

4. Format code:
   ```bash
   black src/ tests/
   ```

5. Push và tạo Pull Request

### 4. Cải thiện tài liệu

Tài liệu rất quan trọng! Bạn có thể đóng góp bằng cách:

- Cải thiện README.md
- Thêm ví dụ sử dụng
- Viết tutorials
- Dịch tài liệu sang ngôn ngữ khác

## 📋 Quy tắc commit

Sử dụng [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` - Tính năng mới
- `fix:` - Sửa lỗi
- `docs:` - Thay đổi tài liệu
- `style:` - Thay đổi format code
- `refactor:` - Refactor code
- `test:` - Thêm/sửa tests
- `chore:` - Thay đổi build process, tools

## 🧪 Chạy tests

```bash
# Chạy tất cả tests
pytest

# Chạy với coverage
pytest --cov=src/imagecompresspython

# Chạy tests cụ thể
pytest tests/test_atlas_compressor.py::TestAtlasCompressor::test_compress_image_png
```

## 🔧 Development Tools

### Code Formatting

```bash
# Format code với Black
black src/ tests/

# Check code style với flake8
flake8 src/ tests/
```

### Type Checking

```bash
# Check types với mypy
mypy src/
```

### Linting

```bash
# Run all linters
flake8 src/ tests/
black --check src/ tests/
mypy src/
```

## 📝 Pull Request Guidelines

1. **Title**: Mô tả ngắn gọn thay đổi
2. **Description**: Mô tả chi tiết và lý do thay đổi
3. **Tests**: Đảm bảo tất cả tests pass
4. **Documentation**: Cập nhật tài liệu nếu cần
5. **Squash commits**: Gộp các commits liên quan

## 🏷️ Labels

- `bug` - Lỗi cần sửa
- `enhancement` - Tính năng mới
- `documentation` - Cải thiện tài liệu
- `good first issue` - Phù hợp cho người mới
- `help wanted` - Cần hỗ trợ
- `priority: high` - Ưu tiên cao
- `priority: low` - Ưu tiên thấp

## 📞 Liên hệ

- **Issues**: [GitHub Issues](../../issues)
- **Discussions**: [GitHub Discussions](../../discussions)
- **Email**: your-email@example.com

## 🙏 Cảm ơn

Cảm ơn tất cả contributors đã đóng góp cho ImageCompressPython! Mỗi đóng góp, dù lớn hay nhỏ, đều rất có giá trị.

---

**Lưu ý**: Bằng cách đóng góp, bạn đồng ý rằng code của bạn sẽ được phân phối dưới giấy phép MIT. 