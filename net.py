import torch
import torch.nn as nn
import numpy as np
from tqdm import tqdm
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).resolve().parent
POSE_DIR = BASE_DIR / 'pose_data'

input_num = 25 * 2
layer1_num = 32
layer2_num = 16
layer3_num = 8
output_num = 6
lr = 0.001
steps = 1000
TRAIN_RATIO = 0.8  # 训练集比例


def load(path_X, path_y):
    X = torch.tensor(np.load(str(path_X)))
    y = torch.tensor(np.load(str(path_y)), dtype=torch.int64)
    return X, y

def test_data(length):
    X = torch.zeros(length, 25, 2)
    X[1] = 1
    X[2] = 2
    y = torch.randint(1, output_num, (length,), dtype=torch.int64)
    return X, y

# 使用相对路径加载数据
X, y = load(POSE_DIR / 'data_pose.npy', POSE_DIR / 'data_type.npy')

print('数据总大小:', y.shape[0])

# 训练/测试集分割
total_size = y.shape[0]
split_idx = int(total_size * TRAIN_RATIO)

train_X = X[:split_idx]
train_y = y[:split_idx]
test_X = X[split_idx:]
test_y = y[split_idx:]

print(f'训练集大小: {train_X.shape[0]}, 测试集大小: {test_X.shape[0]}')


Net = nn.Sequential(
                    nn.Flatten(),
                    nn.Linear(input_num, layer1_num),
                    nn.ReLU(),
                    nn.Linear(layer1_num, layer2_num),
                    nn.ReLU(),
                    nn.Linear(layer2_num, layer3_num),
                    nn.ReLU(),
                    nn.Linear(layer3_num, output_num)
                    )

optim = torch.optim.Adam(Net.parameters(), lr=lr)
loss = nn.CrossEntropyLoss()

def train():
    for i in tqdm(range(steps)):
        l = loss(Net(train_X), train_y)
        optim.zero_grad()
        l.backward()
        optim.step()

    # 训练集正确率
    train_acc = ((torch.argmax(Net(train_X), dim=1) == train_y).sum().item() / train_y.size(0))
    print('训练集正确率：{:.0%}'.format(train_acc))

    # 测试集正确率
    if test_X.shape[0] > 0:
        test_acc = ((torch.argmax(Net(test_X), dim=1) == test_y).sum().item() / test_y.size(0))
        print('测试集正确率：{:.0%}'.format(test_acc))


def get(data):
    X = torch.tensor(data)
    print(X.shape)
    return torch.argmax(Net(X), dim=1)
