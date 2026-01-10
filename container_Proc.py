import config
Topic_DarkCyan = config.Topic_DarkCyan
tk = config.tk

text_spacing = 80  #间距

label_proc_top = None   

label_proc_msg1 = None
label_proc_afig1 = None
label_proc_bfig1 = None
label_proc_out1 = None

label_proc_msg2 = None
label_proc_afig2 = None
label_proc_bfig2 = None
label_proc_out2 = None  

label_proc_msg3 = None
label_proc_afig3 = None
label_proc_bfig3 = None
label_proc_out3 = None  

label_proc_msg4 = None
label_proc_afig4 = None
label_proc_bfig4 = None
label_proc_out4 = None  

label_proc_msg5 = None
label_proc_afig5 = None
label_proc_bfig5 = None
label_proc_out5 = None  


def update_tbproc_label(tk_label, *new_texts):
    if tk_label and new_texts:
        # 第一个参数作为状态，决定颜色
        status = str(new_texts[0]).lower()
        if status == "正常":
            fg_color = "green"
        elif status == "failed":
            fg_color = "red"
        elif status == "warning":
            fg_color = "yellow"
        else:
            fg_color = "white"  # 默认颜色

        # 把所有参数转成字符串并拼接，中间用空格分隔
        combined_text = " ".join(str(text) for text in new_texts)

        tk_label.config(text=combined_text, fg=fg_color, font=("Arial", 9))
    else:
        print("invalid tk_label or no text provided")

def data_tbproc_label_init(root,container_proc):
    global label_proc_top
    global label_proc_msg1,label_proc_afig1,label_proc_bfig1,label_proc_out1
    global label_proc_msg2,label_proc_afig2,label_proc_bfig2,label_proc_out2
    global label_proc_msg3,label_proc_afig3,label_proc_bfig3,label_proc_out3
    global label_proc_msg4,label_proc_afig4,label_proc_bfig4,label_proc_out4
    global label_proc_msg5,label_proc_afig5,label_proc_bfig5,label_proc_out5

    label_proc_top = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_top.place(x=container_proc.winfo_x()+10,y=container_proc.winfo_y()+10)

    root.update()
    label_proc_msg1 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_msg1.place(x=container_proc.winfo_x()+20,y=label_proc_top.winfo_y()+30)
    root.update()
    label_proc_afig1 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_afig1.place(x=container_proc.winfo_x()+35,y=label_proc_msg1.winfo_y()+20)
    label_proc_bfig1 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_bfig1.place(x=container_proc.winfo_x()+35,y=label_proc_msg1.winfo_y()+40)
    label_proc_out1 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_out1.place(x=container_proc.winfo_x()+55,y=label_proc_msg1.winfo_y()+40)

    root.update()
    label_proc_msg2 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_msg2.place(x=container_proc.winfo_x()+20,y=label_proc_msg1.winfo_y()+text_spacing)
    root.update()
    label_proc_afig2 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_afig2.place(x=container_proc.winfo_x()+35,y=label_proc_msg2.winfo_y()+20)
    label_proc_bfig2 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_bfig2.place(x=container_proc.winfo_x()+35,y=label_proc_msg2.winfo_y()+40)
    label_proc_out2 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_out2.place(x=container_proc.winfo_x()+55,y=label_proc_msg2.winfo_y()+40)

    root.update()
    label_proc_msg3 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_msg3.place(x=container_proc.winfo_x()+20,y=label_proc_msg2.winfo_y()+text_spacing)
    root.update()
    label_proc_afig3 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_afig3.place(x=container_proc.winfo_x()+35,y=label_proc_msg3.winfo_y()+20)
    label_proc_bfig3 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_bfig3.place(x=container_proc.winfo_x()+35,y=label_proc_msg3.winfo_y()+40)
    label_proc_out3 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_out3.place(x=container_proc.winfo_x()+55,y=label_proc_msg3.winfo_y()+40)

    root.update()
    label_proc_msg4 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_msg4.place(x=container_proc.winfo_x()+20,y=label_proc_msg3.winfo_y()+text_spacing)
    root.update()
    label_proc_afig4 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_afig4.place(x=container_proc.winfo_x()+35,y=label_proc_msg4.winfo_y()+20)
    label_proc_bfig4 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_bfig4.place(x=container_proc.winfo_x()+35,y=label_proc_msg4.winfo_y()+40)
    label_proc_out4 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_out4.place(x=container_proc.winfo_x()+55,y=label_proc_msg4.winfo_y()+40)

    root.update()
    label_proc_msg5 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_msg5.place(x=container_proc.winfo_x()+20,y=label_proc_msg4.winfo_y()+text_spacing)
    root.update()
    label_proc_afig5 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_afig5.place(x=container_proc.winfo_x()+35,y=label_proc_msg5.winfo_y()+20)
    label_proc_bfig5 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_bfig5.place(x=container_proc.winfo_x()+35,y=label_proc_msg5.winfo_y()+40)
    label_proc_out5 = tk.Label(root, text="", font=("Arial", 14), bg=Topic_DarkCyan,fg="black")
    label_proc_out5.place(x=container_proc.winfo_x()+55,y=label_proc_msg5.winfo_y()+40)

def data_tbproc_label_clear():
    global label_proc_top
    global label_proc_msg1,label_proc_afig1,label_proc_bfig1,label_proc_out1
    global label_proc_msg2,label_proc_afig2,label_proc_bfig2,label_proc_out2
    global label_proc_msg3,label_proc_afig3,label_proc_bfig3,label_proc_out3
    global label_proc_msg4,label_proc_afig4,label_proc_bfig4,label_proc_out4
    global label_proc_msg5,label_proc_afig5,label_proc_bfig5,label_proc_out5
    
    update_tbproc_label(label_proc_top,"")

    update_tbproc_label(label_proc_msg1,"")
    update_tbproc_label(label_proc_afig1,"")
    update_tbproc_label(label_proc_bfig1,"")
    update_tbproc_label(label_proc_out1,"")

    update_tbproc_label(label_proc_msg2,"")
    update_tbproc_label(label_proc_afig2,"")
    update_tbproc_label(label_proc_bfig2,"")
    update_tbproc_label(label_proc_out2,"")

    update_tbproc_label(label_proc_msg3,"")
    update_tbproc_label(label_proc_afig3,"")
    update_tbproc_label(label_proc_bfig3,"")
    update_tbproc_label(label_proc_out3,"")

    update_tbproc_label(label_proc_msg4,"")
    update_tbproc_label(label_proc_afig4,"")
    update_tbproc_label(label_proc_bfig4,"")
    update_tbproc_label(label_proc_out4,"")

    update_tbproc_label(label_proc_msg5,"")
    update_tbproc_label(label_proc_afig5,"")
    update_tbproc_label(label_proc_bfig5,"")
    update_tbproc_label(label_proc_out5,"")