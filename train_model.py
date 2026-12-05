from ultralytics import YOLO

def main():
    # Load a model
    model = YOLO('yolov8s.pt')  # load a pretrained model (recommended for training)

    # Train the model
    # Using data.yaml which defines the 6 classes and paths to train/val datasets
    print("Bắt đầu huấn luyện mô hình...")
    results = model.train(data='data.yaml', epochs=50, imgsz=640, device='0') # Change device to 0 if using GPU
    print("Huấn luyện hoàn tất. Mô hình tốt nhất được lưu tại thư mục runs/detect/train/weights/best.pt")

if __name__ == '__main__':
    main()
