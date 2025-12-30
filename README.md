# HT印章机维护工具

## 项目简介

这是一个用于HT印章机（NM501L）日常维护和操作的图形化工具，提供ADB命令执行、FASTBOOT恢复、系统升级、诊断日志等功能。

## 功能特性

### 主要功能
- **主页功能**：工具介绍和操作提示
- **ADB命令**：执行常用ADB命令和自定义命令
  - 设备列表查看
  - 设备重启
  - 进入主页
  - 安装应用（APK）
- **FASTBOOT恢复**：执行FASTBOOT恢复操作
  - 重启恢复
- **系统升级**：通过ZIP包进行系统升级
  - 选择ZIP压缩包
  - 推送到设备/sdcard/ota/目录
  - 执行升级命令（默认：sh /sdcard/ota/update.sh）
- **诊断日志**：获取设备系统日志
  - 执行AndroidLOG.bat脚本
  - 收集系统日志、崩溃报告等
- **系统信息**：查看当前系统和设备信息
- **关于工具**：工具版本和功能说明

## 项目结构

```
NM501L维护工具/
├── HTSealTool.py           # 主程序文件
├── HTSealTool.spec         # PyInstaller打包配置文件
├── README.md              # 项目说明文档
├── adb.exe                # ADB命令行工具
├── fastboot.exe           # FASTBOOT命令行工具
├── AndroidLOG.bat         # 诊断日志批处理脚本
├── AdbWinApi.dll          # ADB Windows API库
├── AdbWinUsbApi.dll       # ADB USB API库
└── loop_commands.py       # 循环命令执行脚本（辅助工具）
```

## 环境要求

### 开发环境
- Python 3.7+
- Windows 10/11

### 依赖库
- tkinter（Python标准库）
- os, sys, subprocess（Python标准库）
- datetime（Python标准库）

## 编译和打包命令

### 1. 安装PyInstaller（如果尚未安装）

```bash
pip install pyinstaller
```

### 2. 使用PyInstaller打包

#### 方法一：使用spec文件打包（推荐）

```bash
pyinstaller HTSealTool.spec
```

#### 方法二：直接使用命令行打包

```bash
pyinstaller --onefile --windowed HTSealTool.py
```

### 3. 打包参数说明

- `--onefile`：将所有依赖打包成单个EXE文件
- `--windowed`：不显示控制台窗口（GUI应用）
- `HTSealTool.spec`：使用预配置的spec文件进行打包

### 4. 打包后文件位置

打包完成后，生成的文件位于：
- `dist/HTSealTool.exe` - 可执行文件
- `build/` - 构建临时文件（可删除）

### 5. 重新打包前清理

如果需要重新打包，建议先清理旧文件：

```bash
# 删除dist和build目录
rmdir /s /q dist build
# 或者使用PowerShell
Remove-Item -Recurse -Force dist, build
```

然后重新执行打包命令。

## 使用说明

### 1. 直接运行Python脚本

```bash
python HTSealTool.py
```

### 2. 运行打包后的EXE文件

```bash
dist\HTSealTool.exe
```

### 3. 使用注意事项

#### 设备连接
- 确保设备已通过USB连接到电脑
- 已安装必要的驱动程序
- 设备已开启USB调试模式

#### 文件依赖
- EXE文件需要与adb.exe、fastboot.exe、AndroidLOG.bat等文件在同一目录下
- 如果使用PyInstaller打包，需要手动将这些依赖文件复制到EXE文件所在目录

#### 管理员权限
- 某些操作可能需要管理员权限
- 建议以管理员身份运行工具

## 常见问题

### 1. 打包后运行报错"找不到adb.exe"
**解决方案**：确保adb.exe、fastboot.exe等文件与EXE文件在同一目录下。

### 2. 执行ADB命令时显示黑色终端窗口
**解决方案**：代码中已添加`subprocess.CREATE_NO_WINDOW`参数隐藏终端窗口，如仍有问题请检查代码实现。

### 3. UnicodeDecodeError错误
**解决方案**：代码中已添加`encoding='utf-8'`和`errors='replace'`参数处理编码问题。

### 4. 设备连接失败
**解决方案**：
- 检查USB连接是否正常
- 确认设备已开启USB调试
- 尝试重新安装设备驱动
- 检查防火墙设置

## 技术细节

### GUI框架
- 使用tkinter构建图形界面
- ttk组件提供现代化外观

### 命令执行
- 使用subprocess模块执行系统命令
- 支持隐藏终端窗口（Windows平台）
- UTF-8编码处理，避免中文乱码

### 路径处理
- 自动识别运行环境（脚本/EXE）
- 兼容PyInstaller打包后的路径获取

## 版本历史

- **v1.0.0** - 初始版本
  - 基础ADB命令功能
  - FASTBOOT恢复功能
  - 系统升级功能
  - 诊断日志功能

## 许可证

本项目为内部维护工具，仅供授权人员使用。

## 联系方式

如有问题或建议，请联系开发团队。

---

**最后更新时间**：2025年
