import tkinter as tk
import random
import json
from enum import Enum
from tkinter import ttk, messagebox
from datetime import datetime
#bind 1 parameter event
#after 0 parameter


class GameForm:
    def __init__(self, root, words) -> None:
        self.frame = tk.Frame(root)
        self.frame.pack()
        self.words = words
        self.word_index=0
        self.smile_label=tk.Label(self.frame)
        self.happy_smile_image = tk.PhotoImage(file="right.png")
        self.sad_smile_image = tk.PhotoImage(file="wrong.png")
        self.show_new_word()
        
    def show_new_word(self):
        self.smile_label.grid_forget()
        self.word_label = tk.Label(self.frame, text=self.words[self.word_index])
        self.frame.after(2200, self.start_word_test)
        self.word_label.pack()
        self.text_boxes: list[tk.Entry] = []
        for i in range(len(self.words[self.word_index])):
            text_box = tk.Entry(self.frame, width=1)
            self.text_boxes.append((text_box))
            text_box.bind("<KeyRelease>", self.key_released)
        self.text_boxes[0].focus_set()
        self.text_box_index = 0

    def key_released(self, event):
        self.text_box_index += 1
        if self.text_box_index < len(self.text_boxes):
            self.text_boxes[self.text_box_index].focus_set()
        else:
            s="".join(list(tb.get() for tb in self.text_boxes))
            if s == self.words[self.word_index]:
                self.smile_label.config(image=self.happy_smile_image)
                self.smile_label.grid()
            else:
                self.smile_label.config(image=self.sad_smile_image)
                self.smile_label.grid()
            self.word_index+=1
            for tb in self.text_boxes:
                tb.grid_forget()
            if self.word_index==len(self.words):                
                self.frame.after(1000,lambda :messagebox.showinfo(message="Congrats"))
            else:
                self.frame.after(1000,self.show_new_word)
            

    def start_word_test(self):
        self.word_label.destroy()
        for i, tb in enumerate(self.text_boxes):
            tb.grid(column=i, row=0)


class WordsForm:
    def __init__(self, root, number_of_words, callback) -> None:
        self.frame = tk.Frame(root)
        self.textboxes = []
        for i in range(int(number_of_words)):
            textbox = tk.Entry(self.frame)
            textbox.bind("<Return>", self.word_added)
            self.textboxes.append(textbox)
        self.next_button = tk.Button(
            self.frame, text="Next", command=self.button_pressed
        )
        self.next_button.bind("<Return>", lambda _:self.button_pressed())
        self.textboxes[0].focus_set()
        self.focus_index=0
        self.callback = callback
        self.frame.pack()
        for tb in self.textboxes:
            tb.pack()
        self.next_button.pack()

    def button_pressed(self):
        self.frame.pack_forget()
        self.callback(list(tb.get() for tb in self.textboxes))


    def word_added(self, event):
        self.focus_index+=1
        if self.focus_index<len(self.textboxes):
            self.textboxes[self.focus_index].focus_set()
        else:
            self.next_button.focus_set()


class NumberOfWordsSelectoinForm:
    def __init__(self, root, callback) -> None:
        self.frame = tk.Frame(root)
        self.label = tk.Label(self.frame, text="Number of words")
        self.textbox = tk.Entry(self.frame)
        self.button = tk.Button(self.frame, text="Next", command=self.next_pressed)
        self.callback = callback
        self.textbox.bind("<Return>", lambda _: self.next_pressed())
        self.frame.pack()
        self.label.pack()
        self.textbox.pack()
        self.button.pack()

    def next_pressed(self):
        if self.textbox.get().isnumeric() and int(self.textbox.get()) > 0:
            self.frame.pack_forget()
            self.callback(self.textbox.get())
        else:
            messagebox.showerror(
                "Problem", f"{self.textbox.get()} is not a valid number"
            )




root = tk.Tk()
root.geometry("200x200")


def game_started(words):
    gf = GameForm(root, words)


def number_selected(number_of_words):
    wf = WordsForm(root, number_of_words, game_started)


ns = NumberOfWordsSelectoinForm(root, number_selected)
root.mainloop()
