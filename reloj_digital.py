import tkinter as tk
from tkinter import ttk
import time
from datetime import datetime

class RelojDigital:
    def __init__(self, root):
        self.root = root
        self.root.title("Reloj Digital")
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        
        # Configurar estilo
        self.root.configure(bg='#1a1a2e')
        
        # Variables
        self.hora_actual = tk.StringVar()
        self.fecha_actual = tk.StringVar()
        self.formato_24h = tk.BooleanVar(value=True)
        self.mostrar_segundos = tk.BooleanVar(value=True)
        self.mostrar_fecha = tk.BooleanVar(value=True)
        
        # Colores temas
        self.temas = {
            'oscuro': {'bg': '#1a1a2e', 'fg': '#eee', 'accent': '#16213e'},
            'azul': {'bg': '#0f3460', 'fg': '#e94560', 'accent': '#533483'},
            'verde': {'bg': '#2d4a2b', 'fg': '#a8e6cf', 'accent': '#1b5e20'},
            'púrpura': {'bg': '#4a148c', 'fg': '#ce93d8', 'accent': '#6a1b9a'}
        }
        self.tema_actual = 'oscuro'
        
        self.crear_interfaz()
        self.actualizar_reloj()
        
    def crear_interfaz(self):
        # Frame principal
        main_frame = tk.Frame(self.root, bg=self.temas[self.tema_actual]['bg'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Frame del reloj
        reloj_frame = tk.Frame(main_frame, bg=self.temas[self.tema_actual]['accent'], 
                              relief='raised', bd=3)
        reloj_frame.pack(fill='both', expand=True, pady=(0, 20))
        
        # Hora
        self.hora_label = tk.Label(reloj_frame, textvariable=self.hora_actual,
                                  font=("Digital-7", 72, "bold"),
                                  bg=self.temas[self.tema_actual]['accent'],
                                  fg=self.temas[self.tema_actual]['fg'])
        self.hora_label.pack(expand=True, pady=20)
        
        # Fecha
        self.fecha_label = tk.Label(reloj_frame, textvariable=self.fecha_actual,
                                   font=("Arial", 16),
                                   bg=self.temas[self.tema_actual]['accent'],
                                   fg=self.temas[self.tema_actual]['fg'])
        self.fecha_label.pack(pady=(0, 20))
        
        # Frame de controles
        controles_frame = tk.Frame(main_frame, bg=self.temas[self.tema_actual]['bg'])
        controles_frame.pack(fill='x', pady=10)
        
        # Opciones de formato
        opciones_frame = tk.LabelFrame(controles_frame, text="OPCIONES",
                                      font=("Arial", 10, "bold"),
                                      bg=self.temas[self.tema_actual]['bg'],
                                      fg=self.temas[self.tema_actual]['fg'])
        opciones_frame.pack(fill='x', pady=(0, 10))
        
        # Checkbox 24h
        check_24h = tk.Checkbutton(opciones_frame, text="Formato 24 horas",
                                   variable=self.formato_24h,
                                   font=("Arial", 10),
                                   bg=self.temas[self.tema_actual]['bg'],
                                   fg=self.temas[self.tema_actual]['fg'],
                                   selectcolor=self.temas[self.tema_actual]['accent'],
                                   command=self.actualizar_formato)
        check_24h.pack(anchor='w', padx=10, pady=5)
        
        # Checkbox segundos
        check_segundos = tk.Checkbutton(opciones_frame, text="Mostrar segundos",
                                       variable=self.mostrar_segundos,
                                       font=("Arial", 10),
                                       bg=self.temas[self.tema_actual]['bg'],
                                       fg=self.temas[self.tema_actual]['fg'],
                                       selectcolor=self.temas[self.tema_actual]['accent'],
                                       command=self.actualizar_formato)
        check_segundos.pack(anchor='w', padx=10, pady=5)
        
        # Checkbox fecha
        check_fecha = tk.Checkbutton(opciones_frame, text="Mostrar fecha",
                                   variable=self.mostrar_fecha,
                                   font=("Arial", 10),
                                   bg=self.temas[self.tema_actual]['bg'],
                                   fg=self.temas[self.tema_actual]['fg'],
                                   selectcolor=self.temas[self.tema_actual]['accent'],
                                   command=self.actualizar_formato)
        check_fecha.pack(anchor='w', padx=10, pady=5)
        
        # Frame de temas
        temas_frame = tk.LabelFrame(controles_frame, text="TEMAS",
                                   font=("Arial", 10, "bold"),
                                   bg=self.temas[self.tema_actual]['bg'],
                                   fg=self.temas[self.tema_actual]['fg'])
        temas_frame.pack(fill='x', pady=(0, 10))
        
        # Botones de tema
        temas_botones_frame = tk.Frame(temas_frame, bg=self.temas[self.tema_actual]['bg'])
        temas_botones_frame.pack(pady=10)
        
        colores_tema = {
            'oscuro': '#1a1a2e',
            'azul': '#0f3460', 
            'verde': '#2d4a2b',
            'púrpura': '#4a148c'
        }
        
        for i, (tema, color) in enumerate(colores_tema.items()):
            btn = tk.Button(temas_botones_frame, text=tema.capitalize(),
                          bg=color, fg='white',
                          font=("Arial", 9, "bold"),
                          width=10,
                          command=lambda t=tema: self.cambiar_tema(t))
            btn.grid(row=0, column=i, padx=5)
        
        # Frame de información
        info_frame = tk.Frame(controles_frame, bg=self.temas[self.tema_actual]['bg'])
        info_frame.pack(fill='x')
        
        # Información adicional
        self.info_label = tk.Label(info_frame, text="",
                                  font=("Arial", 9),
                                  bg=self.temas[self.tema_actual]['bg'],
                                  fg=self.temas[self.tema_actual]['fg'])
        self.info_label.pack(pady=5)
        
        # Botón de salir
        salir_btn = tk.Button(controles_frame, text="SALIR",
                             font=("Arial", 10, "bold"),
                             bg='#e74c3c', fg='white',
                             width=10,
                             command=self.root.quit)
        salir_btn.pack(pady=10)
        
    def actualizar_reloj(self):
        ahora = datetime.now()
        
        # Formato de hora
        if self.formato_24h.get():
            if self.mostrar_segundos.get():
                formato_hora = "%H:%M:%S"
            else:
                formato_hora = "%H:%M"
        else:
            if self.mostrar_segundos.get():
                formato_hora = "%I:%M:%S %p"
            else:
                formato_hora = "%I:%M %p"
        
        hora_str = ahora.strftime(formato_hora)
        self.hora_actual.set(hora_str)
        
        # Formato de fecha
        if self.mostrar_fecha.get():
            dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
            meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", 
                   "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
            
            dia_semana = dias_semana[ahora.weekday()]
            dia = ahora.day
            mes = meses[ahora.month - 1]
            año = ahora.year
            
            fecha_str = f"{dia_semana}, {dia} de {mes} de {año}"
            self.fecha_actual.set(fecha_str)
            self.fecha_label.pack(pady=(0, 20))
        else:
            self.fecha_actual.set("")
            self.fecha_label.pack_forget()
        
        # Actualizar información adicional
        zona_horaria = time.tzname[0]
        semana_año = ahora.isocalendar()[1]
        dia_año = ahora.timetuple().tm_yday
        
        info_text = f"Zona horaria: {zona_horaria} | Semana {semana_año} | Día {dia_año} del año"
        self.info_label.config(text=info_text)
        
        # Programar siguiente actualización
        self.root.after(1000, self.actualizar_reloj)
        
    def actualizar_formato(self):
        # Forzar actualización inmediata
        self.actualizar_reloj()
        
    def cambiar_tema(self, tema):
        self.tema_actual = tema
        
        # Actualizar colores de todos los widgets
        self.root.configure(bg=self.temas[tema]['bg'])
        
        # Actualizar frame principal
        for widget in self.root.winfo_children():
            self.actualizar_widget_theme(widget, tema)
            
    def actualizar_widget_theme(self, widget, tema):
        try:
            if isinstance(widget, (tk.Frame, tk.LabelFrame)):
                widget.configure(bg=self.temas[tema]['bg'])
            
            if isinstance(widget, tk.Label):
                widget.configure(bg=self.temas[tema]['bg'], fg=self.temas[tema]['fg'])
            
            if isinstance(widget, tk.Checkbutton):
                widget.configure(bg=self.temas[tema]['bg'], fg=self.temas[tema]['fg'],
                               selectcolor=self.temas[tema]['accent'])
            
            if isinstance(widget, tk.Button) and "SALIR" not in widget.cget("text"):
                widget.configure(bg=self.temas[tema]['accent'], fg=self.temas[tema]['fg'])
            
            # Recursivamente actualizar hijos
            for child in widget.winfo_children():
                self.actualizar_widget_theme(child, tema)
                
        except:
            pass  # Ignorar widgets que no se pueden configurar

def main():
    root = tk.Tk()
    
    # Intentar usar fuente digital si está disponible
    try:
        root.option_add('*Font', 'Digital-7')
    except:
        pass  # Usar fuente por defecto si no está disponible
    
    reloj = RelojDigital(root)
    
    # Centrar ventana en pantalla
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main()
