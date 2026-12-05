# Fruit Detection and Counter (YOLOv8)

Ứng dụng giao diện desktop (Tkinter) nhận diện và đếm số lượng trái cây trong ảnh sử dụng mô hình **YOLOv8** (`ultralytics`).

## Tính năng chính
- Chọn ảnh từ máy tính (`.jpg`, `.jpeg`, `.png`, `.bmp`).
- Nhận diện và vẽ khung bao (bounding box) quanh các loại trái cây.
- Thống kê số lượng từng loại và tổng số trái cây phát hiện được.
- Hỗ trợ huấn luyện mô hình tùy chỉnh với 6 lớp trong `data.yaml`: `Apple`, `Banana`, `Grape`, `Orange`, `Pineapple`, `Watermelon`.

## Cấu trúc dự án
- `app.py`: Ứng dụng GUI Tkinter để nhận diện và đếm trái cây (ưu tiên dùng `runs/detect/train/weights/best.pt`, tự động dùng `yolov8s.pt` mặc định nếu chưa có model huấn luyện riêng).
- `train_model.py`: Script huấn luyện mô hình YOLOv8 với cấu hình trong `data.yaml`.
- `data.yaml`: Cấu hình các lớp và đường dẫn dữ liệu train/val/test.
- `test_cli.py`: Script kiểm thử nhanh inference bằng dòng lệnh và lưu ảnh kết quả `test_output.jpg`.
- `README.txt`: Thông tin mô tả bộ dữ liệu gốc (Fruits detection - 8479 ảnh).

## Cài đặt

1. Clone repository:
   ```bash
   git clone https://github.com/dangnguyen011205-ux/fruit_detection_and_counter.git
   cd fruit_detection_and_counter
   ```

2. Cài đặt các thư viện cần thiết:
   ```bash
   pip install -r requirements.txt
   ```
   *(Lưu ý: Tkinter thường đi kèm sẵn với Python trên Windows. Nếu chạy trên Linux, có thể cần cài thêm `python3-tk`.)*

## Cách sử dụng

### Chạy ứng dụng giao diện
```bash
python app.py
```
Nếu chưa có `runs/detect/train/weights/best.pt`, `ultralytics` sẽ tự động tải `yolov8s.pt` ở lần chạy đầu tiên và nhận diện các lớp trái cây mặc định của COCO (`Apple`, `Banana`, `Orange`).

### Huấn luyện mô hình (tùy chọn)
1. Chuẩn bị thư mục dataset (`train/`, `valid/`, `test/`) theo đúng cấu trúc YOLOv8 và cập nhật lại đường dẫn trong `data.yaml` phù hợp với máy của bạn.
2. Chạy lệnh huấn luyện:
   ```bash
   python train_model.py
   ```
   Mô hình tốt nhất sau khi huấn luyện sẽ được lưu tại `runs/detect/train/weights/best.pt`.
