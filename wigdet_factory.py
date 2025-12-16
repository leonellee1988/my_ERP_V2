import customtkinter as ctk

class WidgetFactory():
    
    # Método para frame de sección.
    @staticmethod
    def section_frame(parent, fill, pady, text=None, expand=True):
        frame = ctk.CTkFrame(parent)
        frame.pack(fill=fill, padx=10, pady=pady, expand=expand)

        if text:
            label = ctk.CTkLabel(frame, text=text, font=("Arial", 16, "bold"))
            label.pack(pady=3)

        return frame
    
    # Método para frame de campos.
    @staticmethod
    def field_frame(parent):
        frame = ctk.CTkFrame(parent)
        frame.pack(fill="both", expand=True, padx=10, pady=10)
        return frame
    
    # Método para frame de sección lateral.
    @staticmethod
    def side_section_frame(parent, side, padx=None, pady=10, left_padx=(15, 10), right_padx=(10, 15)):
        frame = ctk.CTkFrame(parent)

        if padx is None:
            if side == "left":
                padx = left_padx
            elif side == "right":
                padx = right_padx
            else:
                padx = (10, 10)

        frame.pack(side=side, fill="both", expand=True, padx=padx, pady=pady)
        return frame
    
    # Método para entry.
    @staticmethod
    def entry_field(parent, text, placeholder):
        container = ctk.CTkFrame(parent, fg_color="transparent")
        container.pack(fill="x", padx=10, pady=15)

        label = ctk.CTkLabel(container, text=text, width=120, anchor="w")
        label.pack(side="left", padx=(0, 10))

        entry = ctk.CTkEntry(container, placeholder_text=placeholder)
        entry.pack(side="left", fill="x", expand=True)
        return entry
    
    # Método para entry formato Combobox.
    @staticmethod
    def combobox_field(parent, text, options, default_value=None):
        container = ctk.CTkFrame(parent, fg_color="transparent")
        container.pack(fill="x", padx=10, pady=15)

        label = ctk.CTkLabel(container, text=text, width=120, anchor="w")
        label.pack(side="left", padx=(0, 10))

        combobox = ctk.CTkComboBox(container, values=options, state="readonly")
        combobox.pack(side="left", fill="x", expand=True)

        if default_value and default_value in options:
            combobox.set(default_value)
        elif options:
            combobox.set(options[0])
        
        return combobox
    
    # Método para botón Guardar.
    @staticmethod
    def save_btn(parent, text, command):
        container = ctk.CTkFrame(parent, fg_color="transparent")
        container.pack(fill="x", padx=10, pady=10)

        btn = ctk.CTkButton(container, text=text, command=command, height=40, font=("Arial", 14, "bold"))
        btn.pack(pady=5)
        return btn