# 功能
一个关于使用Python Tk实现上位机功能的简单案例。于Windows上运行

# 运行
请Windows成功安装python之后,执行：py main.py，会弹出GUI

# 依赖
Paramiko：请下载安装Paramiko协议库：pip install paramiko
若pip命令未识别，可能需要配置环境变量：
    路径：C:\Users\你的用户名\AppData\Local\Programs\Python\PythonXXX\
    路径：C:\Users\你的用户名\AppData\Local\Programs\Python\PythonXXX\Scripts

# Tkinter
Tkinter是Python的标准GUI（图形用户界面）工具包，基于Tk GUI工具箱，是Python内置的GUI库。Python3.x自带Tkinter，无需额外安装

# Paramiko
Paramiko是一个用于Python的SSHv2协议库，提供了客户端和服务器功能。它允许通过SSH安全地连接到远程服务器，执行命令、传输文件等

# 打包
可对Python打包为一个.exe可执行文件：pyinstaller --clean --onefile --windowed --hidden-import=paramiko main.py
打包生成目录：dist/
需安装pyinstaller： python -m pip install pyinstaller
若pyinstaller命令未识别，可能需要配置环境变量，路径如前文所述
提示：高版本的Python可能不适配pyinstaller，兼容问题导致打包虽然成功但是运行失败，推荐Python版本：3.12.1



