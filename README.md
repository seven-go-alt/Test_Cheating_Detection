# Test Cheating Detection — 在线考试作弊检测系统

基于多模态 AI（人脸识别 + YOLOv5 + OpenPose）的在线考试监考系统。

## 前提条件

### 硬件

- 支持 CUDA 的 GPU（推荐）
- 摄像头

### 依赖

```bash
pip install -r requirements.txt
```

> **注意**：OpenPose 需要[手动编译安装](https://github.com/CMU-Perceptual-Computing-Lab/openpose)，无法通过 pip 直接安装。

## 模块功能

| 模块 | 文件 | 说明 |
|------|------|------|
| 人脸数据采集 | `data_set.ipynb` | 从视频图像中提取人体关节点信息并进行类型标注 |
| 数据库连接 | `database.py` | 实现 MySQL 数据库连接 |
| 数据库建表 | `examination.sql` | 考场/考生/摄像头等表结构 |
| 人脸注册 | `face_register.py` | 根据本地人脸图片进行人脸识别签到 |
| 人脸登录 | `model_face.py` | 从数据库获取人脸数据进行比对并签到 |
| 口罩检测 | `mask_detection.py` | 基于 YOLOv5 检测考生口罩佩戴情况 |
| 姿态检测 | `model_pose.py` | 利用神经网络模型进行人体姿态检测 |
| 姿态训练 | `net.py` | 用全连接网络对关节点数据进行姿态分类训练 |
| 手机检测 | `phone_detection.py` | 基于 YOLOv5 检测考生是否使用手机 |
| 人脸抓拍 | `Capture_face.py` | 通过摄像头实时抓取人脸 |
| CUDA 检测 | `cuda_test.py` | 检查 CUDA 是否可用 |

## 目录结构

```
Test_Cheating_Detection-main/
├── data/              # YOLOv5 数据集配置文件
├── face_images/       # 注册用的人脸图片
├── models/            # YOLOv5 模型代码
│   ├── common.py
│   ├── yolo.py
│   └── ...
├── pose_data/         # 人体关节点训练/测试数据 (.npy)
├── pose_images/       # 姿态样例图片
├── runs/              # 推理结果输出目录
├── utils/             # YOLOv5 工具代码
├── weights/           # YOLOv5 权重文件（需自行下载）
├── requirements.txt   # Python 依赖
├── database.py        # 数据库连接
├── face_register.py   # 人脸注册签到
├── model_face.py      # 数据库人脸签到
├── model_pose.py      # 姿态检测
├── net.py             # 姿态分类神经网络
├── mask_detection.py  # 口罩检测
├── phone_detection.py # 手机检测
└── Capture_face.py    # 人脸抓拍
```

## 快速开始

1. 安装依赖：`pip install -r requirements.txt`
2. 导入数据库：`mysql -u root -p < examination.sql`
3. 配置数据库连接（通过环境变量）：

```bash
export DB_HOST=127.0.0.1
export DB_PORT=3306
export DB_USER=root
export DB_PASS=your_password
export DB_NAME=exam
```

4. 下载 YOLOv5 权重文件放入 `weights/` 目录
5. 安装 OpenPose 并配置 `model_pose.py` 中的 `model_folder` 路径
6. 运行各模块：
   - 人脸签到：`python face_register.py`
   - 口罩检测：`python mask_detection.py`
   - 手机检测：`python phone_detection.py`
   - 姿态检测：`python model_pose.py`

## 已知问题

- 依赖较旧（Python 3.7 / PyTorch 1.7 / CUDA 11.0），建议创建独立虚拟环境
- YOLOv5 权重文件 (.pt) 未包含在仓库中，需自行下载
- OpenPose 安装较为复杂，请参考官方文档
- 部分代码基于 Python 3.7 编写，Python 3.10+ 下可能需要适配
