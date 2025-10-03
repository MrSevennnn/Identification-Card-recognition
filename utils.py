"""
Utility functions cho package CCCD Reader
"""
import os
import json
from datetime import datetime


class CCCDUtils:
    @staticmethod
    def save_result_to_file(cccd_numbers, image_path, output_dir="results"):
        """
        Lưu kết quả nhận dạng CCCD vào file
        """
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"cccd_result_{timestamp}.json"
        filepath = os.path.join(output_dir, filename)
        
        result_data = {
            "image_path": image_path,
            "timestamp": timestamp,
            "cccd_numbers": cccd_numbers,
            "count": len(cccd_numbers)
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(result_data, f, ensure_ascii=False, indent=2)
        
        return filepath
    
    @staticmethod
    def validate_image_path(image_path):
        """
        Kiểm tra đường dẫn ảnh có hợp lệ không
        """
        if not os.path.exists(image_path):
            return False, "File không tồn tại"
        
        valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif']
        _, ext = os.path.splitext(image_path)
        
        if ext.lower() not in valid_extensions:
            return False, "Định dạng file không được hỗ trợ"
        
        return True, "OK"
    
    @staticmethod
    def format_cccd_display(cccd_number):
        """
        Format số CCCD để hiển thị đẹp hơn
        """
        if len(cccd_number) == 12:
            # Format: XXX X XX XXXXXX
            return f"{cccd_number[:3]} {cccd_number[3]} {cccd_number[4:6]} {cccd_number[6:]}"
        elif len(cccd_number) == 9:
            # Format: XXX XXX XXX
            return f"{cccd_number[:3]} {cccd_number[3:6]} {cccd_number[6:]}"
        else:
            return cccd_number