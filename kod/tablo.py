import customtkinter as ctk
from tkinter import ttk


class Tablo(ctk.CTkFrame):
    def __init__(self, master, sutunlar, genislikler):
        super().__init__(master, fg_color="transparent")
        self.agac = ttk.Treeview(self, columns=sutunlar, show="headings", selectmode="browse")
        for i in range(len(sutunlar)):
            self.agac.heading(sutunlar[i], text=sutunlar[i])
            self.agac.column(sutunlar[i], width=genislikler[i], anchor="center")

        kaydirma = ttk.Scrollbar(self, orient="vertical", command=self.agac.yview)
        self.agac.configure(yscrollcommand=kaydirma.set)
        self.agac.pack(side="left", fill="both", expand=True)
        kaydirma.pack(side="right", fill="y")

        self.agac.tag_configure("kritik", background="#f8d7da", foreground="#8b1a1a")

    def temizle(self):
        for satir in self.agac.get_children():
            self.agac.delete(satir)

    def satir_ekle(self, degerler, etiket=""):
        self.agac.insert("", "end", values=degerler, tags=(etiket,))

    def secili_satir(self):
        secim = self.agac.selection()
        if len(secim) == 0:
            return None
        return self.agac.item(secim[0], "values")

    def secimi_kaldir(self):
        self.agac.selection_remove(self.agac.selection())

    def secim_olayi(self, fonksiyon):
        self.agac.bind("<<TreeviewSelect>>", fonksiyon)
