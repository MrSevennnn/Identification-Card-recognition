"""
Module chính cho việc nhận dạng số CCCD từ ảnh
"""
import cv2
import numpy as np
import easyocr
import os
from image_processor import ImageProcessor
from text_extractor import TextExtractor
from cccd_validator import CCCDValidator


class CCCDReader:
    def __init__(self, languages=['vi', 'en']):
        """
        Khởi tạo EasyOCR reader với ngôn ngữ Việt Nam và Tiếng Anh
        """
        print("Đang khởi tạo EasyOCR reader...")
        self.reader = easyocr.Reader(languages)
        self.image_processor = ImageProcessor()
        self.text_extractor = TextExtractor(self.reader)
        self.cccd_validator = CCCDValidator()
        print("Khởi tạo hoàn tất!")
    
    def process_image(self, image_path):
        """
        Xử lý toàn bộ quá trình nhận dạng CCCD từ ảnh
        """
        try:
            print(f"\n{'='*50}")
            print(f"NHẬN DẠNG CCCD TỪ ẢNH: {os.path.basename(image_path)}")
            print(f"{'='*50}")
            
            # Tiền xử lý ảnh
            processed_image = self.image_processor.preprocess_image(image_path)
            
            # Trích xuất text bằng EasyOCR
            texts = self.text_extractor.extract_text(processed_image)
            
            print(f"\nTất cả text tìm thấy:")
            for i, text in enumerate(texts, 1):
                print(f"{i}. {text}")
            
            # Tìm số CCCD
            cccd_numbers = self.cccd_validator.find_cccd_number(texts)
            
            # In kết quả
            print(f"\n{'='*30}")
            print("KẾT QUẢ CUỐI CÙNG:")
            print(f"{'='*30}")
            
            if cccd_numbers:
                print(f"Tìm thấy {len(cccd_numbers)} số CCCD:")
                for i, cccd in enumerate(cccd_numbers, 1):
                    cccd_type = "CCCD mới (12 số)" if len(cccd) == 12 else "CCCD cũ (9 số)"
                    print(f"   {i}. {cccd} ({cccd_type})")
                return cccd_numbers
            else:
                print("Không tìm thấy số CCCD nào trong ảnh")
                return []
                
        except Exception as e:
            print(f"Lỗi khi xử lý ảnh: {str(e)}")
            return []