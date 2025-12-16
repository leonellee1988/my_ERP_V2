from constructor import MainConstructor
from wigdet_factory import WidgetFactory
from helpers import Helper
from date_widget import DateWidgetFactory
from validation_factory import ValidationFactory
from tkinter import messagebox

# Opciones para plazos de cobro.
PLAZOS_COBRO = ["Seleccione un plazo de cobro...", "Al contado", "Crédito 7 días", "Crédito 15 días",
    "Crédito 30 días", "Crédito 60 días", "Crédito 90 días"]

class CustomerApp(MainConstructor):

    # Método constructor principal.
    def __init__(self):
        super().__init__(title_module="Ingreso de Clientes")
        Helper.config_appearance("dark", "blue")
        self.after(100, self._initialize_ui)
    
    def _initialize_ui(self):
        self._customer_entry()
    
    # Método creación de clientes (ingreso de campos).
    def _customer_entry(self):

        # Frame principal.
        customer_frame = WidgetFactory.section_frame(self.main_frame, "both", 10)

        # Frame para campos.
        field_frame = WidgetFactory.field_frame(customer_frame)

        # Creación de los campos para el módulo.
        self.customer_name = WidgetFactory.entry_field(field_frame, "Nombre completo:", "Edwin Lee")
        self.customer_nit = WidgetFactory.entry_field(field_frame, "NIT:", "12345678")
        self.customer_birth_date = DateWidgetFactory.date_entry_field(field_frame, "Fecha nacimiento:")
        self.customer_phone = WidgetFactory.entry_field(field_frame, "Teléfono:", "4087-3658")
        self.customer_email = WidgetFactory.entry_field(field_frame, "Email:", "leonellee2016@gmail.com")
        self.customer_payment = WidgetFactory.combobox_field(field_frame, "Plazos de pago:", PLAZOS_COBRO)

        # Creación de botón Guardar.
        WidgetFactory.save_btn(customer_frame, "Guardar", self._save_customer)

    # Método para validar campos.
    def _validate_fields(self, name, nit, birth_date, phone, email, payment):

        # Validación de campo Nombre.
        if not ValidationFactory.required_field(name, "nombre de cliente"):
            return False
        
        # Validación de campo NIT.
        if not ValidationFactory.required_field(nit, "NIT"):
            return False
        
        # Validación de campo Fecha Nacimiento.
        if not ValidationFactory.validate_birth_date(birth_date, "fecha nacimiento"):
            return False
        
        # Validación de campo Teléfono.
        if not ValidationFactory.validate_phone(phone, "teléfono"):
            return False
        
        # Validación de campo Email.
        if not ValidationFactory.validate_email(email, "email"):
            return False
        
        # Validación de campo Plazo de Cobro.
        if not ValidationFactory.required_field(payment, "plazo de cobro"):
            return False

        return True

    # Método para guardar registros.
    def _save_customer(self):
        messagebox.showinfo("Info", "Método en construcción...")

if __name__ == "__main__":
    app = CustomerApp()
    app.mainloop()