from ultralytics import YOLO
import cv2

model = YOLO('yolov8s.pt')
results = model('d:/xu_ly_anh/fruit_detection_and_counter/test/images/000aee0af66d4237_jpg.rf.6b99256606e5b7a1ede8b833a87196a7.jpg')
res_plotted = results[0].plot()
cv2.imwrite('d:/xu_ly_anh/fruit_detection_and_counter/test_output.jpg', res_plotted)
print("Saved to test_output.jpg")
