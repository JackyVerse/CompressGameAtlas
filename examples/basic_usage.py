#!/usr/bin/env python3
"""
Ví dụ sử dụng ImageCompressPython
"""

import os
import sys

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from imagecompresspython.core.atlas_compressor import AtlasCompressor
from imagecompresspython.utils.image_utils import get_file_info, generate_report, format_file_size

def example_compress_single_file():
    """Ví dụ nén một file atlas"""
    print("=== VÍ DỤ NÉN MỘT FILE ATLAS ===")
    
    compressor = AtlasCompressor()
    
    # Thông tin file gốc (giả sử có file atlas.png)
    input_file = "atlas.png"
    output_file = "atlas_compressed.jpg"
    
    # Kiểm tra file có tồn tại không
    if not os.path.exists(input_file):
        print(f"⚠️  File {input_file} không tồn tại. Tạo file demo...")
        # Tạo file demo
        from PIL import Image
        import numpy as np
        
        # Tạo hình ảnh demo 1024x1024
        demo_img = Image.fromarray(np.random.randint(0, 255, (1024, 1024, 3), dtype=np.uint8))
        demo_img.save(input_file)
        print(f"✅ Đã tạo file demo: {input_file}")
    
    # Lấy thông tin file gốc
    file_info = get_file_info(input_file)
    if file_info:
        print(f"📁 File gốc: {file_info['path']}")
        print(f"   Kích thước: {format_file_size(file_info['size_bytes'])}")
        print(f"   Kích thước: {file_info['width']}x{file_info['height']}")
        print(f"   Định dạng: {file_info['format']}")
    
    # Nén file
    print(f"\n🔄 Đang nén {input_file}...")
    success = compressor.compress_image(
        input_path=input_file,
        output_path=output_file,
        quality=80,
        output_format='JPEG'
    )
    
    if success:
        print(f"✅ Nén thành công: {output_file}")
        
        # So sánh kích thước
        compressed_info = get_file_info(output_file)
        if compressed_info:
            original_size = file_info['size_bytes']
            compressed_size = compressed_info['size_bytes']
            saved = original_size - compressed_size
            ratio = (saved / original_size) * 100
            
            print(f"📊 Kết quả:")
            print(f"   Kích thước gốc: {format_file_size(original_size)}")
            print(f"   Kích thước sau nén: {format_file_size(compressed_size)}")
            print(f"   Tiết kiệm: {format_file_size(saved)} ({ratio:.1f}%)")
    else:
        print("❌ Nén thất bại!")

def example_compress_directory():
    """Ví dụ nén thư mục chứa atlas"""
    print("\n=== VÍ DỤ NÉN THƯ MỤC ATLAS ===")
    
    compressor = AtlasCompressor()
    
    input_dir = "spine_atlases"
    output_dir = "compressed_atlases"
    
    # Tạo thư mục demo nếu chưa có
    if not os.path.exists(input_dir):
        print(f"⚠️  Thư mục {input_dir} không tồn tại. Tạo demo...")
        os.makedirs(input_dir)
        
        # Tạo một số file demo
        from PIL import Image
        import numpy as np
        
        for i in range(3):
            # Tạo hình ảnh demo với kích thước khác nhau
            size = 512 + i * 256
            demo_img = Image.fromarray(np.random.randint(0, 255, (size, size, 3), dtype=np.uint8))
            demo_img.save(os.path.join(input_dir, f"atlas_{i+1}.png"))
        
        print(f"✅ Đã tạo {input_dir} với 3 file demo")
    
    print(f"📁 Nén thư mục: {input_dir} -> {output_dir}")
    
    # Nén thư mục
    stats = compressor.compress_directory(
        input_dir=input_dir,
        output_dir=output_dir,
        quality=75,
        output_format='JPEG'
    )
    
    # Hiển thị kết quả
    print(f"\n📊 Kết quả nén thư mục:")
    print(f"   Tổng số file: {stats['total_files']}")
    print(f"   Thành công: {stats['successful']}")
    print(f"   Thất bại: {stats['failed']}")
    
    if stats['total_original_size'] > 0:
        original_mb = stats['total_original_size'] / (1024 * 1024)
        compressed_mb = stats['total_compressed_size'] / (1024 * 1024)
        saved_mb = original_mb - compressed_mb
        ratio = (saved_mb / original_mb) * 100
        
        print(f"   Kích thước gốc: {original_mb:.2f} MB")
        print(f"   Kích thước sau nén: {compressed_mb:.2f} MB")
        print(f"   Tiết kiệm: {saved_mb:.2f} MB ({ratio:.1f}%)")

def example_spine_optimization():
    """Ví dụ tối ưu hóa đặc biệt cho spine atlas"""
    print("\n=== VÍ DỤ TỐI ƯU HÓA SPINE ATLAS ===")
    
    compressor = AtlasCompressor()
    
    input_file = "spine_atlas.png"
    output_file = "spine_atlas_optimized.jpg"
    
    # Tạo file demo nếu chưa có
    if not os.path.exists(input_file):
        print(f"⚠️  File {input_file} không tồn tại. Tạo file demo...")
        from PIL import Image
        import numpy as np
        
        # Tạo hình ảnh demo với alpha channel
        demo_img = Image.fromarray(np.random.randint(0, 255, (1024, 1024, 4), dtype=np.uint8))
        demo_img.save(input_file)
        print(f"✅ Đã tạo file demo: {input_file}")
    
    print(f"🎯 Tối ưu hóa spine atlas: {input_file}")
    
    # Tối ưu hóa đặc biệt cho spine
    success = compressor.optimize_atlas_for_spine(
        input_path=input_file,
        output_path=output_file,
        quality=80,
        remove_alpha=True  # Loại bỏ alpha channel để giảm kích thước
    )
    
    if success:
        print(f"✅ Tối ưu hóa thành công: {output_file}")
        
        # So sánh kích thước
        original_info = get_file_info(input_file)
        optimized_info = get_file_info(output_file)
        
        if original_info and optimized_info:
            original_size = original_info['size_bytes']
            optimized_size = optimized_info['size_bytes']
            saved = original_size - optimized_size
            ratio = (saved / original_size) * 100
            
            print(f"📊 Kết quả tối ưu hóa:")
            print(f"   Kích thước gốc: {format_file_size(original_size)}")
            print(f"   Kích thước sau tối ưu: {format_file_size(optimized_size)}")
            print(f"   Tiết kiệm: {format_file_size(saved)} ({ratio:.1f}%)")
            print(f"   ✅ Sẵn sàng deploy với kích thước nhỏ hơn!")

def example_generate_report():
    """Ví dụ tạo báo cáo nén"""
    print("\n=== VÍ DỤ TẠO BÁO CÁO ===")
    
    # Giả lập thống kê nén
    stats = {
        'total_files': 10,
        'successful': 9,
        'failed': 1,
        'total_original_size': 50 * 1024 * 1024,  # 50 MB
        'total_compressed_size': 15 * 1024 * 1024  # 15 MB
    }
    
    # Tạo báo cáo
    report = generate_report(stats, "compression_report.txt")
    print("📄 Báo cáo nén:")
    print(report)

def main():
    """Chạy tất cả ví dụ"""
    print("🚀 CHẠY VÍ DỤ IMAGECOMPRESSPYTHON")
    print("=" * 50)
    
    try:
        # Ví dụ 1: Nén file đơn lẻ
        example_compress_single_file()
        
        # Ví dụ 2: Nén thư mục
        example_compress_directory()
        
        # Ví dụ 3: Tối ưu hóa spine atlas
        example_spine_optimization()
        
        # Ví dụ 4: Tạo báo cáo
        example_generate_report()
        
        print("\n" + "=" * 50)
        print("✅ TẤT CẢ VÍ DỤ ĐÃ HOÀN THÀNH!")
        print("\n💡 Để sử dụng thực tế:")
        print("   python main.py --input your_atlas.png --output compressed.jpg --quality 80")
        print("   python main.py --input-dir ./atlases --output-dir ./compressed --quality 75")
        print("   python main.py --input spine_atlas.png --spine-optimize --quality 80")
        
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")

if __name__ == "__main__":
    main() 