from tkinter import messagebox
from datetime import datetime, date
import re

class ValidationFactory():

    # Método para validar campos obligatorios.
    @staticmethod
    def required_field(value_str: str, field_name: str):

        # Validación formato básico.
        value_str = value_str.strip()
        if not value_str:
            messagebox.showerror("Error", f"El campo: {field_name} es obligatorio")
            return False, ""
        return True, value_str
    
    # Método para validar fecha de nacimiento.
    @staticmethod
    def validate_birth_date(date_str: str, field_name: str):

        # Validación formato básico.
        date_str = date_str.strip()
        if not date_str:
            messagebox.showerror("Error", f"El campo: {field_name} es obligatorio")
            return False, 0
        
        # Validación formato YYYY-MM-DD.
        try:
            birth_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            messagebox.showerror("Error", f"{field_name} debe tener formato YYYY-MM-DD\nEjemplo: 1988-11-18")
            return False, 0
        
        # Validación que no sea fecha futura.
        today = date.today()
        if birth_date > today:
            messagebox.showerror("Error", f"{field_name} no puede ser una fecha futura")
            return False, 0
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

        # Validar rango de edad razonable.
        if age < 0:
            messagebox.showerror("Error", f"{field_name}: Edad no puede ser negativa")
            return False, 0
        elif age > 120:
            messagebox.showerror("Error", f"{field_name}: Por favor, verifique la fecha (edad máxima 120 años)")
            return False, 0
        return True, age
    
    # Método para validar número de teléfono.
    @staticmethod
    def validate_phone(phone_str: str, field_name: str):

        # Validación formato básico.
        phone_str = phone_str.strip()
        if not phone_str:
            messagebox.showerror("Error", f"El campo: {field_name} es obligatorio")
            return False, ""
        
        # Validación que solo contenga números.
        clean_digits = re.sub(r'\D', '', phone_str)
        if not clean_digits.isdigit():
            messagebox.showerror("Error", f"{field_name} contiene caracteres inválidos")
            return False, ""
        
        # Validar longitud (8 dígitos sin código país).
        if len(clean_digits) == 8:
            formatted = f"{clean_digits[:4]}-{clean_digits[4:]}"
            return True, formatted
        elif len(clean_digits) == 11 and clean_digits.startswith("502"):
            local_digits = clean_digits[3:]
            formatted = f"{local_digits[:4]}-{local_digits[4:]}"
            return True, formatted
        else:
            messagebox.showerror("Error", f"{field_name} debe tener 8 dígitos\nEjemplo: 4087-3658")
            return False, ""
        
    # Método para validar email.
    @staticmethod
    def validate_email(email_str: str, field_name: str):

        # Validación formato básico.
        email_str = email_str.strip()
        if not email_str:
            messagebox.showerror("Error", f"El campo: {field_name} es obligatorio")
            return False, ""
        
        # Expresión regular para validar formato básico de email.
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not re.match(pattern, email_str):
            messagebox.showerror("Error", 
                f"{field_name} no tiene un formato válido\n"
                "Ejemplos válidos:\n"
                "• usuario@dominio.com\n"
                "• nombre.apellido@empresa.com.gt")
            return False, ""
        
        # Normalizar email para consistencia en BD.
        email_normalized = email_str.lower()
        return True, email_normalized