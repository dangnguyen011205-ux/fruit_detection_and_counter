import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import os
from collections import Counter
from ultralytics import YOLO

class FruitDetectionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hệ thống Nhận diện và Đếm Trái cây")
        self.root.geometry("900x750")

        # Khởi tạo mô hình
        self.model_path = 'runs/detect/train/weights/best.pt'
        if not os.path.exists(self.model_path):
            self.model_path = 'yolov8s.pt' # Fallback to COCO if not trained yet
            print("Cảnh báo: Không tìm thấy mô hình đã huấn luyện (best.pt). Đang sử dụng yolov8s.pt mặc định.")
        
        # Tải mô hình YOLO
        self.model = YOLO(self.model_path)
        
        self.image_path = None
        self.cv_image = None

        self.setup_ui()

    def setup_ui(self):
        # Frame cho các nút bấm
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=15)

        self.btn_select = tk.Button(btn_frame, text="Chọn Ảnh", command=self.select_image, font=("Arial", 12), bg="#4CAF50", fg="white", width=15)
        self.btn_select.grid(row=0, column=0, padx=20)

        self.btn_detect = tk.Button(btn_frame, text="Nhận diện & Đếm", command=self.detect_and_count, font=("Arial", 12), bg="#2196F3", fg="white", state=tk.DISABLED, width=15)
        self.btn_detect.grid(row=0, column=1, padx=20)

        # Label hiển thị kết quả đếm
        self.lbl_result = tk.Label(self.root, text="Kết quả: Vui lòng chọn ảnh để bắt đầu", font=("Arial", 14, "bold"), justify=tk.LEFT)
        self.lbl_result.pack(pady=10)

        # Cửa sổ hiển thị ảnh
        self.canvas = tk.Canvas(self.root, width=800, height=500, bg='#e0e0e0', relief=tk.SUNKEN, bd=2)
        self.canvas.pack(pady=10)

    def select_image(self):
        file_path = filedialog.askopenfilename(
            title="Chọn Ảnh Trái Cây",
            filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
        )
        if file_path:
            self.image_path = file_path
            self.cv_image = cv2.imread(self.image_path)
            self.display_image(self.cv_image)
            self.btn_detect.config(state=tk.NORMAL)
            self.lbl_result.config(text="Đã chọn ảnh. Nhấn 'Nhận diện & Đếm'.")

    def display_image(self, img):
        # Convert BGR to RGB
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img_pil = Image.fromarray(img_rgb)
        
        # Resize giữ nguyên tỉ lệ
        img_pil.thumbnail((800, 500))
        
        self.tk_image = ImageTk.PhotoImage(img_pil)
        
        # Xóa ảnh cũ và hiển thị ảnh mới giữa canvas
        self.canvas.delete("all")
        self.canvas.create_image(400, 250, anchor=tk.CENTER, image=self.tk_image)

    def detect_and_count(self):
        if self.cv_image is None:
            return

        self.lbl_result.config(text="Đang xử lý...")
        self.root.update()

        # Thực hiện nhận diện. Chỉ nhận diện Apple (47), Banana (46), Orange (49) đối với mô hình COCO (yolov8s.pt)
        if self.model_path == 'yolov8s.pt':
            results = self.model(self.cv_image, classes=[46, 47, 49])
        else:
            results = self.model(self.cv_image)
        
        # Lấy ảnh kết quả (đã vẽ bounding box)
        result_img = results[0].plot()
        self.display_image(result_img)

        # Đếm số lượng
        class_names = self.model.names
        detected_classes = [class_names[int(box.cls[0])] for box in results[0].boxes]
        
        count = Counter(detected_classes)
        
        result_text = "Thống kê:\n"
        total = 0
        for fruit, qty in count.items():
            # Chuẩn hóa tên (viết hoa chữ đầu)
            fruit_name = fruit.capitalize()
            result_text += f"• {fruit_name}: {qty}\n"
            total += qty
            
        if total == 0:
            result_text = "Không tìm thấy trái cây nào trong ảnh!"
        else:
            result_text += f"-----------------\nTổng số lượng: {total}"

        self.lbl_result.config(text=result_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = FruitDetectionApp(root)
    root.mainloop()
