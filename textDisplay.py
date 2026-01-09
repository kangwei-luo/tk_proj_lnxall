import config

Topic_DarkCyan = config.Topic_DarkCyan
tk = config.tk
def disable_user_edit(event):
    # 阻止所有键盘输入和鼠标右键菜单等事件
    return "break"
def block_focus(event):
    # 阻止文本框获得焦点，避免弹出软键盘
    return "break"


text_box = None  

def text_display(container):
    global text_box
    text_box = tk.Text(container, wrap='word',bg=Topic_DarkCyan, fg='white')
    text_box.place(x=container.winfo_x()+10, y=container.winfo_y()+190, width=450, height=260)  
    text_box_insert("这里是打印输出内容...\n")
    text_box.bind("<Key>", disable_user_edit)
    text_box.bind("<FocusIn>", block_focus)
    text_box.tag_config("mediumblue", foreground="mediumblue")   
    text_box.tag_config("red", foreground="red")
    # text_box.bind("<Button-3>", disable_user_edit)  # 右键菜单

def text_box_insert(strstr,color=None):
    global text_box
    text_box.insert(tk.END, f"{strstr}",color)
    text_box.see(tk.END)  # 再次滚动到底部