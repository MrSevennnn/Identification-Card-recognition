"""
Chương trình chính để nhận dạng số CCCD từ ảnh
"""
import os
from cccd_reader import CCCDReader


def main():
    """
    Hàm main của chương trình
    """
    print("CHƯƠNG TRÌNH NHẬN DẠNG SỐ CCCD TỪ ẢNH")
    print("=" * 50)
    
    # Khởi tạo CCCD Reader
    cccd_reader = CCCDReader()
    
    # Nhập đường dẫn ảnh
    image_path = input("Nhập đường dẫn ảnh CCCD: ").strip()
    
    if os.path.exists(image_path):
        result = cccd_reader.process_image(image_path)
        
        if result:
            print(f"\nSố CCCD tìm thấy:")
            for cccd in result:
                print(f"   {cccd}")
        else:
            print("Không tìm thấy số CCCD")
    else:
        print("File không tồn tại")


if __name__ == "__main__":
    main()
