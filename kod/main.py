import sqlite3
from tkinter import messagebox

import customtkinter as ctk

from ana_pencere import AnaPencere


if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    try:
        uygulama = AnaPencere()
        uygulama.mainloop()
    except sqlite3.Error as hata:
        messagebox.showerror("Veri Tabanı Hatası", f"Veri tabanına bağlanırken bir hata oluştu:\n{hata}")
