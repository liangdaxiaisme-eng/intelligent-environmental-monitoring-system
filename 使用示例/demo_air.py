# 空气预测示例
import torch
from LSTM.lstm_best import load_model, predict

# 加载模型
model = load_model('训练成果/LSTM/lstm_best.pth')

# 预测
def predict_air_quality(pm25, pm10, so2):
    data = [[pm25, pm10, so2]]
    forecast = predict(model, data, days=7)
    return forecast

if __name__ == '__main__':
    result = predict_air_quality(35, 50, 15)
    print(f"未来 7 天预测：{result}")
