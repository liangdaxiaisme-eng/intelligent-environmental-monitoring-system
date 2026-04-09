# 水质分析示例
import torch
from flask import Flask, request, jsonify

# 加载模型
model = torch.load('训练成果/ResNet+SE/resnet_se_best.pth')
model.eval()

# 预测
def predict_water_quality(image_path):
    # 预处理
    # 推理
    # 返回结果
    return {"type": "清洁", "confidence": 0.94}

if __name__ == '__main__':
    result = predict_water_quality('test.jpg')
    print(result)
