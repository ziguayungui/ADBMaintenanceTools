import tkinter as tk
from tkinter import messagebox, ttk, scrolledtext
import os
import subprocess
import sys
import ctypes
from datetime import datetime

class SealMachineTool:
    def __init__(self, root):
        self.root = root
        self.root.title("印章机维护工具")
        self.root.geometry("800x600")
        self.root.minsize(800, 600)
        
        # 设置中文字体支持
        self.setup_font()
        
        # 获取当前目录
        self.current_dir = self.get_current_directory()
        self.bat_file = os.path.join(self.current_dir, "EnterHome.bat")
        self.adb_file = os.path.join(self.current_dir, "adb.exe")
        
        # 创建主布局
        self.create_main_layout()
        
        # 初始显示主页功能
        self.show_home_page()
    
    def setup_font(self):
        # 确保中文正常显示
        if sys.platform == 'win32':
            # Windows系统使用系统默认字体
            pass
        else:
            # 其他系统尝试设置中文字体
            default_font = tk.font.nametofont("TkDefaultFont")
            default_font.configure(family="SimHei", size=10)
            self.root.option_add("*Font", default_font)
    
    def get_current_directory(self):
        """获取当前程序运行的目录，兼容PyInstaller打包"""
        try:
            # 方法1: 当程序被PyInstaller打包成EXE时
            if getattr(sys, 'frozen', False):
                return os.path.dirname(os.path.abspath(sys.executable))
            
            # 方法2: 当程序作为Python脚本运行时
            return os.path.dirname(os.path.abspath(__file__))
        except:
            # 方法3: 最后的备选方案 - 使用当前工作目录
            return os.getcwd()
    
    def create_main_layout(self):
        """创建主布局：左侧菜单栏，右侧功能区"""
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建左侧菜单栏
        self.menu_frame = ttk.LabelFrame(main_frame, text="功能菜单", padding="10")
        self.menu_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # 创建菜单项
        menu_items = [
            ("主页功能", self.show_home_page),
            ("进入主页", self.call_bat_file),
            ("ADB命令", self.show_adb_commands),
            ("系统信息", self.show_system_info),
            ("关于工具", self.show_about)
        ]
        
        # 添加菜单项按钮
        for text, command in menu_items:
            btn = ttk.Button(self.menu_frame, text=text, command=command, width=15)
            btn.pack(fill=tk.X, pady=5)
        
        # 创建右侧功能区域容器
        self.content_frame = ttk.Frame(main_frame)
        self.content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # 创建状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def clear_content(self):
        """清空右侧功能区域"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_home_page(self):
        """显示主页"""
        self.clear_content()
        
        # 创建主页内容框架
        home_frame = ttk.LabelFrame(self.content_frame, text="欢迎使用印章机维护工具", padding="20")
        home_frame.pack(fill=tk.BOTH, expand=True)
        
        # 添加欢迎信息
        welcome_label = ttk.Label(home_frame, text="此工具用于印章机的日常维护和操作", 
                                 font=("SimHei", 12))
        welcome_label.pack(pady=20)
        
        # 添加功能说明
        features_frame = ttk.Frame(home_frame)
        features_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        features = [
            "• 进入主页：快速进入印章机主界面",
            "• ADB命令：执行自定义ADB命令",
            "• 系统信息：查看当前系统和设备信息",
            "• 关于工具：查看工具版本和说明"
        ]
        
        for feature in features:
            ttk.Label(features_frame, text=feature, font=("SimHei", 10)).pack(anchor=tk.W, pady=5)
        
        # 添加操作提示
        tip_frame = ttk.LabelFrame(home_frame, text="操作提示", padding="10")
        tip_frame.pack(fill=tk.X, pady=20)
        
        tip_text = "请确保印章机已通过USB连接到电脑，并已安装必要的驱动程序。"
        ttk.Label(tip_frame, text=tip_text, font=("SimHei", 9), foreground="blue").pack(anchor=tk.W)
    
    def call_bat_file(self):
        """调用EnterHome.bat文件"""
        try:
            # 检查批处理文件是否存在
            if not os.path.exists(self.bat_file):
                error_msg = f"找不到批处理文件:\n{self.bat_file}\n\n请确认批处理文件与程序在同一目录。"
                messagebox.showerror("错误", error_msg)
                self.status_var.set("错误：找不到批处理文件")
                self.root.after(3000, lambda: self.status_var.set("就绪"))
                return
            
            self.status_var.set("正在执行进入主页命令...")
            self.root.update()
            
            # 运行批处理文件并隐藏控制台窗口
            if sys.platform == 'win32':
                startupinfo = subprocess.STARTUPINFO()
                startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                subprocess.run([self.bat_file], cwd=self.current_dir, 
                              startupinfo=startupinfo, check=True)
            
            self.status_var.set("进入主页命令执行成功")
            messagebox.showinfo("成功", "已成功调用进入主页功能")
            
        except subprocess.CalledProcessError as e:
            self.status_var.set("进入主页命令执行失败")
            messagebox.showerror("错误", f"批处理文件执行失败: {str(e)}")
        except Exception as e:
            self.status_var.set("进入主页命令执行出错")
            messagebox.showerror("错误", f"发生错误: {str(e)}")
        finally:
            # 3秒后恢复状态为就绪
            self.root.after(3000, lambda: self.status_var.set("就绪"))
    
    def show_adb_commands(self):
        """显示ADB命令界面"""
        self.clear_content()
        
        # 创建ADB命令界面
        adb_frame = ttk.LabelFrame(self.content_frame, text="ADB命令工具", padding="20")
        adb_frame.pack(fill=tk.BOTH, expand=True)
        
        # 常用命令按钮区域
        common_commands_frame = ttk.LabelFrame(adb_frame, text="常用命令", padding="10")
        common_commands_frame.pack(fill=tk.X, pady=10)
        
        commands = [
            ("设备列表", "devices"),
            ("重启设备", "reboot"),
            ("安装应用", "install app.apk"),
            ("卸载应用", "uninstall com.ht.smartseal")
        ]
        
        # 创建按钮网格
        btn_frame = ttk.Frame(common_commands_frame)
        btn_frame.pack(fill=tk.X)
        
        row, col = 0, 0
        for text, cmd in commands:
            ttk.Button(btn_frame, text=text, 
                      command=lambda c=cmd: self.execute_adb_command(c)).grid(
                          row=row, column=col, padx=5, pady=5, sticky=tk.W+tk.E)
            col += 1
            if col > 1:
                col = 0
                row += 1
        
        # 自定义命令区域
        custom_cmd_frame = ttk.LabelFrame(adb_frame, text="自定义命令", padding="10")
        custom_cmd_frame.pack(fill=tk.X, pady=10)
        
        self.adb_cmd_var = tk.StringVar()
        ttk.Entry(custom_cmd_frame, textvariable=self.adb_cmd_var, width=50).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        ttk.Button(custom_cmd_frame, text="执行", 
                  command=lambda: self.execute_adb_command(self.adb_cmd_var.get())).pack(side=tk.RIGHT, padx=5)
        
        # 命令输出区域
        output_frame = ttk.LabelFrame(adb_frame, text="命令输出", padding="10")
        output_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.adb_output = scrolledtext.ScrolledText(output_frame, width=70, height=15, wrap=tk.WORD)
        self.adb_output.pack(fill=tk.BOTH, expand=True)
    
    def execute_adb_command(self, command):
        """执行ADB命令"""
        if not os.path.exists(self.adb_file):
            messagebox.showerror("错误", f"找不到ADB文件: {self.adb_file}")
            return
        
        self.adb_output.delete(1.0, tk.END)
        self.adb_output.insert(tk.END, f"执行命令: adb {command}\n")
        self.adb_output.insert(tk.END, f"[{datetime.now().strftime('%H:%M:%S')}] 正在执行...\n\n")
        self.root.update()
        
        try:
            # 执行ADB命令
            result = subprocess.run([self.adb_file] + command.split(), 
                                   capture_output=True, text=True, cwd=self.current_dir, timeout=30)
            
            # 显示输出结果
            self.adb_output.insert(tk.END, "命令输出:\n")
            if result.stdout:
                self.adb_output.insert(tk.END, result.stdout)
            if result.stderr:
                self.adb_output.insert(tk.END, "错误输出:\n")
                self.adb_output.insert(tk.END, result.stderr)
            
            self.adb_output.insert(tk.END, f"\n[{datetime.now().strftime('%H:%M:%S')}] 执行完成\n")
        except Exception as e:
            self.adb_output.insert(tk.END, f"\n错误: {str(e)}")
        
        # 滚动到底部
        self.adb_output.see(tk.END)
    
    def show_system_info(self):
        """显示系统信息"""
        self.clear_content()
        
        # 创建系统信息界面
        info_frame = ttk.LabelFrame(self.content_frame, text="系统信息", padding="20")
        info_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建信息表格
        info_table = ttk.Treeview(info_frame, columns=("item", "value"), show="headings", height=15)
        info_table.heading("item", text="项目")
        info_table.heading("value", text="信息")
        info_table.column("item", width=150, anchor=tk.W)
        info_table.column("value", width=400, anchor=tk.W)
        info_table.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # 添加分隔线样式
        style = ttk.Style()
        style.configure("Treeview", rowheight=25)
        
        # 系统信息
        system_info = [
            ("操作系统", sys.platform),
            ("当前目录", self.current_dir),
            ("ADB文件", self.adb_file),
            ("ADB文件存在", str(os.path.exists(self.adb_file))),
            ("当前时间", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        ]
        
        # 添加信息到表格
        for item, value in system_info:
            info_table.insert("", tk.END, values=(item, value))
        
        # 添加刷新按钮
        ttk.Button(info_frame, text="刷新信息", command=self.show_system_info).pack(pady=10)
    
    def show_about(self):
        """显示关于工具信息"""
        self.clear_content()
        
        # 创建关于界面
        about_frame = ttk.LabelFrame(self.content_frame, text="关于工具", padding="20")
        about_frame.pack(fill=tk.BOTH, expand=True)
        
        # 工具信息
        info_text = "印章机维护工具\n\n"
        info_text += "版本: 1.0.0\n"
        info_text += "发布日期: 2025年9月\n\n"
        info_text += "功能说明:\n"
        info_text += "- 提供简单直观的UI界面，方便操作印章机\n"
        info_text += "- 快速进入印章机主界面\n"
        info_text += "- 执行ADB命令管理设备\n"
        info_text += "- 查看系统和设备信息\n\n"
        info_text += "使用说明:\n"
        info_text += "1. 确保印章机已通过USB连接到电脑\n"
        info_text += "2. 确保驱动程序已正确安装\n"
        info_text += "3. 点击左侧菜单选择相应功能"
        
        # 显示信息
        about_label = ttk.Label(about_frame, text=info_text, font=("SimHei", 10), justify=tk.LEFT)
        about_label.pack(pady=20, anchor=tk.CENTER)
        
        # 添加版权信息
        copyright_label = ttk.Label(about_frame, text="西安汉唐云风科技有限公司", font=("SimHei", 9))
        copyright_label.pack(side=tk.BOTTOM, pady=20)

if __name__ == "__main__":
    # 确保以管理员权限运行（可选，某些情况下可能需要）
    try:
        if sys.platform == 'win32':
            # 检查是否以管理员权限运行
            is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
            if not is_admin:
                # 可选：如果不是管理员，可以选择提示用户
                pass
    except:
        pass
        
    root = tk.Tk()
    app = SealMachineTool(root)
    root.mainloop()