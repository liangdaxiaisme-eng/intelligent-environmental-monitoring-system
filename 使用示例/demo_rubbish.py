# 垃圾检测示例
from ultralytics import YOLO

# 加载模型
model = YOLO('训练成果/YOLO/rubbish_best.pt')

# 检测
results = model('test_rubbish.jpg')

# 显示结果
results[0].show()

# 获取分类
for box in results[0].boxes:
    print(f"类别：{box.cls}, 置信度：{box.conf}")
