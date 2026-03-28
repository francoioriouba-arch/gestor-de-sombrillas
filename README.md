# 🏖️ Gestor de Sombrillas (Pool Umbrella Manager)

Una aplicación de escritorio desarrollada para gestionar visualmente la disponibilidad y reserva de sombrillas en el área de una pileta. 

Este proyecto nació para solucionar un problema real de organización, permitiendo ver de un vistazo qué ubicaciones están libres u ocupadas.

### 🛠️ Tecnologías utilizadas
* **Lenguaje:** Python
* **Interfaz Gráfica (GUI):** Tkinter
* **Persistencia de Datos:** JSON

### ✨ Funcionalidades principales
* **Grilla Visual Interactiva:** Representación gráfica de las sombrillas que cambia de color al instante (Verde = Libre, Rojo = Ocupada) mediante eventos de clic.
* **Persistencia Local:** Los estados se guardan automáticamente en un archivo `.json`, incluyendo manejo de errores por si el archivo se corrompe.
* **Reinicio Diario:** Función para limpiar todas las reservas y preparar el sistema para un nuevo día.
* **Configuración Dinámica:** Capacidad de modificar la cantidad total de sombrillas disponibles en el sistema.

### 💡 Lo que aprendí
Desarrollar este proyecto me permitió afianzar mis conocimientos en el manejo de estados de una interfaz de usuario, lectura/escritura de archivos (I/O), y resolución de problemas lógico-matemáticos aplicados al posicionamiento de elementos en pantalla.
