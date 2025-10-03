"""
Module trích xuất text từ ảnh sử dụng EasyOCR
"""


class TextExtractor:
    def __init__(self, reader):
        """
        Khởi tạo với EasyOCR reader
        """
        self.reader = reader
    
    def extract_text(self, image):
        """
        Sử dụng EasyOCR để trích xuất text từ ảnh
        """
        print("Đang thực hiện OCR...")
        
        # EasyOCR đọc text từ ảnh
        results = self.reader.readtext(image)
        
        # Trích xuất text từ kết quả
        extracted_texts = []
        for (bbox, text, confidence) in results:
            if confidence > 0.5:  # Chỉ lấy text có độ tin cậy > 50%
                extracted_texts.append(text.strip())
                print(f"Text tìm thấy: '{text}' (confidence: {confidence:.2f})")
        
        return extracted_texts
    
    def extract_with_coordinates(self, image):
        """
        Trích xuất text kèm theo tọa độ vị trí
        """
        results = self.reader.readtext(image)
        text_with_coords = []
        
        for (bbox, text, confidence) in results:
            if confidence > 0.5:
                text_with_coords.append({
                    'text': text.strip(),
                    'bbox': bbox,
                    'confidence': confidence
                })
        
        return text_with_coords
    
    def filter_by_confidence(self, results, min_confidence=0.7):
        """
        Lọc kết quả theo độ tin cậy
        """
        filtered = []
        for result in results:
            if result['confidence'] >= min_confidence:
                filtered.append(result)
        return filtered