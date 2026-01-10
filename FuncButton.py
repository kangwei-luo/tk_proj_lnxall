import config
import time
import threading
import container_Proc
import textDisplay
from tkinter import messagebox, scrolledtext,filedialog
from enum import Enum
import re

tk = config.tk
Topic_DarkCyan = config.Topic_DarkCyan

text_box_insert = textDisplay.text_box_insert

class ExecStatus(Enum):
    UNKNOWN = -1
    NORMAL  = 0
    ERROR = 1


btn1 = None
btn2 = None


# 回调-按钮
def on_enter_btn(event):
    event.widget['bg'] = '#EAF6FF'  
    event.widget['fg'] = 'royalblue'     

def on_leave_btn(event,default_bg, default_fg):
    event.widget['bg'] = default_bg
    event.widget['fg'] = default_fg

def safe_str_to_int(s):
    s = s.strip()  # 去除首尾空白和换行
    if s.isdigit():
        return int(s)
    else:
        return None

def execute_command(command):
    
    text_insert_lock = threading.Lock()
    with text_insert_lock:
      
        if not config.gateway_connected or not config.gateway_conn:
            messagebox.showwarning("failed", "请先成功连接网关！")
            return
        
        if not command:
            messagebox.showwarning("提示", "请输入命令！")
            return
        if command == "\n":
            pass
        else:
            text_box_insert(f"\n执行命令: {command}\n")
          
        
        
        try:
            # 发送命令
            config.gateway_conn.send(command + "\n")
            
            # 获取命令输出
            output = ""
            timeout = 10  # 10秒超时
            start_time = time.time()
            prompt_received = False
            
            while time.time() - start_time < timeout:
                if config.gateway_conn.recv_ready():
                    output += config.gateway_conn.recv(4096).decode('utf-8', errors='ignore')
                    if "#" in output or "$" in output:  # 检测到新的提示符
                        prompt_received = True
                        break
                time.sleep(0.1)
            
            if not prompt_received:
                text_box_insert("命令执行超时，部分输出:\n")
            
            # 清理输出(移除回显的命令和最后的提示符)
            output_clean = re.sub(rf"^{re.escape(command)}\r?\n", "", output)
            output_clean = re.sub(r"\r?\n.*?[#\$] ?$", "", output_clean)
            output_clean = output_clean.strip()

            text_box_insert(output_clean)   
            print("-----------------------------------------------") 
            print("output输出:", repr(output))
            print("output_clean输出:", repr(output_clean))
            return output_clean
      
            
        except Exception as e:
            text_box_insert(f"命令执行失败: {str(e)}\n")


def Log_Analysis():

    global btn1,btn2

    container_Proc.data_tbproc_label_clear()
    container_Proc.update_tbproc_label(container_Proc.label_proc_top,btn1.cget("text"))

    if not config.gateway_connected or not config.gateway_conn:
        messagebox.showwarning("failed", "请先成功连接网关！")
        return

    change_flag = False
    text_box_insert(f"\n[{btn1.cget("text")}]\n")
    text_box_insert("\n正在检查etc/config/system中的'/var/log/messages'\n")

    text_insert_lock = threading.Lock()

    #1，/etc/config/system
    with text_insert_lock:
        cmd = "cat /etc/config/system"
 
        container_Proc.update_tbproc_label(container_Proc.label_proc_msg1,"检查 system")
        container_Proc.update_tbproc_label(container_Proc.label_proc_afig1,"┆")
        container_Proc.update_tbproc_label(container_Proc.label_proc_bfig1,"┆")
 
        output = execute_command(cmd)
        print("output",output)
        if output and  "/var/log/messages" in output:
            text_box_insert("\n日志正常\n")
            container_Proc.update_tbproc_label(container_Proc.label_proc_out1,"正常")
        elif  output and  (("/var/log/messsages" in output) or ('/tmp/log/messsages' in output)):

            text_box_insert("\n日志异常\n")
            text_box_insert("\n正在尝试修改...\n")
            container_Proc.update_tbproc_label(container_Proc.label_proc_out1,"failed")
            cmd1 = 'sed -i "s|log/messsages|log/messages|g" /etc/config/system'
            output = execute_command(cmd1)
            
            time.sleep(0.5)  
            
            output = execute_command(cmd)
            print("output2",output)
            if output and  (("/var/log/messages" in output) or ('/tmp/log/messages' in output)):
                text_box_insert("\n修改成功\n") 
                change_flag = True
                container_Proc.update_tbproc_label(container_Proc.label_proc_out1,"正常")
            elif output and (("/var/log/messsages" in output) or ('/tmp/log/messsages' in output)):
                text_box_insert("\n修改失败\n")
                text_box_insert(f"\n[{btn1.cget("text")}] 失败\n","red")
                return
        else:
            text_box_insert("\n/etc/config/system 未知错误,文件内容不符合\n")
            text_box_insert(f"\n[{btn1.cget("text")}] 失败\n","red")
            container_Proc.update_tbproc_label(container_Proc.label_proc_out1,"failed")
            return

    #2，/lib/dyiot/bin/collect_log.sh
    time.sleep(1)  
    with text_insert_lock:
        cmd = "cat /lib/dyiot/bin/collect_log.sh"
        container_Proc.update_tbproc_label(container_Proc.label_proc_msg2,"检查 collect_log.sh")
        container_Proc.update_tbproc_label(container_Proc.label_proc_afig2,"┆")
        container_Proc.update_tbproc_label(container_Proc.label_proc_bfig2,"┆")

        output2 = execute_command(cmd)
        if output2 and  "rm -rf messages.old" not in output2 and  "tar.gz messages*" in output2:
            text_box_insert("\n日志正常\n")
            container_Proc.update_tbproc_label(container_Proc.label_proc_out2,"正常")
        elif  output2 and  "rm -rf messages.old"  in output2 and  "tar.gz messages.old" in output2:
            text_box_insert("\n日志异常\n")
            text_box_insert("\n正在尝试修改...\n")
            container_Proc.update_tbproc_label(container_Proc.label_proc_out1,"failed")
            cmd1 = 'sed -i "s|rm -rf messages.old||g" /lib/dyiot/bin/collect_log.sh'
            cmd2 = 'sed -i "s|tar.gz messages.old*|tar.gz messages*|g" /lib/dyiot/bin/collect_log.sh'
            output2 = execute_command(cmd1)
            output2 = execute_command(cmd2)

            time.sleep(0.5)  
            output2 = execute_command(cmd)
            if output2 and  "rm -rf messages.old" not in output2 and  "tar.gz messages*" in output2:
                text_box_insert("\n修改成功\n") 
                container_Proc.update_tbproc_label(container_Proc.label_proc_out2,"正常")
                change_flag = True
            else:
                text_box_insert("\n修改失败\n")
                text_box_insert(f"\n[{btn1.cget("text")}] 失败\n","red")
                return
        else:
            text_box_insert("\n/lib/dyiot/bin/collect_log.sh 未知错误,文件内容不符合\n")
            text_box_insert(f"\n[{btn1.cget("text")}] 失败\n","red")
            container_Proc.update_tbproc_label(container_Proc.label_proc_out2,"failed")
            return
    
    if change_flag == True:
        cmd1 = "/etc/init.d/log restart"
        cmd2 = "/etc/init.d/cron restart"
        cmd3 = "/etc/init.d/system restart"
        execute_command(cmd1)
        execute_command(cmd2)
        execute_command(cmd3)
        text_box_insert(f"\n[{btn1.cget("text")}] 修改成功\n","mediumblue")
        container_Proc.update_tbproc_label(container_Proc.label_proc_msg3,"检查结束")
    else:
        text_box_insert(f"\n[{btn1.cget("text")}] 完成 无需修改\n","mediumblue")
        container_Proc.update_tbproc_label(container_Proc.label_proc_msg3,"检查结束")

def Temp_Detection():

    global btn1,btn2
     
    if not config.gateway_connected or not config.gateway_conn:
        messagebox.showwarning("failed", "请先成功连接网关！")
        return
    
    container_Proc.data_tbproc_label_clear()
    container_Proc.update_tbproc_label(container_Proc.label_proc_top,btn2.cget("text"))

    temp_abnormal = ExecStatus.UNKNOWN
    freq_abnormal = ExecStatus.UNKNOWN
    text_box_insert(f"\n[{btn2.cget("text")}]\n",)
    text_box_insert("\n正在检查CPU温度'\n")

    text_insert_lock = threading.Lock()

    #1，
    with text_insert_lock:
        output_temp = execute_command("cat /sys/class/thermal/thermal_zone0/temp")

        container_Proc.update_tbproc_label(container_Proc.label_proc_msg1,"检查 temp")
        container_Proc.update_tbproc_label(container_Proc.label_proc_afig1,"┆")
        container_Proc.update_tbproc_label(container_Proc.label_proc_bfig1,"┆")

        output_temp_int = safe_str_to_int(output_temp)
        if output_temp_int == None:
            text_box_insert("\n[output_temp]结果非有效字符串，请重试\n")
            return
        if output_temp_int < 75000:
            text_box_insert("\ncpu温度正常\n")
            temp_abnormal =  ExecStatus.NORMAL
            container_Proc.update_tbproc_label(container_Proc.label_proc_out1,"正常"," cpu温度:",output_temp_int/1000)
        elif  output_temp_int > 75000:
            text_box_insert("\ncpu温度异常\n")
            temp_abnormal =  ExecStatus.ERROR
            container_Proc.update_tbproc_label(container_Proc.label_proc_out1,"warning"," cpu温度:",output_temp_int/1000)
        else:
            return

    #2，
    time.sleep(0.5)  
    with text_insert_lock:
        output_cur_freq = execute_command("cat /sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_cur_freq")
        container_Proc.update_tbproc_label(container_Proc.label_proc_msg2,"检查 cpuinfo")
        container_Proc.update_tbproc_label(container_Proc.label_proc_afig2,"┆")
        container_Proc.update_tbproc_label(container_Proc.label_proc_bfig2,"┆")
        output_max_freq = execute_command("cat /sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq")


        output_cur_freq_int = safe_str_to_int(output_cur_freq)
        output_max_freq_int = safe_str_to_int(output_max_freq)

        if output_cur_freq_int == None:
            text_box_insert("\n[cur_freq]结果非有效字符串，请重试\n")
            return
        elif output_max_freq_int == None:
            text_box_insert("\n[max_freq]结果非有效字符串，请重试\n")
            return
        if output_cur_freq_int > output_max_freq_int/4:
            text_box_insert("\ncpu频率正常\n")
            freq_abnormal = ExecStatus.NORMAL
            container_Proc.update_tbproc_label(container_Proc.label_proc_out2,"正常"," cpu频率:",output_cur_freq_int,"cpu最大频率:",output_max_freq_int)
        elif output_cur_freq_int < output_max_freq_int/4:
            text_box_insert("\ncpu频率较低\n")
            freq_abnormal = ExecStatus.ERROR
            container_Proc.update_tbproc_label(container_Proc.label_proc_out2,"warning"," cpu频率:",output_cur_freq_int,"cpu最大频率:",output_max_freq_int)
        else:
            return
        
    container_Proc.update_tbproc_label(container_Proc.label_proc_msg3,"检查结束")
    
    if temp_abnormal == ExecStatus.UNKNOWN:
        text_box_insert(f"\n[{btn2.cget("text")}] cpu温度未知\n","yellow")
    elif temp_abnormal == ExecStatus.NORMAL:
        text_box_insert(f"\n[{btn2.cget("text")}] cpu温度正常\n","mediumblue")
    elif temp_abnormal == ExecStatus.ERROR:
        text_box_insert(f"\n[{btn2.cget("text")}] cpu温度异常\n","red")

    if freq_abnormal == ExecStatus.UNKNOWN:
        text_box_insert(f"\n[{btn2.cget("text")}] cpu频率未知\n","yellow")
    elif freq_abnormal == ExecStatus.NORMAL:
        text_box_insert(f"\n[{btn2.cget("text")}] cpu频率正常\n","mediumblue")
    elif freq_abnormal == ExecStatus.ERROR:
        text_box_insert(f"\n[{btn2.cget("text")}] cpu频率较低\n","red")


  
_log_analysis_lock = threading.Lock()
def Files_copy():
    if not config.gateway_connected or not config.gateway_conn:
        messagebox.showwarning("failed", "请先成功连接网关！")
        return

def Log_Analysis_thread():
    threading.Thread(target=Log_Analysis, daemon=True).start()

def Temp_Detection_thread():
    if _log_analysis_lock.locked():
        print("日志分析正在进行，请稍候...")
        return
    def target():
        with _log_analysis_lock:
            Temp_Detection()

    threading.Thread(target=target, daemon=True).start()

def Files_copy_thread():
    threading.Thread(target=Files_copy, daemon=True).start()


def funcButtonINit(container_func):
    print("AAA")
    if container_func:
        global btn1,btn2
        #日志存储
        btn1 = tk.Button(container_func,command=Log_Analysis_thread, text="日志存储", relief=tk.RAISED, borderwidth=0.4, bg=Topic_DarkCyan,fg="white")
        btn1.place(x=10, y=50, width=100, height=30)
        btn1.default_bg = btn1.cget('bg')
        btn1.default_fg = btn1.cget('fg')
        btn1.bind("<Enter>", on_enter_btn)
        btn1.bind("<Leave>", lambda event: on_leave_btn(event, btn1.default_bg, btn1.default_fg))

        btn2 = tk.Button(container_func,command=Temp_Detection_thread, text="温度检测", relief=tk.RAISED, borderwidth=0.4, bg=Topic_DarkCyan,fg="white")
        btn2.place(x=130, y=50, width=100, height=30)
        btn2.default_bg = btn2.cget('bg')
        btn2.default_fg = btn2.cget('fg')
        btn2.bind("<Enter>", on_enter_btn)
        btn2.bind("<Leave>", lambda event: on_leave_btn(event, btn2.default_bg, btn2.default_fg))

        #日志存储
        btn3 = tk.Button(container_func,command=Files_copy_thread, text="文件拷贝", relief=tk.RAISED, borderwidth=0.4, bg=Topic_DarkCyan,fg="white")
        btn3.place(x=250, y=50, width=100, height=30)
        btn3.default_bg = btn3.cget('bg')
        btn3.default_fg = btn3.cget('fg')
        btn3.bind("<Enter>", on_enter_btn)
        btn3.bind("<Leave>", lambda event: on_leave_btn(event, btn3.default_bg, btn3.default_fg))
