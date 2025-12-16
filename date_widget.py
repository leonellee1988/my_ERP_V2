import customtkinter as ctk
from tkcalendar import Calendar
from helpers import Helper

class DateWidgetFactory():

    # Método principal para calendario.
    @staticmethod
    def date_entry_field(parent, text, placeholder="YYYY-MM-DD"):
        container = ctk.CTkFrame(parent, fg_color="transparent")
        container.pack(fill="x", padx=10, pady=10)

        label = ctk.CTkLabel(container, text=text, width=120, anchor="w")
        label.pack(side="left", padx=(0, 10))

        entry = ctk.CTkEntry(container, placeholder_text=placeholder, width=140)
        entry.pack(side="left", fill="x", expand=True)

        # Función interna para abrir calendario.
        def open_calendar():
            date_window = ctk.CTkToplevel(parent)
            date_window.title("Calendario")
            date_window.resizable(False, False)
            Helper.center_window(date_window, 300, 250)

            # Creación del objeto calendario.
            calendar = Calendar(date_window, selectmode="day", date_pattern="yyyy-mm-dd")
            calendar.pack(padx=10, pady=5)

            # Botón para visualizar el calendario.
            ctk.CTkButton(date_window, text="Seleccionar", 
                command=lambda: select_date(calendar, date_window)).pack(pady=(0, 10))
            date_window.grab_set()
            
        # Función interna para seleccionar fecha.
        def select_date(calendar, date_window):
            entry.delete(0, "end")
            entry.insert(0, calendar.get_date())
            date_window.destroy()
        
        btn = ctk.CTkButton(container, text="📅", width=40, command=open_calendar)
        btn.pack(side="left", padx=5)
        return entry