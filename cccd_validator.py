"""
Module validate và tìm kiếm số CCCD từ text
"""
import re


class CCCDValidator:
    def __init__(self):
        """
        Khởi tạo các pattern cho CCCD
        """
        self.cccd_patterns = [
            r'\b\d{12}\b',  # CCCD mới (12 chữ số)
            r'\b\d{9}\b',   # CCCD cũ (9 chữ số)
        ]
    
    def find_cccd_number(self, texts):
        """
        Tìm số CCCD từ danh sách text sử dụng regex
        CCCD có thể là 9 chữ số (cũ) hoặc 12 chữ số (mới)
        """
        print("Đang tìm kiếm số CCCD...")
        
        found_cccd = []
        
        for text in texts:
            # Loại bỏ khoảng trắng và ký tự đặc biệt
            cleaned_text = re.sub(r'[^\d]', '', text)
            
            # Tìm kiếm theo các pattern
            for pattern in self.cccd_patterns:
                matches = re.findall(pattern, cleaned_text)
                for match in matches:
                    if match not in found_cccd and self.is_valid_cccd(match):
                        found_cccd.append(match)
                        print(f"Tìm thấy số CCCD: {match}")
        
        return found_cccd
    
    def is_valid_cccd(self, cccd_number):
        """
        Kiểm tra tính hợp lệ của số CCCD
        """
        # Kiểm tra độ dài
        if len(cccd_number) not in [9, 12]:
            return False
        
        # Kiểm tra không phải toàn số 0
        if cccd_number == '0' * len(cccd_number):
            return False
        
        # Kiểm tra không phải số liên tiếp như 123456789
        if self.is_sequential_number(cccd_number):
            return False
        
        return True
    
    def is_sequential_number(self, number):
        """
        Kiểm tra xem có phải số liên tiếp không
        """
        for i in range(len(number) - 1):
            if int(number[i+1]) != int(number[i]) + 1:
                return False
        return True
    
    def get_cccd_type(self, cccd_number):
        """
        Xác định loại CCCD
        """
        if len(cccd_number) == 12:
            return "CCCD mới (12 số)"
        elif len(cccd_number) == 9:
            return "CCCD cũ (9 số)"
        else:
            return "Không xác định"
    
    def extract_cccd_info(self, cccd_number):
        """
        Trích xuất thông tin từ số CCCD mới (12 số)
        """
        if len(cccd_number) == 12:
            return {
                'ma_tinh': cccd_number[:3],
                'gioi_tinh': cccd_number[3],
                'nam_sinh': cccd_number[4:6],
                'so_thu_tu': cccd_number[6:]
            }
        return None