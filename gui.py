#Использованные модули

import tkinter as tk
from tkinter import *
from tkinter import messagebox
import logic

#Класс

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Castle Textenstein: TKinter Text Quest Game")
        self.root.geometry("650x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#6d0000")
        
        self.logo_image = PhotoImage(file="assets/images/logo.png")
        
        label1 = Label(
            root, 
            image=self.logo_image,
            bg="#6d0000",
            highlightthickness=0,
            borderwidth=0
        )
        label1.place(x=0, y=0)

        self.game = logic.Core()
        
        self.boot()
        self.show_chapter()

    def boot(self):
        text_frame = tk.Frame(self.root, bg="#6d0000")
        text_frame.place(relx=0.5, rely=0.4, anchor="center", width=620, height=200)
        text_frame.pack_propagate(False)

        self.text_box = tk.Label(
            text_frame,
            text="",
            font=("Honda", 15),
            bg="#6d0000",  
            fg="white",
            wraplength=600,
            justify="left"
        )
        self.text_box.pack(pady=15, padx=15, fill=tk.BOTH, expand=True)

        inv_frame = tk.Frame(self.root, bg="#6d0000")
        inv_frame.place(relx=0.5, rely=0.65, anchor="center", width=300, height=30)
        
        self.item_label = tk.Label(
            inv_frame,
            text="Inventory: NONE",
            font=("Honda", 10),
            bg="#6d0000",
            fg="gray"
        )
        self.item_label.pack()

        self.button_frame = tk.Frame(self.root, bg="#6d0000")
        self.button_frame.place(relx=0.5, rely=0.75, anchor="center", width=400, height=80)
        
        self.button1 = tk.Button(
            self.button_frame,
            text="",
            font=("Honda", 15),
            bg="#6d0000",
            fg="white",
            activebackground="#6d0000",
            activeforeground="white",
            width=18,
            state="disabled",
            relief="flat",
            borderwidth=0
        )
        self.button1.pack(side="left", padx=5, pady=10)
        
        self.button2 = tk.Button(
            self.button_frame,
            text="",
            font=("Honda", 15),
            bg="#6d0000",
            fg="white",
            activebackground="#6d0000",
            activeforeground="white",
            width=18,
            state="disabled",
            relief="flat",
            borderwidth=0
        )
        self.button2.pack(side="left", padx=5, pady=10)

        self.quit_button = tk.Button(
            self.root,
            text="Exit",
            font=("Honda", 15),
            bg="#6d0000",
            fg="white",
            activebackground="#555555",
            activeforeground="white",
            command=self.quit_game,
            relief="flat",
            borderwidth=0
        )
        self.quit_button.place(relx=0.95, rely=0.95, anchor="se")

        self.reset_button = tk.Button(
            self.root,
            text="Reset",
            font=("Honda", 15),
            bg="#6d0000",
            fg="white",
            activebackground="#555555",
            activeforeground="white",
            command=self.reset,
            relief="flat",
            borderwidth=0
        )
        self.reset_button.place(relx=0.02, rely=0.95, anchor="sw", width=80, height=25)

    def update_items(self):
        items_text = self.game.get_items_text()
        self.item_label.config(text="Inventory: " + items_text)
    
    def show_chapter(self):
        info = self.game.get_chapter_info()
        
        self.text_box.config(text=info["text"])
        self.update_items()
        
        if self.game.game_over:
            self.end_game()
            return
        
        if info["one_btn"]:
            self.button1.config(
                text=info["btn1"],
                state="normal",
                command=lambda: self.choose_option(info["goto1"])
            )
            self.button2.config(text="", state="disabled")
        else:
            self.button1.config(
                text=info["btn1"],
                state="normal",
                command=lambda: self.choose_option(info["goto1"])
            )
            self.button2.config(
                text=info["btn2"],
                state="normal",
                command=lambda: self.choose_option(info["goto2"])
            )
    
    def choose_option(self, next_chap):
        self.game.go_to_chapter(next_chap)
        self.show_chapter()
    
    def end_game(self):
        self.button1.config(state="disabled")
        self.button2.config(state="disabled")
        
        text = self.text_box.cget("text")
        
        if "сбежали" in text:
            color = "white"
            title = "Победа!"
        else:
            color = "white"
            title = "Поражение"
        
        self.text_box.config(fg=color)
        messagebox.showinfo(title, text)

    def reset(self):
        if not self.game.game_over:
            reply = messagebox.askyesno("RESET", "Are you sure?")
            if not reply:
                return
        
        self.game.reset_game()
        self.text_box.config(fg="#FFFFFF")
        self.show_chapter()

    def quit_game(self):
        reply = messagebox.askyesno("EXIT", "Are you sure?")
        if reply:
            self.root.quit()