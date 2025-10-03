"""
Module xử lý ảnh để chuẩn bị cho OCR
"""
import cv2
import numpy as np


class ImageProcessor:
    def preprocess_image(self, image_path):
        """
        Tiền xử lý ảnh để tăng độ chính xác của OCR
        - Chuyển sang grayscale
        - Áp dụng threshold
        - Làm mịn ảnh
        """
        print(f"Đang tiền xử lý ảnh: {image_path}")
        
        # Đọc ảnh
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"Không thể đọc ảnh từ đường dẫn: {image_path}")
        
        # Chuyển sang grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Áp dụng Gaussian blur để làm mịn
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # Áp dụng adaptive threshold
        thresh = cv2.adaptiveThreshold(
            blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
            cv2.THRESH_BINARY, 11, 2
        )
        
        # Morphological operations để làm sạch ảnh
        kernel = np.ones((1, 1), np.uint8)
        processed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
        processed = cv2.morphologyEx(processed, cv2.MORPH_OPEN, kernel)
        
        return processed
    
    def enhance_image(self, image):
        """
        Cải thiện chất lượng ảnh
        """
        # Tăng độ tương phản
        enhanced = cv2.equalizeHist(image)
        return enhanced
    
    def remove_noise(self, image):
        """
        Loại bỏ nhiễu từ ảnh
        """
        # Sử dụng median filter để loại bỏ nhiễu
        denoised = cv2.medianBlur(image, 3)
        return denoised