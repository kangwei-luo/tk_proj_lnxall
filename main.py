# -*- coding: gbk -*-
from tkinter import ttk  # 注意这里导入了ttk
from tkinter import messagebox,filedialog
import paramiko
from paramiko import RSAKey, ECDSAKey
import time
import threading
import re
from enum import Enum
import FuncButton as funcButton
import config
import textDisplay
import container_Proc

tk = config.tk

rathole_conn = config.rathole_conn
Topic_DarkCyan = config.Topic_DarkCyan




text_box = textDisplay.text_box
text_box_insert = textDisplay.text_box_insert



class ExecStatus(Enum):
    UNKNOWN = -1
    NORMAL  = 0
    ERROR = 1
    
private_key_path = ''
certificate_path = ''
def on_option_click(option_name):
    
    global private_key_path
    global certificate_path

    file_path = filedialog.askopenfilename(title=f"选择{option_name}文件")
    if file_path:
        if option_name == "private_key":
            private_key_path = file_path
            text_box_insert(f"\nprivate_key选择成功\n")
        elif option_name == "certificate":
            certificate_path = file_path
            text_box_insert(f"\ncertificate选择成功\n")
def show_options_with_animation(frame, labels, index=0):
    if index < len(labels):
        labels[index].pack(fill='x')
        frame.after(100, show_options_with_animation, frame, labels, index+1)
   
def on_button_click():
    if hasattr(on_button_click, 'option_frame') and on_button_click.option_frame.winfo_ismapped():
        hide_option_frame()
    else:
        if not hasattr(on_button_click, 'option_frame'):
            on_button_click.option_frame = tk.Frame(root, bg=Topic_DarkCyan, bd=1, relief=tk.SOLID)
            on_button_click.option_frame.place(x=btn.winfo_x(), y=btn.winfo_y() + btn.winfo_height())  #设置未生效
            on_button_click.labels = []

            lbl_private = tk.Label(on_button_click.option_frame, text="选择private_key", bg=Topic_DarkCyan, cursor="hand2")
            lbl_private.bind("<Enter>", on_enter)
            lbl_private.bind("<Leave>", on_leave)
            lbl_private.bind("<Button-1>", lambda e: on_option_click("private_key"))
            on_button_click.labels.append(lbl_private)

            lbl_cert = tk.Label(on_button_click.option_frame, text="选择certificate", bg=Topic_DarkCyan, cursor="hand2")
            lbl_cert.bind("<Enter>", on_enter)
            lbl_cert.bind("<Leave>", on_leave)
            lbl_cert.bind("<Button-1>", lambda e: on_option_click("certificate"))
            on_button_click.labels.append(lbl_cert)

        on_button_click.option_frame.pack(fill='x')

        for lbl in on_button_click.labels:
            if lbl.winfo_ismapped():
                lbl.pack_forget()

        show_options_with_animation(on_button_click.option_frame, on_button_click.labels)

        # 绑定全局点击事件，检测点击是否在option_frame外
        root.bind("<Button-1>", on_global_click, add="+")

def on_global_click(event):
    frame = on_button_click.option_frame
    if frame.winfo_ismapped():
        x1 = frame.winfo_rootx()
        y1 = frame.winfo_rooty()
        x2 = x1 + frame.winfo_width()
        y2 = y1 + frame.winfo_height()
        if not (x1 <= event.x_root <= x2 and y1 <= event.y_root <= y2):
            hide_option_frame()

def hide_option_frame():
    if hasattr(on_button_click, 'option_frame'):
        on_button_click.option_frame.pack_forget()
        # 解绑全局点击事件
        root.unbind("<Button-1>")

def on_enter(event):
    event.widget['fg'] = 'royalblue' 
def on_leave(event):
    event.widget['fg'] = 'black'  



def connect_gateway():
  
    gateway_id = entry.get()
    if not gateway_id:
        messagebox.showwarning("提示", "请输入网关ID！")
        return
    
    if not rathole_conn:
        messagebox.showwarning("failed", "请先连接rathole服务器！")
        return
    
    text_box_insert(f"\n正在连接到网关 {gateway_id}...\n")
    root.update()
    
    def background_connect():
      
        try:
            # 获取交互式shell
            config.gateway_conn = rathole_conn.invoke_shell()
            time.sleep(1)  # 等待shell初始化
            
            # 发送跳转命令
            config.gateway_conn.send(f"./ssh.py {gateway_id}\n")
            
            # 等待连接建立
            output = ""
            timeout = 20  # 20秒超时
            start_time = time.time()
            
            while time.time() - start_time < timeout:
                if config.gateway_conn.recv_ready():
                    output += config.gateway_conn.recv(1024).decode('gbk', errors='ignore')
                    if "password" in output.lower() or "密码" in output.lower():
                        # 如果提示输入密码，可以在这里处理
                        config.gateway_conn.send("\n")  # 发送空密码或实际密码
                    elif "#" in output or "$" in output:  # 检测到提示符
                        break
                time.sleep(1.5)
            
            if "#" not in output and "$" not in output:
                raise Exception("连接网关超时或失败")
            
            config.gateway_connected = True
            text_box_insert(f"网关 {gateway_id} 连接成功！\n")
            text_box_insert(output)

            funcButton.execute_command("\n")
            funcButton.execute_command('\n')

        except Exception as e:
            text_box_insert(f"网关连接失败: {str(e)}\n")
            if config.gateway_conn:
                config.gateway_conn.close()
            config.gateway_conn = None
            config.gateway_connected = False
        
    
    # 在后台执行网关连接
    threading.Thread(target=background_connect, daemon=True).start()


is_logged_in_rathole = False
def on_button_login():
    global rathole_conn 
    global private_key_path
    global certificate_path

    config.gateway_connected = False

    # 清空文本框
    if text_box:
        text_box.delete(1.0, tk.END)
        text_box_insert("正在处理...\n")
        root.update()
    
    # SSH连接参数
    hostname = 'rathole.lnxall.cn'
    port = 65022
    username = 'support'
    
    print("private_key_path:", private_key_path)
    print("certificate_path:", certificate_path)

    if private_key_path == '' or certificate_path ==  '':
       messagebox.showwarning("提示", "请先设置私钥和公钥证书路径！option:ConnSetup")
       text_box_insert("结束\n")
       return
    
   
    
    try:
        
        ########################### 1. 连接rathole ###########################
        # 尝试加载私钥(自动识别RSA或EC)
        try:
            private_key = RSAKey.from_private_key_file(private_key_path)
            text_box_insert("已加载RSA私钥\n")
        except paramiko.ssh_exception.SSHException:
            try:
                private_key = ECDSAKey.from_private_key_file(private_key_path)
                text_box_insert("已加载EC私钥\n")
            except Exception as e:
                raise Exception(f"无法加载私钥: {e}")
        
        # 尝试加载证书
        try:
            with open(certificate_path, 'r') as cert_file:
                certificate = cert_file.read().strip()
            private_key.load_certificate(certificate)
            text_box_insert("已加载公钥证书\n")
        except Exception as cert_error:
            text_box_insert(f"加载证书时出错，将仅使用私钥: {cert_error}\n")
        

        #调试过程：密钥证书写死


        # 建立SSH连接
        text_box_insert("正在连接rathole...\n")
        root.update()
        
        rathole_conn = paramiko.SSHClient()
        rathole_conn.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        rathole_conn.connect(
            hostname=hostname,
            port=port,
            username=username,
            pkey=private_key,
            timeout=10
        )
        
        text_box_insert("SSH连接 rathole 成功！\n")
        is_logged_in_rathole = True


        ########################### 2. 连接网关 ###########################
        connect_gateway()
        
    except Exception as e:
        messagebox.showerror("错误", f"操作失败:\n{e}")
        text_box_insert(f"\n错误信息:\n{e}\n")
        is_logged_in_rathole = False
    
       
def monitor_A():
    while True:
        if config.gateway_connected == True:
            # 通过主线程安全地修改字体颜色
            root.after(0, lambda: btn_login_in.config(fg="mediumblue"))
        else:
            root.after(0, lambda: btn_login_in.config(font=("微软雅黑", 15,"bold")))
        time.sleep(0.5)  # 每0.5秒检测一次



def toggle_fullscreen(event=None):
    global fullscreen
    fullscreen = not fullscreen
    root.attributes("-fullscreen", fullscreen)
    if fullscreen:
        # 获取屏幕宽高
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        # 这里你可以根据屏幕大小调整控件大小比例
        print(f"全屏模式，屏幕大小：{screen_width}x{screen_height}")
        # 例如调整字体大小、控件大小等
    else:
        # 退出全屏，恢复窗口大小
        root.geometry("1000x700")

# 创建主窗口
root = tk.Tk()
root.title("ttkbootstrap")
root.geometry("1000x700")  # 窗口大小
root.configure(bg=Topic_DarkCyan)  

# 绑定F11键切换全屏
root.bind("<F11>", toggle_fullscreen)
# 绑定Esc键退出全屏
root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))



# 创建标签，初始文本为空
status_label = tk.Label(root, text="", bg=Topic_DarkCyan, fg="blue")
status_label.place(x=100, y=50, width=100, height=30)

#设置标题栏
btn = tk.Button(root, text="ConnSetup", command=on_button_click, relief=tk.FLAT, borderwidth=0, bg=Topic_DarkCyan, activebackground=Topic_DarkCyan)
btn.place(x=10, y=10, width=80, height=30)
btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

btn = tk.Button(root, text="save", relief=tk.FLAT, borderwidth=0, bg=Topic_DarkCyan, activebackground=Topic_DarkCyan)
btn.place(x=90, y=10, width=80, height=30)
btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

btn_login_in = tk.Button(root, text="Login in",command=on_button_login, relief=tk.FLAT, borderwidth=0, bg=Topic_DarkCyan,activebackground=Topic_DarkCyan,font=("微软雅黑", 15,"bold"))
btn_login_in.place(x=25, y=50, width=100, height=30)
btn_login_in.bind("<Enter>", on_enter)
btn_login_in.bind("<Leave>", on_leave)
btn_login_in.lift()

# 创建输入框，放在按钮右边，距离按钮右边5像素
entry = tk.Entry(root, width=40,bg=Topic_DarkCyan)
entry.place(x=25 + 100 + 5, y=50, width=150, height=30)
# 设置默认内容
entry.insert(0, "218800000086")




#设置分割线 基于btn的y+40
btn_y = btn.winfo_y()
btn_height = btn.winfo_height()
separator_y = btn_y + btn_height + 40
separator = ttk.Separator(root, orient='horizontal')
separator.place(x=10, y=separator_y, width=980)


# 容器Frame2 功能选择
container_func = tk.Frame(root, bg="#f0f0f0", bd=2, relief="groove")  # 边框样式为凹槽
container_func.place(x=20, y=120, width=660, height=94)  # 精确定位容器位置和大小
container_func.configure(bg=Topic_DarkCyan)  

# 容器Frame3 流程打印
root.update()
container_proc = tk.Frame(root, bg="#f0f0f0", bd=2, relief="groove")  # 边框样式为凹槽
container_proc.place(x=container_func.winfo_x()+container_func.winfo_width()+5, y=120, width=300, height=560)  # 精确定位容器位置和大小
container_proc.configure(bg=Topic_DarkCyan)  

if container_proc:
    root.update()
    container_Proc.data_tbproc_label_init(root,container_proc)


root.update()  
# 嵌套标签
label_title = tk.Label(root, text="function & select", bg=Topic_DarkCyan, fg="white", font=("微软雅黑", 10))
label_title.place(x=container_func.winfo_x()+10, y=container_func.winfo_y()-12) 


#按钮
funcButton.funcButtonINit(container_func)


# 容器Frame 
container = tk.Frame(root, bg="#f0f0f0", bd=2, relief="groove")  
container.place(x=20, y=220, width=660, height=460)  
container.configure(bg=Topic_DarkCyan)  

if container:
    textDisplay.text_display(container)

    #test
    container_Proc.update_tbproc_label(container_Proc.label_proc_top,"日志存储")
    container_Proc.update_tbproc_label(container_Proc.label_proc_msg1,"检查 system")
    container_Proc.update_tbproc_label(container_Proc.label_proc_afig1,"┆")
    container_Proc.update_tbproc_label(container_Proc.label_proc_bfig1,"┆")
    container_Proc.update_tbproc_label(container_Proc.label_proc_out1,"正常","cpu频率:",20)

    container_Proc.update_tbproc_label(container_Proc.label_proc_msg2,"检查 collect_log.sh")
    container_Proc.update_tbproc_label(container_Proc.label_proc_afig2,"┆")
    container_Proc.update_tbproc_label(container_Proc.label_proc_bfig2,"┆")
    container_Proc.update_tbproc_label(container_Proc.label_proc_out2,"正常")

    container_Proc.update_tbproc_label(container_Proc.label_proc_msg3,"检查 temp")
    container_Proc.update_tbproc_label(container_Proc.label_proc_afig3,"┆")
    container_Proc.update_tbproc_label(container_Proc.label_proc_bfig3,"┆")
    container_Proc.update_tbproc_label(container_Proc.label_proc_out3,"正常")

    container_Proc.update_tbproc_label(container_Proc.label_proc_msg4,"检查 temp_detection.sh")
    container_Proc.update_tbproc_label(container_Proc.label_proc_afig4,"┆")
    container_Proc.update_tbproc_label(container_Proc.label_proc_bfig4,"┆")
    container_Proc.update_tbproc_label(container_Proc.label_proc_out4,"正常")
    

threading.Thread(target=monitor_A, daemon=True).start()

# 运行主循环
root.mainloop()
