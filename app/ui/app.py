import customtkinter as ctk

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Bilet Auto")
        self.geometry("800x450")

        self.create_widgets()

    def create_widgets(self):
        ...