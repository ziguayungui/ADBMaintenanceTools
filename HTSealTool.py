import tkinter as tk
from tkinter import messagebox, ttk, scrolledtext, filedialog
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
        self.adb_file = os.path.join(self.current_dir, "adb.exe")
        self.fastboot_file = os.path.join(self.current_dir, "fastboot.exe")
        self.android_log_bat = os.path.join(self.current_dir, "AndroidLOG.bat")
        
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
            ("ADB命令", self.show_adb_commands),
            ("FASTBOOT恢复", self.show_fastboot_menu),
            ("诊断日志", self.show_diagnostic_log),  # 新增诊断日志菜单项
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
            "• ADB命令：执行自定义ADB命令",
            "• FASTBOOT恢复：执行FASTBOOT恢复操作",
            "• 诊断日志：获取设备系统日志",  # 新增功能说明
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
            ("进入主页", "shell am start com.ht.smartseal/com.ht.smartseal.app.home.HomeActivity")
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
        
        # 添加安装应用按钮
        ttk.Button(btn_frame, text="安装应用", 
                  command=self.install_apk).grid(
                      row=row, column=col, padx=5, pady=5, sticky=tk.W+tk.E)
        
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
    
    def show_fastboot_menu(self):
        """显示FASTBOOT恢复菜单"""
        self.clear_content()
        
        # 创建FASTBOOT恢复菜单界面
        fastboot_frame = ttk.LabelFrame(self.content_frame, text="FASTBOOT恢复工具", padding="20")
        fastboot_frame.pack(fill=tk.BOTH, expand=True)
        
        # 警告信息
        warning_label = ttk.Label(fastboot_frame, text="警告：FASTBOOT操作可能会影响设备正常运行，请谨慎使用！", 
                                font=("SimHei", 11), foreground="red")
        warning_label.pack(pady=10, fill=tk.X)
        
        # 按钮区域
        buttons_frame = ttk.Frame(fastboot_frame)
        buttons_frame.pack(pady=20)
        
        # 重启恢复按钮
        ttk.Button(buttons_frame, text="重启恢复", width=20, 
                  command=self.fastboot_restart_recovery).pack(pady=10)
        
        # 操作说明
        info_frame = ttk.LabelFrame(fastboot_frame, text="操作说明", padding="10")
        info_frame.pack(fill=tk.X, pady=20)
        
        instructions = [
            "1. 确保设备已进入FASTBOOT模式",
            "2. 点击'重启恢复'按钮执行恢复操作",
            "3. 操作过程中请勿断开设备连接",
            "4. 操作完成后设备将自动重启"
        ]
        
        for instruction in instructions:
            ttk.Label(info_frame, text=instruction, font=("SimHei", 10)).pack(anchor=tk.W, pady=3)
        
        # 命令输出区域
        output_frame = ttk.LabelFrame(fastboot_frame, text="命令输出", padding="10")
        output_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.fastboot_output = scrolledtext.ScrolledText(output_frame, width=70, height=10, wrap=tk.WORD)
        self.fastboot_output.pack(fill=tk.BOTH, expand=True)
    
    def fastboot_restart_recovery(self):
        """执行FASTBOOT重启恢复操作"""
        if not os.path.exists(self.fastboot_file):
            messagebox.showerror("错误", f"找不到FASTBOOT文件: {self.fastboot_file}")
            return
        
        # 清空输出区域
        self.fastboot_output.delete(1.0, tk.END)
        
        # 执行第一条命令：设置活动分区为a
        self.execute_fastboot_command("set_active a")
        
        # 执行第二条命令：重启设备
        self.execute_fastboot_command("reboot")
        
        self.fastboot_output.insert(tk.END, f"\n[{datetime.now().strftime('%H:%M:%S')}] 重启恢复操作已完成\n")
        messagebox.showinfo("操作完成", "重启恢复操作已完成，设备将自动重启。")
    
    def execute_fastboot_command(self, command):
        """执行FASTBOOT命令"""
        self.fastboot_output.insert(tk.END, f"执行命令: fastboot {command}\n")
        self.fastboot_output.insert(tk.END, f"[{datetime.now().strftime('%H:%M:%S')}] 正在执行...\n")
        self.root.update()
        
        try:
            # 执行FASTBOOT命令 - 添加隐藏窗口参数
            if sys.platform == 'win32':
                # Windows系统下隐藏命令窗口
                result = subprocess.run([self.fastboot_file] + command.split(), 
                                       capture_output=True, text=True, cwd=self.current_dir, timeout=30,
                                       creationflags=subprocess.CREATE_NO_WINDOW)
            else:
                # 其他系统保持原有方式
                result = subprocess.run([self.fastboot_file] + command.split(), 
                                       capture_output=True, text=True, cwd=self.current_dir, timeout=30)
            
            # 显示输出结果
            if result.stdout:
                self.fastboot_output.insert(tk.END, result.stdout + "\n")
            if result.stderr:
                self.fastboot_output.insert(tk.END, result.stderr + "\n")
            
            self.fastboot_output.insert(tk.END, f"[{datetime.now().strftime('%H:%M:%S')}] 命令执行完成\n\n")
        except Exception as e:
            self.fastboot_output.insert(tk.END, f"\n错误: {str(e)}\n\n")
        
        # 滚动到底部
        self.fastboot_output.see(tk.END)
    
    def install_apk(self):
        """安装APK文件"""
        apk_file = filedialog.askopenfilename(
            title="选择APK文件",
            filetypes=[("APK文件", "*.apk"), ("所有文件", "*.*")]
        )
        
        if apk_file:
            self.execute_adb_command(f"install -r {apk_file}")
    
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
            # 执行ADB命令 - 添加隐藏窗口参数
            if sys.platform == 'win32':
                # Windows系统下隐藏命令窗口
                result = subprocess.run([self.adb_file] + command.split(), 
                                       capture_output=True, text=True, cwd=self.current_dir, timeout=30,
                                       creationflags=subprocess.CREATE_NO_WINDOW)
            else:
                # 其他系统保持原有方式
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
            ("FASTBOOT文件", self.fastboot_file),
            ("FASTBOOT文件存在", str(os.path.exists(self.fastboot_file))),
            ("AndroidLOG.bat", self.android_log_bat),  # 新增日志批处理文件信息
            ("AndroidLOG.bat存在", str(os.path.exists(self.android_log_bat))),  # 新增文件存在状态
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
        info_text += "- 执行ADB命令管理设备\n"
        info_text += "- 安装应用程序到设备\n"
        info_text += "- 快速进入主页\n"
        info_text += "- 执行FASTBOOT恢复操作\n"
        info_text += "- 获取设备系统日志\n"  # 新增功能说明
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
    
    def show_diagnostic_log(self):
        """显示诊断日志界面"""
        self.clear_content()
        
        # 创建诊断日志界面
        log_frame = ttk.LabelFrame(self.content_frame, text="诊断日志工具", padding="20")
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        # 警告信息
        warning_label = ttk.Label(log_frame, text="注意：获取日志可能需要较长时间，请耐心等待。", 
                                font=("SimHei", 10), foreground="blue")
        warning_label.pack(pady=10, fill=tk.X)
        
        # 按钮区域
        buttons_frame = ttk.Frame(log_frame)
        buttons_frame.pack(pady=20)
        
        # 获取设备系统日志按钮
        ttk.Button(buttons_frame, text="获取设备系统日志", width=25, 
                  command=self.get_device_logs).pack(pady=10)
        
        # 操作说明
        info_frame = ttk.LabelFrame(log_frame, text="操作说明", padding="10")
        info_frame.pack(fill=tk.X, pady=20)
        
        instructions = [
            "1. 确保设备已通过USB连接到电脑并处于正常运行状态",
            "2. 点击'获取设备系统日志'按钮开始收集日志",
            "3. 日志文件将保存在当前目录下以时间命名的文件夹中",
            "4. 收集完成后会显示提示信息"
        ]
        
        for instruction in instructions:
            ttk.Label(info_frame, text=instruction, font=("SimHei", 10)).pack(anchor=tk.W, pady=3)
        
        # 命令输出区域
        output_frame = ttk.LabelFrame(log_frame, text="命令输出", padding="10")
        output_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.log_output = scrolledtext.ScrolledText(output_frame, width=70, height=15, wrap=tk.WORD)
        self.log_output.pack(fill=tk.BOTH, expand=True)
    
    def get_device_logs(self):
        """执行AndroidLOG.bat文件获取设备系统日志"""
        if not os.path.exists(self.android_log_bat):
            messagebox.showerror("错误", f"找不到AndroidLOG.bat文件: {self.android_log_bat}")
            return
        
        # 清空输出区域
        self.log_output.delete(1.0, tk.END)
        
        # 显示执行信息
        self.log_output.insert(tk.END, f"[{datetime.now().strftime('%H:%M:%S')}] 开始执行AndroidLOG.bat...\n")
        self.log_output.insert(tk.END, "这可能需要一些时间，请稍候...\n\n")
        self.root.update()
        
        try:
            # 执行批处理文件 - 添加隐藏窗口参数
            if sys.platform == 'win32':
                # Windows系统下隐藏命令窗口
                result = subprocess.run([self.android_log_bat], 
                                       capture_output=True, text=True, cwd=self.current_dir, 
                                       creationflags=subprocess.CREATE_NO_WINDOW)
            else:
                # 其他系统保持原有方式
                result = subprocess.run([self.android_log_bat], 
                                       capture_output=True, text=True, cwd=self.current_dir)
            
            # 显示输出结果
            if result.stdout:
                self.log_output.insert(tk.END, "批处理输出:\n")
                self.log_output.insert(tk.END, result.stdout)
            if result.stderr:
                self.log_output.insert(tk.END, "错误输出:\n")
                self.log_output.insert(tk.END, result.stderr)
            
            self.log_output.insert(tk.END, f"\n[{datetime.now().strftime('%H:%M:%S')}] 日志收集完成\n")
            messagebox.showinfo("操作完成", "设备系统日志收集已完成，文件已保存到当前目录下的日志文件夹中。")
        except Exception as e:
            self.log_output.insert(tk.END, f"\n错误: {str(e)}")
            messagebox.showerror("错误", f"执行AndroidLOG.bat时出错: {str(e)}")
        
        # 滚动到底部
        self.log_output.see(tk.END)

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