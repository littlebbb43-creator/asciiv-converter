# ASCII Video Converter

一个基于 Python + OpenCV 的字符视频转换工具。

## 项目功能

- 视频转字符画视频
- 灰度字符映射
- 自动逐帧处理
- 输出 mp4 视频
- 基于 Linux/WSL 开发

## 项目结构

asciiv-converter/

├── input/          输入视频

├── output/         输出视频

├── main.py         主程序

├── venv/           虚拟环境

└── README.md

## 环境安装

创建虚拟环境：

python3 -m venv venv

进入虚拟环境：

source venv/bin/activate

安装依赖：

pip install opencv-python pillow numpy

## 运行方法

将视频放入：

input/

运行：

python main.py

输出文件：

output/ascii.mp4

## 技术栈

- Python
- OpenCV
- NumPy
- Linux
- WSL
- GitHub

## 后续计划

- [ ] 保留音频
- [ ] 彩色字符视频
- [ ] GPU加速
- [ ] 多线程优化
- [ ] 参数化输入输出
