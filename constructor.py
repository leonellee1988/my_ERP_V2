import customtkinter as ctk
from helpers import Helper

class MainConstructor(ctk.CTk):

    def __init__(self, title_module: str):
        super().__init__()

        # Configuración ventana principal.
        self.title("littleTools")
        Helper.center_window(self, 550, 600)
        self.resizable(False, False)

        # Configurar el frame.
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(fill="both", expand=True, padx=8, pady=20)

        # Configurar título.
        self.title_label = ctk.CTkLabel(self.main_frame, text=title_module, font=("Arial", 18, "bold"))
        self.title_label.pack(pady=5)