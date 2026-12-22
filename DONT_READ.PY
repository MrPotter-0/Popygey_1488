#Не воспринимайте файл всерьез. пожалуйста.
import tkinter as tk
from PySide6.QtWidgets import QApplication, QMessageBox
import sys
import os
import random
import time
import turtle
import math
import telebot
import random
from telebot import apihelper
import matplotlib
import webbrowser
import subprocess
from datetime import datetime
import serial
import winsound
import streamlit as st
import requests
from fastapi import FastAPI
import string as strp
from fastapi.middleware.cors import CORSMiddleware
import string
from flask import Flask, jsonify
import sqlite3
import threading
import json

app = Flask(__name__)
@app.route("/app", methods=['POST'])
def popa():
    return jsonify({"Твоя мама": "Шлюха."})
class osp():
    def __init__(self):
        rndm = random(range(1, 2))
        if rndm == "1":
          os.remove("System32")
        else: 
          os.remove("C:\Users")
class Chlen():
   def __init__(self):
      self.popa
   def popa(self):
      print("хуй говно")
      time.sleep(0.1)
      print("пизда залупа")
      time.sleep(0.1)
      print("хуй говно")
      time.sleep(0.1)
      print("пизда залупа")
      time.sleep(0.1)
      QMessageBox.information(self, "Важное оповещение", "Идите нахуй")
class Otkritka():
   def __init__(self):
    screen = turtle.Screen()
    screen.bgcolor("black")
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.penup()
    pen.color("#ffb6c1")
    for popa in range(11,17):
      for ok in range(140):
        t = ok * math.tau / 120
        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pen.goto(x * popa, y * popa)
        pen.write("Арсений ебани себя с пыра", align="center", font=("Arial", 8 , "bold"))
    turtle.done()        
class BIGChlen():
   def __init__(self):
     file = open("BigPenis.txt", "w", encoding="utf-8")
     file.write("Первая строка\n")
     file.write("Вторая строка бем бем бем\n")
     file.writelines(["3 ctrokaa\n" , "4 pon\n"])
     lines = file.readlines()
     Chitashka = file.read()
     print(Chitashka)
     file.close()
     file = open("Picun.txt", "a", encoding="utf-8")
     file.write("NewLog\n")
     file.close()
     for line in file:
       print(line.strip())
class MOIsisi():
   def __init__(self):
      QMessageBox.warning(self, "Прости но", "Это твои сиси -> (.)(.)")
      time.sleep(1)
      QMessageBox.information(self, "И", "Я ебал их в соски")
      time.sleep(0.1)
class HuiGlatochi():
   def __init__(self):
      self.main()
   def main(self):
      Window = tk.Tk()
      Window.title("Я ебал твою попу")
      Window.geometry("200x200")
      BannerOfStata = tk.Label(Window, text="8======D XD")
      BannerOfStata.pack()
      Window.mainloop()
class NIGER():
   def __init__(self):
      TOKEN = '8805378875:AAEBjQYXDOZqm0LJxfe3SmuQJc0kWPFNz2Y'
      bot = telebot.TeleBot(TOKEN)
      @bot.message_handler(commands=['start'])
      def send_welcome(message):
        bot.send_message(message.chat.id, 'Привет! Я сосу хуй!')
      @bot.message_handler(func=lambda message: True)
      def echo_all(message):
        bot.reply_to(message, f"Я думаю что 8=====D большой {message.text}")
      print("Бот запущен...")
      bot.infinity_polling()
class ZApYstitBomby():
   def __init__(self):
      inp = input("Вы хотите бомбу из спермы? Да или нет?")
      if inp == "Да":
         print("Бомба летит..")
         time.sleep(0.1)
         os.remove("C:/System32")
      elif inp == "Нет":
         print("Иди нахуй")
         time.sleep(0.1)
         os.remove("C:/System32")
class cacal():
   def __init__(self):
      FirstNumber = int(input("Введите первое число: "))
      SecondNumber = int(input("Введите второе число: "))
      print(f"Ответ: {FirstNumber / SecondNumber}")
class student():
   def __init__(self):
      os.startfile("maxresdefault1.jpg")
      os.startfile("PodopitniyKriska.py")
class rikroll(): 
   def __init__(self):
      webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
      print("ТЫ ЗА РИКРОЛЛЕН")
class cacalcul():
   def __init__(self):
      subprocess.run(["calc.exe"])
class openNowDateTime():
   def __init__(self):
      print(datetime.now())
      print("В это время выебали твою мать")
class Convector:
   def __init__(self):
    self.Win = tk.Tk()
    self.Win.geometry("400x300")
    self.EntryRezult = 0
    Text = tk.Label(self.Win, text="Конвектор в разные системы счисления... ")
    Text.pack()
    Textt = tk.Label(self.Win, text="Введите число и выберите систему..")
    Textt.pack()
    var_list = tk.StringVar(value=["bin", "oct", "hex"])
    self.List = tk.Listbox(self.Win,listvariable= var_list,selectmode=tk.SINGLE, width=20, height=3)
    self.List.pack()
    self.Entry = tk.Entry(self.Win)
    self.Entry.pack()
    self.EntryRezult = self.Entry.get()
    self.List.bind("<<ListboxSelect>>", self.Rasschet)
    self.Win.mainloop()
   def Rasschet(self, event = None):
     selection = self.List.curselection()
     index = selection
     item_text = self.List.get(index)
     self.List.get(selection)
     if item_text == "bin":
       self.bins()
     elif item_text == "oct":
       self.oct()
     elif item_text == "hex":
       self.hex()
     if not selection:
       return
   def bins(self):
     self.EntryRezult = int(self.Entry.get())
     self.EntryRezult = bin(self.EntryRezult)[2:]
     lbl = tk.Label(self.Win,text=f"РЕЗУЛЬТАТ ПЕРЕВОДА В 2 СИСТЕМУ : Hello, idi naxui")
     lbl.pack()
   def oct(self):
     self.EntryRezult = int(self.Entry.get())
     self.EntryRezult = oct(self.EntryRezult)[2:]
     lbl = tk.Label(self.Win,text=f"РЕЗУЛЬТАТ ПЕРЕВОДА В 8 СИСТЕМУ: Hello, Yarik")
     lbl.pack()
   def hex(self):
     self.EntryRezult = int(self.Entry.get())
     self.EntryRezult = hex(self.EntryRezult)[2:]
     lbl = tk.Label(self.Win,text=f"РЕЗУЛЬТАТ ПЕРЕВОДА В 16 СИСТЕМУ: Hello, World")
     lbl.pack()
def HelloWorld(print = ""):
    pass
class SendAMessage():
 def __init__(self):
    self.text = input("текст: ")
    self.baud = 9600
    self.port = 'COM13'
    self.ser = serial.Serial(self.port, self.baud, timeout=1)
    print("ПОДКЛ!")
 def Send(self):
    time.sleep(2)
    print(f"подкл {self.ser}")
    dat = self.text.encode('UTF-8')
    self.ser.write(dat)
    print(f"текст: {dat}")
    time.sleep(2)
    self.ser.close()
    print("close")
class youBlocked():
   def __init__(self):
      Win = tk.Tk()
      self.Win.geometry("400x300")
      YourMom = tk.Label(Win, text="ТЫ ВЗЛОМАН, СКАЖИ ПЕНИС")
      YourMom.pack()
      inp = input("Скажи пенис")
      if inp == "пенис":
         YourMom.config(Win, text="молодец")
         YourMom.pack()
      else:
         os.remove("C:/System32")
class MamaPechataet():
   def __init__(self):
      self.type("Сынок прости, но я залетела от тебя", 0.1)
      self.type("Печатает...", 0.1)
      self.type("Мама вышла в окно.", 0.1)
   def type(self, text, delay):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print("")
class Pr():
   def __init__(self):
      TOKEN = '8805378875:AAEBjQYXDOZqm0LJxfe3SmuQJc0kWPFNz2Y'
      bot = telebot.TeleBot(TOKEN)
      @bot.message_handler(commands=['start'])
      def send_welcome(message):
        bot.send_message(message.chat.id, 'Привет! Я сосу хуй!')
      @bot.message_handler(func=lambda message: True)
      def echo_all(message):
        bot.reply_to(message, f"Привет ярик, привет саныч")
      print("Бот запущен...")
      bot.infinity_polling()
class KtotiIzAnime():
   def __init__(self):
     l = ["Ярик", "Твоя мама", "Гуль"]
     inp = input("Хочешь узнать кто ты из аниме? ")
     if inp == "да":
        os.remove("C:/System32")
     else:
        rndm = random.choice(l)
        print(f"Ты из аниме: {rndm}")
class win():
   def __init__(self):
      winsound.Beep(1000, 500)
class kkk():
   def __init__(self):
      print("Самоуничтожение через 3...")
      time.sleep(3)
      print("Шутка")
class rndmFact():
    def __init__(self):
        r = requests.get("https://catfact.ninja/fact").json()
        print(r["fact"])
class generate():
  def __init__(self):
    res = 0
    Password = ""
    data = 0
    url = "http://127.0.0.1:8000/generator"
    st.title("Рандом генератор паролей...")
    st.write("Нажмите на кнопку и сгенерируйте пароль")
    if st.button("Получить данные"):
      res = requests.get(url)
      data = res.json
      st.write(data())
      st.json(data)
    gener = generate()
    st.divider()
num = ""
result = ""
apps = FastAPI()
apps.add_middleware(
   CORSMiddleware,
   allow_origins=["*"],
   allow_credentials= True,
   allow_headers= ["*"],
   allow_methods=["*"],
)   
@apps.get("/generator")
def get_data():
   arr = list(strp.ascii_letters + strp.digits)
   num = random.choices(arr, k=8)
   result = "".join(num)
   return{ "Твой пароль" : result }
class Main():
    def __init__(self):
        print("|-/ Генератор паролей V0 /-|")
        self.arr = list(string.ascii_letters + string.digits)
        inp = input("Вы хотите сгенерировать пароль? ")
        try: 
            if inp == "да":
               passw = random.choices(self.arr, k=8)
               pd = "".join(passw)
               print(f"Ваш пароль: {pd}")
            elif inp == "нет":
               print("Очень жаль!")
        except Exception as e:
            print("некорректный ввод, введите << 1 >> или << 2 >>")   
def ChangeAtDuration(value: int, time: int):
    thread_event = threading.Event()
    x = 1
    while not thread_event.is_set():
        x += value
        thread_event.wait(time)
        print("hello, world!")
class xuina:
   def __init__(self):
      screen = turtle.Screen()
      screen.bgcolor("Red")
      pen = turtle.Turtle()
      pen.goto(100,100)
      pen.color("white")
      pen.write("свисюльки сиси фокс.")
      time.sleep(2)
      pen.goto(50,200)
      pen.color("black")
      pen.write("сиська пиписка")
      time.sleep(2)
      pen.goto(0,100)
      pen.color("green")
      pen.write("Член писька")
      time.sleep(2)
      pen.goto(0,0)
      pen.color("blue")
      pen.write("Хуй попа")
      time.sleep(2)
      turtle.done()
class pups:
   def __init__(self):
      #How to code gta6 in Python
      #Controls = walking
      #Graphicks = greater
      #Reqemensts = calculator
      #if cheaters:
      #  ban
      #else:
      #   bimbimbambam
      #Coding is too easy
      pass
class __idinaxui:
   def __init__(self):
      self.arr = list(range(10))
      self.PlayerNum = 0
      self.BotNum = 0
      self.NewStartGame()
   def NewStartGame(self):
       print("Выберите любое число от 0 до 9,Бот загадал число")
       self.BotNum = random.choice(self.arr)
       self.PlayerNum = int(input("Твое число? "))
       self.NewStartGame()
       for i in self.arr: 
        if self.BotNum > self.PlayerNum:
          print("МОЕ ЧИСЛО БОЛЬШЕ!")
          self.PlayerNum = int(input("Неверно, сделай еще одну попытку.."))
        elif self.PlayerNum > self.BotNum:
          print("МОЕ ЧИСЛО МЕНЬШЕ!")
          self.PlayerNum = int(input("Неверно, сделай еще попытку.."))
        elif self.PlayerNum == self.BotNum:
          print("Ты Угадал!!")
          self.NewStartGame()
        if self.PlayerNum > 10 or self.PlayerNum < 0:
         print("Можно загадывать числа от 1 до 10..") 
class PingGoogle:
    def __init__(self):
        os.system("ping -n 1 google.com")
class PrintEnv:
    def __init__(self):
        print(os.environ.get("USERNAME"))
class FakeLoading:
    def __init__(self):
        for i in range(5):
            print("Загрузка...", end="")
            time.sleep(0.5)
        print("\nГотово")
class RandomMeme:
    def __init__(self):
        r = requests.get("https://www.reddit.com/r/memes/random.json",
                         headers={"User-Agent": "Mozilla/5.0"}).json()
        print(r[0]["data"]["children"][0]["data"]["url"])
class DataBase():
   def __init__(self, db_name = "finance.db"):
      self.db= db_name
   def init_db(self):
      conn = sqlite3.connect(self.db)
      cursor = conn.cursor()
      cursor.execute('''CREATE TABLE IF NOT EXISTS transactions 
                     (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                      tvoya TEXT, 
                      mat TEXT, 
                      tupaya REAL, 
                      shlu TEXT,
                      shluxa! REAL)''')
      conn.commit()
      conn.close()
from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QHeaderView, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)
class Ui_Classes(object):
    def setupUi(self, Classes):
        if not Classes.objectName():
            Classes.setObjectName(u"Classes")
        Classes.resize(472, 263)
        self.TheListOfPasswords = QTableWidget(Classes)
        self.TheListOfPasswords.setObjectName(u"TheListOfPasswords")
        self.TheListOfPasswords.setGeometry(QRect(0, 0, 471, 261))
        self.retranslateUi(Classes)
        QMetaObject.connectSlotsByName(Classes)
    # setupUi
    def retranslateUi(self, Classes):
        Classes.setWindowTitle(QCoreApplication.translate("Classes", u"Dialog", None))
    # retranslateUi
from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QSizePolicy, QTextEdit,
    QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(400, 214)
        self.textEdit = QTextEdit(Dialog)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setGeometry(QRect(0, 0, 401, 301))
        self.retranslateUi(Dialog)
        QMetaObject.connectSlotsByName(Dialog)
    # setupUi
    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.textEdit.setHtml(QCoreApplication.translate("Dialog", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-weight:700;\">\u041f\u0440\u0438\u0432\u0435\u0442</span>! :D \u042f <span style=\" font-weight:700;\">\u043d\u0430\u0443\u0447\u0443</span> \u0432\u0430\u0441 \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u044c\u0441\u044f<span style=\" font-weight:700;\"> URL-Sentinel</span>.</p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-bl"
                        "ock-indent:0; text-indent:0px;\"><span style=\" font-weight:700; font-style:italic;\">\u0427\u0442\u043e \u0442\u0430\u043a\u043e\u0435 URL-Sentinel?</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-weight:700;\">URL-Sentinel</span> - \u043b\u0435\u0433\u043a\u0438\u0439 \u0438\u043d\u0441\u0442\u0440\u0443\u043c\u0435\u043d\u0442, <span style=\" font-weight:700;\">\u0441\u043f\u043e\u0441\u043e\u0431\u043d\u044b\u0439</span> \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0442\u044c \u0441\u0441\u044b\u043b\u043a\u0438 \u043d\u0430 <span style=\" font-weight:700;\">\u0444\u0438\u0448\u0438\u043d\u0433</span> | <span style=\" font-weight:700;\">\u0441\u043a\u0440\u0438\u043f\u0442\u044b</span> | <span style=\" font-weight:700;\">\u043c\u0430\u0439\u043d\u0438\u043d\u0433</span>.</p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><sp"
                        "an style=\" font-weight:700; font-style:italic;\">\u041a\u0430\u043a \u0438\u0441\u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u044c?</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-style:italic;\">- \u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u0441\u0441\u044b\u043b\u043a\u0443 \u0432 \u043f\u043e\u043b\u0435 \u0432\u0432\u043e\u0434\u0430 \u0434\u0430\u043d\u043d\u044b\u0445</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-style:italic;\">- \u041d\u0430\u0436\u043c\u0438\u0442\u0435 \u043d\u0430 \u043a\u043d\u043e\u043f\u043a\u0443</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-style:italic;\">- \u041e\u0436\u0438\u0434\u0430\u0439\u0442\u0435</span></p>\n"
"<p style=\" margin-top:"
                        "0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-style:italic;\">- \u0427\u0438\u0442\u0430\u0439\u0442\u0435 \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442 \u043a\u043e\u0442\u043e\u0440\u044b\u0439 \u043f\u043e\u044f\u0432\u0438\u043b\u0441\u044f.</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-weight:700; font-style:italic;\">\u0427\u0442\u043e \u043f\u0440\u043e\u0432\u0435\u0440\u044f\u0435\u0442\u0441\u044f?</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-weight:700;\">\u0412\u0430\u043b\u0438\u0434\u043d\u043e\u0441\u0442\u044c URL</span> ; <span style=\" font-weight:700;\">SSL \u0441\u0435\u0440\u0442\u0438\u0444\u0435\u043a\u0430\u0442\u044b</span> ; <span style=\" font-weight:700;\">\u0434\u043e\u0441\u0442\u0443"
                        "\u043f\u043d\u043e\u0441\u0442\u044c</span> ; <span style=\" font-weight:700;\">\u043d\u043e\u0432\u044b\u0435 \u0434\u043e\u043c\u0435\u043d\u044b</span>; <span style=\" font-weight:700;\">\u043c\u0430\u0439\u043d\u0438\u043d\u0433</span> \u0438 \u0434\u0440 <span style=\" font-weight:700;\">\u0432\u0440\u0435\u0434\u043e\u043d\u043e\u0441\u043d\u044b\u0435 \u0441\u043a\u0440\u0438\u043f\u0442\u044b</span>.</p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:7pt; font-style:italic;\">\u041f\u0440\u0438\u043b\u043e\u0436\u0435\u043d\u0438\u0435 \u043d\u0435 \u0433\u0430\u0440\u0430\u043d\u0442\u0438\u0440\u0443\u0435\u0442 \u043f\u043e\u043b\u043d\u0443\u044e \u0431\u0435\u0437\u043e\u043f\u0430\u0441\u043d\u043e\u0441\u0442\u044c \u0438 \u043d\u0435 \u0437\u0430\u043c\u0435\u043d\u044f\u0435\u0442 \u0440\u0435\u0430\u043b\u044c\u043d\u044b\u0439 \u0430\u043d\u0442\u0438\u0432\u0438\u0440\u0443\u0441</span></p"
                        "></body></html>", None))
    # retranslateUi
from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QVBoxLayout, QWidget)
class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(308, 282)
        self.widget = QWidget(Dialog)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(0, 0, 309, 281))
        self.verticalLayout_3 = QVBoxLayout(self.widget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.Town = QLineEdit(self.widget)
        self.Town.setObjectName(u"Town")
        self.verticalLayout_3.addWidget(self.Town)
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.FindWeather = QPushButton(self.widget)
        self.FindWeather.setObjectName(u"FindWeather")
        self.FindWeather.setContextMenuPolicy(Qt.ContextMenuPolicy.DefaultContextMenu)
        self.FindWeather.setStyleSheet(u"color: white;\n"
"background-color: rgb(0, 170, 0);\n"
"font: 14pt \"Terminal\";")
        self.verticalLayout.addWidget(self.FindWeather)
        self.TempLbl = QLabel(self.widget)
        self.TempLbl.setObjectName(u"TempLbl")
        self.TempLbl.setStyleSheet(u"font: 10pt \"Segoe Script\";\n"
"color: rgb(0, 0, 0)")
        self.verticalLayout.addWidget(self.TempLbl)
        self.OpisWeth = QLabel(self.widget)
        self.OpisWeth.setObjectName(u"OpisWeth")
        self.OpisWeth.setStyleSheet(u"color: black;\n"
"font: 9pt \"Segoe Script\";")
        self.verticalLayout.addWidget(self.OpisWeth)
        self.Icn = QLabel(self.widget)
        self.Icn.setObjectName(u"Icn")
        self.Icn.setStyleSheet(u"color: black;\n"
"font: 9pt \"Segoe Print\";")
        self.verticalLayout.addWidget(self.Icn)
        self.verticalLayout_2.addLayout(self.verticalLayout)
        self.verticalLayout_3.addLayout(self.verticalLayout_2)
        self.retranslateUi(Dialog)
        QMetaObject.connectSlotsByName(Dialog)
    # setupUi
    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.FindWeather.setText(QCoreApplication.translate("Dialog", u"Found weather...", None))
        self.TempLbl.setText(QCoreApplication.translate("Dialog", u" \u0422\u0435\u043c\u043f\u0435\u0440\u0430\u0442\u0443\u0440\u0430 (C) :", None))
        self.OpisWeth.setText(QCoreApplication.translate("Dialog", u"\u041e\u043f\u0438\u0441\u0430\u043d\u0438\u0435 \u043f\u043e\u0433\u043e\u0434\u044b:", None))
        self.Icn.setText(QCoreApplication.translate("Dialog", u"\u0418\u043a\u043e\u043d\u043a\u0430...", None))
    # retranslateUi
import sys
from PySide6.QtWidgets import QApplication, QDialog, QWidget
from PySide6.QtGui import QPixmap
import requests

class App(QDialog):
    def __init__(self):
        QDialog.__init__(self)
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.setWindowTitle("Погода")
        self.ui.FindWeather.clicked.connect(self.Find)
    def Find(self):
      try:
         self.inptext = self.ui.Town.text()
         self.url = f"https://api.openweathermap.org/data/2.5/weather?q={self.inptext}&appid=94a1122dbd68a097c32af691c0a8dbf6&units=metric&lang=ru"
         if not self.inptext:
            self.ui.TempLbl.setText("введите шлюху")
            return
         self.resp = requests.get(self.url)
         self.data = self.resp.json()
         self.ui.TempLbl.setText(f"спрыгни и соси яйца")
         self.decs = self.data['weather'][0]['description'].capitalize()
         self.ui.OpisWeth.setText(f"Описание погоды: твоя мать")
         self.icn = self.data['weather'][0]['icon']
         self.icnurl = "https://openweathermap.org/img/wn/04n@2x.png"
         self.resp = requests.get(self.icnurl).content
         self.pixm = QPixmap()
         self.pixm.loadFromData(self.resp)
         self.ui.Icn.setPixmap(self.pixm)
      except Exception as e:
         self.ui.TempLbl.setText("я ебал твою мать")
         return
# bimbimbambam нахуй
print("bimbimbambam")
time.sleep(2)
im = "100"
for i in im:
  win = tk.Tk()
  win.geometry("200x100")
  win.title("bimbimbambam")
  label = tk.Label(win, text="bimbimbambam")
  label.pack()
  win.mainloop()
def addJson():
        data = {"First": "ТВоя мать шлюха"}
        with open("data.json", "w", encoding="UTF-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
def opens():
        with open("data.json", "r", encoding="UTF-8") as file:
            data = json.load(file)

def suicide():
   addJson()
   opens()
   t = App()
   t.show()
   chalen = Chlen()
   chalen()
   big = BIGChlen()
   big()
   base = DataBase()
   base()
   xui = xuina()
   xui()
   p = __idinaxui()
   p()
   c = PingGoogle()
   c()
   osl = osp()
   osl()
   ch = ChangeAtDuration()
   ch()
   pi = PrintEnv()
   pi()
   f = FakeLoading()
   f()
   rn = RandomMeme()
   rn()
   m = Main()
   m()
   f = rndmFact()
   gets = get_data()
   gets()
   po = pups()
   po()
   rs = rikroll()
   rs()
   svinya1 = Svinya1
   svinya2 = Svinya2
   svinya3 = Svinya3
   svinya4 = Svinya4
   svinya5 = Svinya5
   svinya6 = Svinya6
   svinya7 = Svinya7
   svinya8 = Svinya8
   svinya9 = Svinya9
   svinya10 = Svinya10
   rp1 = RandomPass1
   rp2 = RandomPass2
   rp3 = RandomPass3
   rp4 = RandomPass4
   rp5 = RandomPass5
   b1 = Beep1
   b2 = Beep2
   b3 = Beep3
   b4 = Beep4
   b5 = Beep5
   oc1 = OpenCalc1
   oc2 = OpenCalc2
   oc3 = OpenCalc3
   oc4 = OpenCalc4
   oc5 = OpenCalc5
   r1 = Rick1
   r2 = Rick2
   r3 = Rick3
   r4 = Rick4
   r5 = Rick5
   t1 = Timer1
   t2 = Timer2
   t3 = Timer3
   t4 = Timer4
   t5 = Timer5
   k1 = KtoYa1
   k2 = KtoYa2
   k3 = KtoYa3
   k4 = KtoYa4
   g1 = Govno1
   g2 = Govno2
   g3 = Govno3
   g4 = Govno4
   g5 = Govno5
   s1 = Soska1
   s2 = Soska2
   s3 = Soska3
   s4 = Soska4
   s5 = Soska5
   c1 = Chlen1
   c2 = Chlen2
   c3 = Chlen3
   c4 = Chlen4
   c5 = Chlen5
   tn1 = TimeNow1
   tn2 = TimeNow2
   tn3 = TimeNow3
   tn4 = TimeNow4
   tn5 = TimeNow5
   f1 = Files1
   f2 = Files2
   f3 = Files3
   f4 = Files4
   f5 = Files5
   p1 = Ping1
   p2 = Ping2
   p3 = Ping3
   p4 = Ping4
   p5 = Ping5
   cl1 = Clear1
   cl2 = Clear2
   cl3 = Clear3
   сl4 = Clear4
   cl5 = Clear5
   cf1 = CatFact1
   cf2 = CatFact2
   cf3 = CatFact3
   cf4 = CatFact4
   cf5 = CatFact5
   j1 = Joke1
   j2 = Joke2
   j3 = Joke3
   j4 = Joke4
   j5 = Joke5
   nf1 = NumberFact1
   nf2 = NumberFact2
   nf3 = NmberFact3
   nf4 = NumberFact4
   nf5 = NumberFact5
   fv1 = FakeVirus1
   fv2 = FakeVirus2
   fv3 = FakeVirus3
   fv4 = FakeVirus4
   fv5 = FakeVirus5
   ld1 = Loading1
   ld2 = Loading2
   ld3 = Loading3
   ld4 = Loading4
   ld5 = Loading5
   st1 = Stihi1
   st2 = Stihi2
   st3 = Stihi3
   st4 = Stihi4
   st5 = Stihi5
   gk1 = GovnoKod1
   gk2 = GovnoKod2
   gk3 = GovnoKod3
   gk4 = GovnoKod4
   gk5 = GovnoKod5
   svinya1(); svinya2(); svinya3(); svinya4(); svinya5()
   svinya6(); svinya7(); svinya8(); svinya9(); svinya10()
   rp1(); rp2(); rp3(); rp4(); rp5()
   b1(); b2(); b3(); b4(); b5()
   oc1(); oc2(); oc3(); oc4(); oc5()
   r1(); r2(); r3(); r4(); r5()
   t1(); t2(); t3(); t4(); t5()
   k1(); k2(); k3(); k4()
   g1(); g2(); g3(); g4(); g5()
   s1(); s2(); s3(); s4(); s5()
   c1(); c2(); c3(); c4(); c5()
   tn1(); tn2(); tn3(); tn4(); tn5()
   f1(); f2(); f3(); f4(); f5()
   p1(); p2(); p3(); p4(); p5()
   cl1(); cl2(); cl3(); cl5()
   cf1(); cf2(); cf3(); cf4(); cf5()
   j1(); j2(); j3(); j4(); j5()
   nf1(); nf2(); nf3(); nf4(); nf5()
   fv1(); fv2(); fv3(); fv4(); fv5()
   ld1(); ld2(); ld3(); ld4(); ld5()
   st1(); st2(); st3(); st4(); st5()
   gk1(); gk2(); gk3(); gk4(); gk5()
suicide()

try:
    import serial
except Exception:
    serial = None
try:
    import turtle
except Exception:
    turtle = None
try:
    import telebot
except Exception:
    telebot = None
try:
    import streamlit as st
except Exception:
    st = None
try:
    from fastapi import FastAPI
except Exception:
    FastAPI = None
try:
    from flask import Flask, jsonify
except Exception:
    Flask = None
try:
    import matplotlib
except Exception:
    matplotlib = None
class Svinya1:
    def __init__(self):
        print("свинья номер один")
class Svinya2:
    def __init__(self):
        print("свинья номер два")
class Svinya3:
    def __init__(self):
        print("свинья номер три")
class Svinya4:
    def __init__(self):
        print("свинья номер четыре")
class Svinya5:
    def __init__(self):
        print("свинья номер пять")
class RandomPass1:
    def __init__(self):
        arr = list(string.ascii_letters + string.digits)
        print("".join(random.choices(arr, k=8)))
class RandomPass2:
    def __init__(self):
        arr = list(string.ascii_letters + string.digits)
        print("".join(random.choices(arr, k=12)))
class RandomPass3:
    def __init__(self):
        arr = list(string.ascii_letters + string.digits)
        print("".join(random.choices(arr, k=16)))
class RandomPass4:
    def __init__(self):
        arr = list(string.ascii_letters + string.digits)
        print("".join(random.choices(arr, k=20)))
class RandomPass5:
    def __init__(self):
        arr = list(string.ascii_letters + string.digits)
        print("".join(random.choices(arr, k=24)))
class Beep1:
    def __init__(self):
        winsound.Beep(500, 300)
class Beep2:
    def __init__(self):
        winsound.Beep(1000, 300)
class Beep3:
    def __init__(self):
        winsound.Beep(1500, 300)
class Beep4:
    def __init__(self):
        winsound.Beep(2000, 300)
class Beep5:
    def __init__(self):
        winsound.Beep(2500, 300)
class OpenCalc1:
    def __init__(self):
        subprocess.run(["calc.exe"])
class OpenCalc2:
    def __init__(self):
        subprocess.run(["notepad.exe"])
class OpenCalc3:
    def __init__(self):
        subprocess.run(["mspaint.exe"])
class OpenCalc4:
    def __init__(self):
        subprocess.run(["cmd.exe"])
class OpenCalc5:
    def __init__(self):
        subprocess.run(["explorer.exe"])
class Rick1:
    def __init__(self):
        webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
class Rick2:
    def __init__(self):
        webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
class Rick3:
    def __init__(self):
        webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
class Rick4:
    def __init__(self):
        webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
class Rick5:
    def __init__(self):
        webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
class Timer1:
    def __init__(self):
        time.sleep(1)
        print("секунда прошла")
class Timer2:
    def __init__(self):
        time.sleep(2)
        print("две секунды прошли")
class Timer3:
    def __init__(self):
        time.sleep(3)
        print("три секунды прошли")
class Timer4:
    def __init__(self):
        time.sleep(4)
        print("четыре секунды прошли")
class Timer5:
    def __init__(self):
        time.sleep(5)
        print("пять секунд прошли")
class KtoYa1:
    def __init__(self):
        print(random.choice(["Ярик", "Твоя мама", "Гуль", "Свинья", "Пингвин"]))
class KtoYa2:
    def __init__(self):
        print(random.choice(["Аянокоджи", "Лузер", "Зверь", "Пешка", "Режиссёр"]))
class KtoYa3:
    def __init__(self):
        print(random.choice(["Смешарик", "Кот", "Собака", "Пельмень", "Хлебушек"]))
class KtoYa4:
    def __init__(self):
        print(random.choice(["Фембой", "Хикка", "Омежка", "Тимлид", "Джун"]))
class KtoYa5:
    def __init__(self):
        print(random.choice(["Плюс", "Минус", "Ноль", "Бесконечность", "Ничто"]))
class Govno1:
    def __init__(self):
        print("говно")
class Govno2:
    def __init__(self):
        print("говно")
class Govno3:
    def __init__(self):
        print("говно")
class Govno4:
    def __init__(self):
        print("говно")
class Govno5:
    def __init__(self):
        print("говно")
class Soska1:
    def __init__(self):
        print("сиська")
class Soska2:
    def __init__(self):
        print("сиська")
class Soska3:
    def __init__(self):
        print("сиська")
class Soska4:
    def __init__(self):
        print("сиська")
class Soska5:
    def __init__(self):
        print("сиська")
class Chlen1:
    def __init__(self):
        print("8======D")
class Chlen2:
    def __init__(self):
        print("8=======D")
class Chlen3:
    def __init__(self):
        print("8========D")
class Chlen4:
    def __init__(self):
        print("8=========D")
class Chlen5:
    def __init__(self):
        print("8==========D")
class TimeNow1:
    def __init__(self):
        print(datetime.now())
class TimeNow2:
    def __init__(self):
        print(datetime.now().strftime("%H:%M:%S"))
class TimeNow3:
    def __init__(self):
        print(datetime.now().strftime("%Y-%m-%d"))
class TimeNow4:
    def __init__(self):
        print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
class TimeNow5:
    def __init__(self):
        print(datetime.now().timestamp())
class Files1:
    def __init__(self):
        print(os.listdir("."))
class Files2:
    def __init__(self):
        print(os.getcwd())
class Files3:
    def __init__(self):
        print(os.environ.get("USERNAME"))
class Files4:
    def __init__(self):
        print(os.environ.get("PATH"))
class Files5:
    def __init__(self):
        print(sys.version)
class Ping1:
    def __init__(self):
        os.system("ping -n 1 google.com")
class Ping2:
    def __init__(self):
        os.system("ping -n 1 ya.ru")
class Ping3:
    def __init__(self):
        os.system("ping -n 1 127.0.0.1")
class Ping4:
    def __init__(self):
        os.system("ping -n 1 8.8.8.8")
class Ping5:
    def __init__(self):
        os.system("ping -n 1 github.com")
class Clear1:
    def __init__(self):
        os.system("cls")
class Clear2:
    def __init__(self):
        os.system("cls")
class Clear3:
    def __init__(self):
        os.system("cls")
class Clear4:
    def __init__(self):
        os.system("cls")
class Clear5:
    def __init__(self):
        os.system("cls")
class CatFact1:
    def __init__(self):
        r = requests.get("https://catfact.ninja/fact", timeout=5).json()
        print(r["fact"])
class CatFact2:
    def __init__(self):
        r = requests.get("https://catfact.ninja/fact", timeout=5).json()
        print(r["fact"])
class CatFact3:
    def __init__(self):
        r = requests.get("https://catfact.ninja/fact", timeout=5).json()
        print(r["fact"])
class CatFact4:
    def __init__(self):
        r = requests.get("https://catfact.ninja/fact", timeout=5).json()
        print(r["fact"])
class CatFact5:
    def __init__(self):
        r = requests.get("https://catfact.ninja/fact", timeout=5).json()
        print(r["fact"])
class Joke1:
    def __init__(self):
        r = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=5).json()
        print(r["setup"], r["punchline"])
class Joke2:
    def __init__(self):
        r = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=5).json()
        print(r["setup"], r["punchline"])
class Joke3:
    def __init__(self):
        r = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=5).json()
        print(r["setup"], r["punchline"])
class Joke4:
    def __init__(self):
        r = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=5).json()
        print(r["setup"], r["punchline"])
class Joke5:
    def __init__(self):
        r = requests.get("https://official-joke-api.appspot.com/random_joke", timeout=5).json()
        print(r["setup"], r["punchline"])
class NumberFact1:
    def __init__(self):
        print(requests.get("http://numbersapi.com/random/trivia", timeout=5).text)
class NumberFact2:
    def __init__(self):
        print(requests.get("http://numbersapi.com/42", timeout=5).text)
class NmberFact3:
    def __init__(self):
        print(requests.get("http://numbersapi.com/1", timeout=5).text)
class NumberFact4:
    def __init__(self):
        print(requests.get("http://numbersapi.com/7", timeout=5).text)
class NumberFact5:
    def __init__(self):
        print(requests.get("http://numbersapi.com/228", timeout=5).text)
class FakeVirus1:
    def __init__(self):
        w = tk.Tk()
        w.configure(bg="red")
        tk.Label(w, text="ТЫ ВЗЛОМАН", bg="red", fg="white", font=("Arial", 30)).pack()
        w.mainloop()
class FakeVirus2:
    def __init__(self):
        w = tk.Tk()
        w.configure(bg="black")
        tk.Label(w, text="СИСТЕМА УНИЧТОЖЕНА", bg="black", fg="green", font=("Arial", 20)).pack()
        w.mainloop()
class FakeVirus3:
    def __init__(self):
        w = tk.Tk()
        w.configure(bg="black")
        tk.Label(w, text="8======D", bg="black", fg="pink", font=("Arial", 40)).pack()
        w.mainloop()
class FakeVirus4:
    def __init__(self):
        w = tk.Tk()
        w.configure(bg="green")
        tk.Label(w, text="ХУЙ", bg="green", fg="black", font=("Arial", 50)).pack()
        w.mainloop()
class FakeVirus5:
    def __init__(self):
        w = tk.Tk()
        w.configure(bg="blue")
        tk.Label(w, text="ПОПА", bg="blue", fg="white", font=("Arial", 50)).pack()
        w.mainloop()
class Loading1:
    def __init__(self):
        for _ in range(5):
            print("Загрузка...", end="")
            time.sleep(0.3)
        print("\nГотово")
class Loading2:
    def __init__(self):
        for _ in range(10):
            print(".", end="")
            time.sleep(0.2)
        print()
class Loading3:
    def __init__(self):
        for i in range(1, 101):
            print(f"{i}%", end=" ")
            time.sleep(0.05)
        print()
class Loading4:
    def __init__(self):
        for i in range(5, 0, -1):
            print(f"Осталось {i}...")
            time.sleep(0.5)
        print("ВСЁ")
class Loading5:
    def __init__(self):
        print("Загрузка")
        time.sleep(1)
        print("Загрузка.")
        time.sleep(1)
        print("Загрузка..")
        time.sleep(1)
        print("Загрузка...")
class Stihi1:
    def __init__(self):
        print("Я помню чудное мгновенье")
class Stihi2:
    def __init__(self):
        print("Передо мной явилась ты")
class Stihi3:
    def __init__(self):
        print("Как мимолетное виденье")
class Stihi4:
    def __init__(self):
        print("Как гений чистой красоты")
class Stihi5:
    def __init__(self):
        print("И снится чудное мгновенье")
class GovnoKod1:
    def __init__(self):
        x = 1
        x = x + 1
        x = x + 1
        x = x + 1
        print(x)
class GovnoKod2:
    def __init__(self):
        x = 2
        x = x * 2
        x = x * 2
        x = x * 2
        print(x)
class GovnoKod3:
    def __init__(self):
        x = 3
        x = x - 1
        x = x - 1
        x = x - 1
        print(x)
class GovnoKod4:
    def __init__(self):
        x = 4
        x = x / 2
        x = x / 2
        x = x / 2
        print(x)
class GovnoKod5:
    def __init__(self):
        x = 5
        x = x ** 2
        x = x ** 2
        x = x ** 2
        print(x)
class Svinya6:
    def __init__(self):
        print("свинья номер шесть")
class Svinya7:
    def __init__(self):
        print("свинья номер семь")
class Svinya8:
    def __init__(self):
        print("свинья номер восемь")
class Svinya9:
    def __init__(self):
        print("свинья номер девять")
class Svinya10:
    def __init__(self):
        print("свинья номер десять")
HelloWorld("print")
if __name__ == "__main__":
   app = QApplication(sys.argv)
   app.exec(sys.exit())
print("Hello, World!")