import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import os
from datetime import datetime
import random

class MVCLearningApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Laboratorio: Migración a MVC - TADW Semana 4")
        self.root.geometry("1000x700")  # Un poco más compacto
        self.root.configure(bg='#f0f0f0')
        
        # Variables de seguimiento
        self.current_step = 0
        self.student_name = ""
        self.group = ""
        self.evidence_data = []
        
        # Inicializar TODAS las variables de confirmación aquí
        self.confirm_var1 = tk.BooleanVar()
        self.confirm_var2 = tk.BooleanVar()
        self.confirm_var3 = tk.BooleanVar()
        self.confirm_var4 = tk.BooleanVar()
        self.confirm_var5 = tk.BooleanVar()
        self.confirm_var6 = tk.BooleanVar()
        
        # Configurar estilo
        self.style = ttk.Style()
        self.style.configure('Title.TLabel', font=('Helvetica', 18, 'bold'), background='#f0f0f0', foreground='#2c3e50')
        self.style.configure('Subtitle.TLabel', font=('Helvetica', 14, 'bold'), background='#f0f0f0', foreground='#34495e')
        self.style.configure('Content.TLabel', font=('Helvetica', 11), background='#f0f0f0', wraplength=900)
        self.style.configure('Code.TLabel', font=('Consolas', 10), background='#ecf0f1', foreground='#2c3e50')
        self.style.configure('Alert.TLabel', font=('Helvetica', 12, 'bold'), background='#fff3cd', foreground='#856404')
        
        # Crear Canvas con Scrollbar para que todo sea scrolleable
        self.canvas = tk.Canvas(root, bg='#f0f0f0')
        self.scrollbar = ttk.Scrollbar(root, orient="vertical", command=self.canvas.yview)
        self.main_frame = tk.Frame(self.canvas, bg='#f0f0f0')
        
        # Configurar el scroll
        self.main_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.main_frame, anchor="nw", width=960)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        # Empaquetar canvas y scrollbar
        self.canvas.pack(side="left", fill="both", expand=True, padx=20, pady=20)
        self.scrollbar.pack(side="right", fill="y")
        
        # Habilitar scroll con rueda del ratón
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        
        self.show_welcome()
    
    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def clear_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
    
    def show_welcome(self):
        self.clear_frame()
        
        ttk.Label(self.main_frame, text="EVIDENCIA DE CLASE: MIGRACIÓN A MVC", 
                 style='Title.TLabel').pack(pady=20)
        
        ttk.Label(self.main_frame, 
                 text="Tópicos Avanzados de Desarrollo Web - Semana 4\n"
                      "Deuda Técnica y Arquitectura MVC",
                 style='Subtitle.TLabel').pack(pady=10)
        
        info_frame = tk.Frame(self.main_frame, bg='white', bd=2, relief='groove', padx=20, pady=20)
        info_frame.pack(fill='x', pady=20)
        
        content = """Este asistente te guiará paso a paso para:

1. Descargar y preparar el proyecto MVC (mi_api_mvc.zip)
2. Instalar dependencias (package.json, npm install)
3. Levantar el servidor Node.js
4. Realizar 4 pruebas de funcionalidad en Thunder Client
5. Documentar evidencias (4 screenshots)
6. Crear el documento Word para entrega en Moodle

REQUISITOS PREVIOS:
• Tener instalado Node.js (versión 18+)
• Tener VS Code instalado
• Tener Thunder Client (extensión de VS Code) o Postman
• Conexión a Internet para descargar dependencias"""
        
        tk.Label(info_frame, text=content, font=('Helvetica', 11), 
                bg='white', justify=tk.LEFT).pack(anchor='w')
        
        btn_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
        btn_frame.pack(pady=30)
        
        ttk.Button(btn_frame, text="Iniciar Proceso", 
                  command=self.ask_student_info, width=30).pack(pady=10)
    
    def ask_student_info(self):
        self.clear_frame()
        
        ttk.Label(self.main_frame, text="Datos del Estudiante", 
                 style='Subtitle.TLabel').pack(pady=20)
        
        form_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
        form_frame.pack(pady=20)
        
        tk.Label(form_frame, text="Nombre completo:", font=('Helvetica', 11), 
                bg='#f0f0f0').grid(row=0, column=0, sticky='w', pady=10, padx=5)
        self.name_entry = tk.Entry(form_frame, font=('Helvetica', 11), width=40)
        self.name_entry.grid(row=0, column=1, pady=10, padx=5)
        
        tk.Label(form_frame, text="Grupo:", font=('Helvetica', 11), 
                bg='#f0f0f0').grid(row=1, column=0, sticky='w', pady=10, padx=5)
        self.group_entry = tk.Entry(form_frame, font=('Helvetica', 11), width=40)
        self.group_entry.grid(row=1, column=1, pady=10, padx=5)
        
        ttk.Button(self.main_frame, text="Continuar al Paso 1", 
                  command=self.save_student_info, width=25).pack(pady=30)
    
    def save_student_info(self):
        self.student_name = self.name_entry.get().strip()
        self.group = self.group_entry.get().strip()
        
        if not self.student_name or not self.group:
            messagebox.showwarning("Datos incompletos", "Por favor ingresa tu nombre y grupo")
            return
        
        self.step1_download()
    
    def step1_download(self):
        self.clear_frame()
        self.current_step = 1
        
        ttk.Label(self.main_frame, text="PASO 1: Descarga del Proyecto MVC", 
                 style='Subtitle.TLabel').pack(pady=20)
        
        ttk.Label(self.main_frame, 
                 text="Descarga el archivo mi_api_mvc.zip desde la plataforma (EducaTec/Moodle)",
                 style='Content.TLabel').pack(pady=10)
        
        steps_frame = tk.Frame(self.main_frame, bg='white', bd=2, relief='groove', padx=20, pady=20)
        steps_frame.pack(fill='x', pady=20)
        
        steps = """INSTRUCCIONES:
1. Ve a la sección de Recursos de la Semana 4 en Moodle
2. Descarga el archivo: mi_api_mvc.zip
3. Descomprime el ZIP en tu Escritorio (Desktop)
4. Deberías tener una carpeta llamada: mi_api_mvc
   Con esta estructura:
   mi_api_mvc/
   ├── server.js
   ├── models/
   │   └── tarea.model.js
   ├── controllers/
   │   └── tarea.controller.js
   └── routes/
       └── tarea.routes.js"""
        
        tk.Label(steps_frame, text=steps, font=('Consolas', 10), 
                bg='white', justify=tk.LEFT).pack(anchor='w')
        
        self.confirm_var1 = tk.BooleanVar()
        tk.Checkbutton(self.main_frame, text="He descargado y descomprimido la carpeta mi_api_mvc", 
                      variable=self.confirm_var1, font=('Helvetica', 11), 
                      bg='#f0f0f0').pack(pady=20)
        
        ttk.Button(self.main_frame, text="Continuar al Paso 2", 
                  command=lambda: self.validate_step(1, self.step2_package), width=25).pack(pady=10)
    
    def step2_package(self):
        self.clear_frame()
        self.current_step = 2
        
        ttk.Label(self.main_frame, text="PASO 2: Crear package.json", 
                 style='Subtitle.TLabel').pack(pady=20)
        
        ttk.Label(self.main_frame, 
                 text="Abre VS Code y la terminal para inicializar el proyecto",
                 style='Content.TLabel').pack(pady=10)
        
        # Frame de comandos
        cmd_frame = tk.LabelFrame(self.main_frame, text="Comandos a ejecutar", 
                                 font=('Helvetica', 11, 'bold'), bg='#ecf0f1', padx=15, pady=15)
        cmd_frame.pack(fill='x', pady=15, padx=10)
        
        cmd_text = """1. Abre VS Code
2. File → Open Folder → Selecciona la carpeta mi_api_mvc
3. Abre la terminal: Terminal → New Terminal (o presiona Ctrl + ñ)
4. Ejecuta el comando:

   npm init -y

EXPLICACIÓN:
Este comando crea el archivo package.json con la configuración inicial del proyecto.
El flag -y acepta todas las opciones por defecto."""
        
        tk.Label(cmd_frame, text=cmd_text, font=('Consolas', 10), 
                bg='#ecf0f1', justify=tk.LEFT).pack(anchor='w')
        
        # Verificación
        verify_frame = tk.Frame(self.main_frame, bg='#fff3cd', bd=2, relief='solid', padx=15, pady=15)
        verify_frame.pack(fill='x', pady=20)
        
        tk.Label(verify_frame, text="VERIFICACIÓN: Después de ejecutar el comando, debe aparecer un archivo package.json en tu explorador de archivos (lado izquierdo de VS Code)", 
                font=('Helvetica', 11, 'bold'), bg='#fff3cd', wraplength=800).pack()
        
        self.confirm_var2 = tk.BooleanVar()
        tk.Checkbutton(self.main_frame, text="He ejecutado npm init -y y veo el archivo package.json", 
                      variable=self.confirm_var2, font=('Helvetica', 11), 
                      bg='#f0f0f0').pack(pady=20)
        
        ttk.Button(self.main_frame, text="Continuar al Paso 3", 
                  command=lambda: self.validate_step(2, self.step3_install), width=25).pack(pady=10)
    
    def step3_install(self):
        self.clear_frame()
        self.current_step = 3
        
        ttk.Label(self.main_frame, text="PASO 3: Instalar Dependencias", 
                 style='Subtitle.TLabel').pack(pady=20)
        
        ttk.Label(self.main_frame, 
                 text="Instala las librerías necesarias para que el proyecto funcione",
                 style='Content.TLabel').pack(pady=10)
        
        cmd_frame = tk.LabelFrame(self.main_frame, text="Comando a ejecutar", 
                                 font=('Helvetica', 11, 'bold'), bg='#ecf0f1', padx=15, pady=15)
        cmd_frame.pack(fill='x', pady=15, padx=10)
        
        cmd_text = """En la misma terminal de VS Code, ejecuta:

   npm install express lowdb

EXPLICACIÓN:
• express: Framework web que usamos para crear el servidor HTTP
• lowdb: Base de datos ligera que guarda datos en archivo JSON (db.json)

Esto descargará las librerías en la carpeta node_modules y actualizará package.json"""
        
        tk.Label(cmd_frame, text=cmd_text, font=('Consolas', 10), 
                bg='#ecf0f1', justify=tk.LEFT).pack(anchor='w')
        
        verify_frame = tk.Frame(self.main_frame, bg='#d4edda', bd=2, relief='solid', padx=15, pady=15)
        verify_frame.pack(fill='x', pady=20)
        
        tk.Label(verify_frame, text="VERIFICACIÓN: Debe aparecer:\n• Carpeta node_modules\n• Archivo package-lock.json\n• En package.json debe aparecer 'express' y 'lowdb' en dependencies", 
                font=('Helvetica', 11), bg='#d4edda', wraplength=800).pack()
        
        self.confirm_var3 = tk.BooleanVar()
        tk.Checkbutton(self.main_frame, text="He ejecutado npm install express lowdb y veo la carpeta node_modules", 
                      variable=self.confirm_var3, font=('Helvetica', 11), 
                      bg='#f0f0f0').pack(pady=20)
        
        ttk.Button(self.main_frame, text="Continuar al Paso 4", 
                  command=lambda: self.validate_step(3, self.step4_run_server), width=25).pack(pady=10)
    
    def step4_run_server(self):
        self.clear_frame()
        self.current_step = 4
        
        ttk.Label(self.main_frame, text="PASO 4: Levantar el Servidor", 
                 style='Subtitle.TLabel').pack(pady=20)
        
        cmd_frame = tk.LabelFrame(self.main_frame, text="Comando a ejecutar", 
                                 font=('Helvetica', 11, 'bold'), bg='#ecf0f1', padx=15, pady=15)
        cmd_frame.pack(fill='x', pady=15, padx=10)
        
        cmd_text = """En la terminal, ejecuta:

   node server.js

Si todo está correcto, verás este mensaje:

   ✅ Servidor MVC activo en http://localhost:3000
   💾 Base de datos: db.json

⚠️ IMPORTANTE: No cierres la terminal ni presiones Ctrl+C. 
El servidor debe quedar corriendo para las pruebas."""
        
        tk.Label(cmd_frame, text=cmd_text, font=('Consolas', 10), 
                bg='#ecf0f1', justify=tk.LEFT).pack(anchor='w')
        
        # Troubleshooting
        trouble_frame = tk.LabelFrame(self.main_frame, text="Solución de problemas comunes", 
                                     font=('Helvetica', 11, 'bold'), bg='#f8d7da', padx=15, pady=15)
        trouble_frame.pack(fill='x', pady=15, padx=10)
        
        trouble_text = """• Error: 'node' no se reconoce → Instala Node.js desde nodejs.org
• Error: 'Cannot find module' → Ejecuta npm install nuevamente
• Error: 'Port 3000 already in use' → Cambia el puerto en server.js a 3001"""
        
        tk.Label(trouble_frame, text=trouble_text, font=('Helvetica', 10), 
                bg='#f8d7da', justify=tk.LEFT).pack(anchor='w')
        
        self.confirm_var4 = tk.BooleanVar()
        tk.Checkbutton(self.main_frame, text="El servidor está corriendo y veo el mensaje 'Servidor MVC activo'", 
                      variable=self.confirm_var4, font=('Helvetica', 11), 
                      bg='#f0f0f0').pack(pady=20)
        
        ttk.Button(self.main_frame, text="Continuar a Pruebas", 
                  command=lambda: self.validate_step(4, self.step5_tests), width=25).pack(pady=10)
    
    def step5_tests(self):
        self.clear_frame()
        self.current_step = 5
        
        ttk.Label(self.main_frame, text="PASO 5: Pruebas de Funcionalidad (4 Screenshots)", 
                 style='Subtitle.TLabel').pack(pady=20)
        
        ttk.Label(self.main_frame, 
                 text="Abre Thunder Client (extensión del rayo en VS Code) y realiza estas 4 pruebas:",
                 style='Content.TLabel').pack(pady=10)
        
        # Prueba 1
        test1_frame = tk.LabelFrame(self.main_frame, text="PRUEBA 1: Ruta raíz (Screenshot #1)", 
                                   font=('Helvetica', 11, 'bold'), bg='#e3f2fd', padx=15, pady=15)
        test1_frame.pack(fill='x', pady=10, padx=10)
        
        test1_text = """Método: GET
URL: http://localhost:3000/
Resultado esperado: "¡Servidor MVC funcionando! 🚀"

Esta prueba verifica que el servidor está respondiendo."""
        tk.Label(test1_frame, text=test1_text, font=('Consolas', 10), 
                bg='#e3f2fd', justify=tk.LEFT).pack(anchor='w')
        
        # Prueba 2
        test2_frame = tk.LabelFrame(self.main_frame, text="PRUEBA 2: Obtener todas las tareas (Screenshot #2)", 
                                   font=('Helvetica', 11, 'bold'), bg='#e8f5e9', padx=15, pady=15)
        test2_frame.pack(fill='x', pady=10, padx=10)
        
        test2_text = """Método: GET
URL: http://localhost:3000/api/tareas
Resultado esperado: [] (array vacío) o las tareas si ya hay datos

Esta prueba verifica que el Modelo (Lowdb) está leyendo datos."""
        tk.Label(test2_frame, text=test2_text, font=('Consolas', 10), 
                bg='#e8f5e9', justify=tk.LEFT).pack(anchor='w')
        
        # Prueba 3
        test3_frame = tk.LabelFrame(self.main_frame, text="PRUEBA 3: Crear nueva tarea (Screenshot #3)", 
                                   font=('Helvetica', 11, 'bold'), bg='#fff3e0', padx=15, pady=15)
        test3_frame.pack(fill='x', pady=10, padx=10)
        
        test3_text = """Método: POST
URL: http://localhost:3000/api/tareas
Headers: Content-Type: application/json
Body (JSON):
{
  "titulo": "Tarea de prueba MVC",
  "completada": false
}

Resultado esperado: Status 201 Created + objeto creado con id numérico

Esta prueba verifica que el Controller procesa POST y el Modelo guarda."""
        tk.Label(test3_frame, text=test3_text, font=('Consolas', 10), 
                bg='#fff3e0', justify=tk.LEFT).pack(anchor='w')
        
        # Prueba 4
        test4_frame = tk.LabelFrame(self.main_frame, text="PRUEBA 4: Verificar persistencia (Screenshot #4)", 
                                   font=('Helvetica', 11, 'bold'), bg='#f3e5f5', padx=15, pady=15)
        test4_frame.pack(fill='x', pady=10, padx=10)
        
        test4_text = """Método: GET
URL: http://localhost:3000/api/tareas
Resultado esperado: Array con la tarea creada en la Prueba 3

Esta prueba verifica que los datos persisten en db.json (Modelo funciona)."""
        tk.Label(test4_frame, text=test4_text, font=('Consolas', 10), 
                bg='#f3e5f5', justify=tk.LEFT).pack(anchor='w')
        
        ttk.Label(self.main_frame, 
                 text="💡 Tip: En Thunder Client, crea una Collection llamada 'Evidencia MVC' y guarda estas 4 peticiones",
                 style='Alert.TLabel').pack(pady=15)
        
        self.confirm_var5 = tk.BooleanVar()
        tk.Checkbutton(self.main_frame, text="He realizado las 4 pruebas y tengo los 4 screenshots", 
                      variable=self.confirm_var5, font=('Helvetica', 11, 'bold'), 
                      bg='#f0f0f0').pack(pady=20)
        
        ttk.Button(self.main_frame, text="Continuar a Documento Word", 
                  command=lambda: self.validate_step(5, self.step6_document), width=25).pack(pady=10)
    
    def step6_document(self):
        self.clear_frame()
        self.current_step = 6
        
        ttk.Label(self.main_frame, text="PASO 6: Crear Documento de Evidencia", 
                 style='Subtitle.TLabel').pack(pady=20)
        
        ttk.Label(self.main_frame, 
                 text="Crea un documento Word (.docx) con esta estructura exacta:",
                 style='Content.TLabel').pack(pady=10)
        
        doc_frame = tk.Frame(self.main_frame, bg='white', bd=2, relief='solid', padx=20, pady=20)
        doc_frame.pack(fill='both', expand=True, pady=15, padx=10)
        
        doc_content = f"""PORTADA
----------------------------------------
UNIVERSIDAD TECNOLÓGICA DE XALAPA
Ingeniería en TICS

Tópicos Avanzados de Desarrollo Web
Evidencia de Clase: Migración a MVC

Nombre del Estudiante: {self.student_name}
Grupo: {self.group}
Fecha: {datetime.now().strftime('%d/%m/%Y')}

----------------------------------------

SECCIÓN 1: EVIDENCIA DE INSTALACIÓN
[Pegar Screenshot de la terminal mostrando npm install completado]

SECCIÓN 2: PRUEBA 1 - RUTA RAÍZ
[Pegar Screenshot de Thunder Client: GET http://localhost:3000/]
Descripción: Verificación de que el servidor MVC responde correctamente.

SECCIÓN 3: PRUEBA 2 - LISTAR TAREAS (VACÍO)
[Pegar Screenshot de Thunder Client: GET /api/tareas devolviendo []]
Descripción: Estado inicial de la base de datos (array vacío).

SECCIÓN 4: PRUEBA 3 - CREAR TAREA
[Pegar Screenshot de Thunder Client: POST /api/tareas con Status 201]
Descripción: Creación exitosa de recurso mediante método POST.

SECCIÓN 5: PRUEBA 4 - VERIFICAR PERSISTENCIA
[Pegar Screenshot de Thunder Client: GET /api/tareas mostrando el array con datos]
Descripción: Verificación de que la arquitectura MVC persiste datos correctamente.

SECCIÓN 6: ANÁLISIS REFLEXIVO (5 líneas mínimo)
Describe: ¿Qué diferencias notas entre esta estructura MVC y el código spaghetti de la semana pasada?
Menciona: Separación de responsabilidades, mantenibilidad, organización de archivos."""
        
        text_widget = scrolledtext.ScrolledText(doc_frame, wrap=tk.WORD, font=('Consolas', 10), 
                                               height=20, padx=10, pady=10)
        text_widget.pack(fill='both', expand=True)
        text_widget.insert(tk.END, doc_content)
        text_widget.config(state=tk.DISABLED)
        
        ttk.Label(self.main_frame, 
                 text="Nombre del archivo: Evidencia_MVC_{tu_nombre}.docx".format(tu_nombre=self.student_name.replace(" ", "_")),
                 style='Subtitle.TLabel').pack(pady=15)
        
        self.confirm_var6 = tk.BooleanVar()
        tk.Checkbutton(self.main_frame, text="He creado el documento Word con los 4 screenshots y el análisis", 
                      variable=self.confirm_var6, font=('Helvetica', 11, 'bold'), 
                      bg='#f0f0f0').pack(pady=20)
        
        ttk.Button(self.main_frame, text="Continuar a Entrega Moodle", 
                  command=lambda: self.validate_step(6, self.step7_moodle), width=25).pack(pady=10)
    
    def step7_moodle(self):
        self.clear_frame()
        
        ttk.Label(self.main_frame, text="PASO 7: Entrega en Moodle", 
                 style='Subtitle.TLabel').pack(pady=20)
        
        ttk.Label(self.main_frame, 
                 text="Sube tu evidencia siguiendo estas instrucciones:",
                 style='Content.TLabel').pack(pady=10)
        
        moodle_frame = tk.Frame(self.main_frame, bg='#e3f2fd', bd=2, relief='groove', padx=20, pady=20)
        moodle_frame.pack(fill='x', pady=20)
        
        moodle_text = """1. Ve a la sección SEMANA 4 en Moodle
2. Busca la tarea: "Evidencia de clase: Migración a MVC"
3. Adjunta tu archivo: Evidencia_MVC_[TuNombre].docx
4. Verifica que incluyas:
   ✓ Los 4 screenshots de Thunder Client
   ✓ El análisis reflexivo (Sección 6)
   ✓ Tu nombre completo en la portada
5. Envía la tarea antes de la fecha límite

NOTA: También puedes subir el archivo db.json generado como evidencia adicional opcional."""
        
        tk.Label(moodle_frame, text=moodle_text, font=('Helvetica', 11), 
                bg='#e3f2fd', justify=tk.LEFT).pack(anchor='w')
        
        # Resumen final
        summary_frame = tk.LabelFrame(self.main_frame, text="Resumen de tu trabajo", 
                                     font=('Helvetica', 12, 'bold'), bg='white', padx=15, pady=15)
        summary_frame.pack(fill='x', pady=20)
        
        summary = f"""Estudiante: {self.student_name}
Grupo: {self.group}
Pasos completados: 7/7
Archivo a entregar: Evidencia_MVC_{self.student_name.replace(" ", "_")}.docx

Estructura MVC implementada:
✓ server.js (configuración)
✓ models/tarea.model.js (acceso a datos)
✓ controllers/tarea.controller.js (lógica de negocio)
✓ routes/tarea.routes.js (definición de rutas)"""
        
        tk.Label(summary_frame, text=summary, font=('Consolas', 10), 
                bg='white', justify=tk.LEFT).pack(anchor='w')
        
        ttk.Button(self.main_frame, text="Finalizar y Cerrar", 
                  command=self.root.quit, width=25).pack(pady=30)
        
        messagebox.showinfo("¡Felicidades!", 
                           "Has completado la evidencia de la Semana 4: Migración a MVC.\n\n"
                           "Recuerda subir tu documento Word a Moodle antes de la fecha límite.")
    
    def validate_step(self, step_num, next_func):
        confirm_vars = {
            1: self.confirm_var1,
            2: self.confirm_var2,
            3: self.confirm_var3,
            4: self.confirm_var4,
            5: self.confirm_var5,
            6: self.confirm_var6
        }
        
        if not confirm_vars[step_num].get():
            messagebox.showwarning("Paso incompleto", 
                                  "Por favor marca la casilla de confirmación antes de continuar.\n\n"
                                  "Si tienes dudas, revisa las instrucciones o consulta al profesor.")
            return
        
        next_func()

if __name__ == "__main__":
    root = tk.Tk()
    app = MVCLearningApp(root)
    root.mainloop()
