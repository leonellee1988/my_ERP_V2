import customtkinter as ctk

class Helper():

    # Método para configurar apariencia.
    @staticmethod
    def config_appearance(interface_color, palette_color):
        ctk.set_appearance_mode(interface_color)
        ctk.set_default_color_theme(palette_color)

    # Método para centrar ventanas en pantalla.
    @staticmethod
    def center_window(window, width, height):
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        window.geometry(f"{width}x{height}+{x}+{y}")