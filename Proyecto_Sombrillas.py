import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

archivo_datos = "sombrillas.json"
cantidad_total = 300 #Cantidad de sombrillas
columnas = 5 #Cuántas sombrillas querés por fila visualmente

#---Crear y guardar datos en JSON---

def cargar_datos():
    if os.path.exists(archivo_datos):
        try:
            with open(archivo_datos, "r") as archivo_json:
                return json.load(archivo_json)
        except json.JSONDecodeError:
            print("Se creara un sistema nuevo de emergencia.")
        try:
            os.rename(archivo_datos, archivo_datos + ".corrupto")
        except:
            pass
        return crear_sistema_nuevo()
    else:
        return crear_sistema_nuevo()
    
def crear_sistema_nuevo():
    nuevo_inventario = {
        str(id_sombrilla): {"estado": "libre"}
        for id_sombrilla in range(1, cantidad_total + 1)
    }
    guardar_datos(nuevo_inventario)
    return nuevo_inventario

def guardar_datos(inventario):
    with open(archivo_datos, "w") as archivo:
        json.dump(inventario, archivo, indent=4)

# ---INTERFAZ GRÁFICA---

class AppSombrillas:
    
    def __init__(self, ventana_principal):
        self.root = ventana_principal
        self.root.title("Gestión de Sombrillas - Piletas Namuncura")
        self.inventario = cargar_datos()

        self.mapa_botones = {}
        self.frame_botones = tk.Frame(self.root)
        self.frame_botones.pack(padx=10, pady=10)

        boton_reiniciar = tk.Button(
            self.root, 
            text="REINICIAR DIA",
            bg="darkred",fg="white",
            command=self.reiniciar_dia
        ) 
        boton_reiniciar.pack(pady=20,padx=20)

        boton_tamaño_grilla = tk.Button(
            self.root,
            text="⚙ CAMBIAR CANTIDAD TOTAL",
            bg="gray", fg="white",
            command=self.cambiar_capacidad_sistema
        )
        boton_tamaño_grilla.pack(pady=5, padx=20)

        self.renderizar_grilla()

    def renderizar_grilla(self):
        for widget in self.frame_botones.winfo_children():
            widget.destroy()

        for indice, id_sombrilla in enumerate(self.inventario):
            info_sombrilla = self.inventario[id_sombrilla]
            color_fondo = "red" if info_sombrilla["estado"] == "ocupada" else "green"

            boton = tk.Button(
                self.frame_botones, 
                text=id_sombrilla, 
                bg=color_fondo, fg="white",
                width=4, height=2,
                command=lambda ids=id_sombrilla: self.procesar_click(ids)
            )
            
            cantidad_actual = len(self.inventario)
            columnas_dinamicas = 25 if cantidad_actual > 100 else 15

            fila = indice // columnas_dinamicas
            columna = indice % columnas_dinamicas
            boton.grid(row=fila, column=columna, padx=1, pady=1)
            
            self.mapa_botones[id_sombrilla] = boton

    def procesar_click(self, id_sombrilla):
        estado_actual = self.inventario[id_sombrilla]["estado"]
        boton_seleccionado = self.mapa_botones[id_sombrilla]

        if estado_actual == "libre":
            self.alquilar_sombrilla(id_sombrilla,boton_seleccionado)
        else:
            self.intentar_liberar(id_sombrilla,boton_seleccionado)

    def alquilar_sombrilla(self,id_sombrilla,boton):
        self.inventario[id_sombrilla]["estado"] = "ocupada"
        guardar_datos(self.inventario)
        boton.config(bg="red")

    def intentar_liberar(self,id_sombrilla,boton):
        if messagebox.askyesno("Liberar", f"¿Desea liberar la sombrilla numero {id_sombrilla}?"):
            self.inventario[id_sombrilla]["estado"] = "libre"
            guardar_datos(self.inventario)
            boton.config(bg="green")

    def reiniciar_dia(self):
        if messagebox.askyesno("CERRAR DIA", "¿Seguro que queres reinciar el sistema?\nSe liberaran TODAS las sombrillas."):
            for id_sombrilla in self.inventario:
                self.inventario[id_sombrilla]["estado"] = "libre"
                self.mapa_botones[id_sombrilla].config(bg="green")
            guardar_datos(self.inventario)
            messagebox.showinfo("¡Excelente!","Se ha iniciando un nuevo dia. Todas las sombrillas estan libres.")

    def cambiar_capacidad_sistema(self):
        nueva_cantidad = simpledialog.askinteger(
            "Configuracion",
            "¿Cuantas sombrillas tendrá el sistema ahora?\n(Cuidado: Esto borrará los datos actuales)", minvalue=1, maxvalue=1000
        )

        if nueva_cantidad:
            self.inventario = {
                str(id_sombrilla): {"estado": "libre"}
                for id_sombrilla in range(1, nueva_cantidad+1)
            }
            guardar_datos(self.inventario)
            self.root.title(f"Gestión de Sombrillas - Total: {nueva_cantidad}")
            self.renderizar_grilla()
            messagebox.showinfo("Éxito", f"Sistema reconfigurado para {nueva_cantidad} sombrillas.")

# ---Inicio del programa---

if __name__ == "__main__":
    ventana_principal = tk.Tk()
    app = AppSombrillas(ventana_principal)
    ventana_principal.mainloop() 