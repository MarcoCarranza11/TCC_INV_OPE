#  PROGRAMA: Calculadora y Simulador de Teoría de Colas M/M/1
#  Descripción:
#     - Calcula parámetros del modelo M/M/1
#     - Muestra resultados explicados
#     - Usa una interfaz gráfica con Tkinter
import tkinter as tk
from tkinter import messagebox

# ---------------------------------------------------------------
#   FUNCIÓN QUE GENERA ANÁLISIS Y RECOMENDACIONES
# ---------------------------------------------------------------
def generar_analisis(rho, W, Wq, L, Lq):
    """
    Esta función interpreta los resultados numéricos del modelo M/M/1
    y produce un texto con conclusiones y recomendaciones prácticas
    para toma de decisiones o justificación de inversiones.
    """

    analisis = "ANÁLISIS Y RECOMENDACIONES\n"
    analisis += "-----------------------------------------\n"

    # --- INTERPRETACIÓN DE LA UTILIZACIÓN DEL SISTEMA (ρ) ---
    analisis += f"1. Utilización del servidor (ρ = {rho:.2f}):\n"
    
    if rho < 0.50:
        analisis += "   → El servidor está subutilizado. No existe congestión.\n"
        analisis += "   → No es necesario invertir en más capacidad.\n\n"
    elif 0.50 <= rho < 0.80:
        analisis += "   → El sistema trabaja de forma eficiente.\n"
        analisis += "   → El tiempo de espera es razonable.\n\n"
    elif 0.80 <= rho < 0.90:
        analisis += "   → El servidor está bastante ocupado.\n"
        analisis += "   → Podría considerarse optimizar procesos o supervisar aumentos de demanda.\n\n"
    else:  # ρ >= 0.90
        analisis += "   → El sistema está cerca de saturarse.\n"
        analisis += "   → Se recomienda analizar aumentar capacidad (otro servidor o mejorar velocidad).\n\n"

    # --- INTERPRETACIÓN DE ESPERAS ---
    analisis += f"2. Tiempo promedio en cola (Wq = {Wq:.2f} min):\n"
    if Wq < 0.30:
        analisis += "   → El cliente casi no espera. Excelente nivel de servicio.\n\n"
    elif Wq < 1:
        analisis += "   → La espera es moderada. Aún aceptable.\n\n"
    else:
        analisis += "   → La espera es alta. Los clientes pueden mostrar inconformidad.\n"
        analisis += "   → Se recomienda analizar la demanda o mejorar la tasa de servicio.\n\n"

    # --- INTERPRETACIÓN DEL NÚMERO PROMEDIO DE CLIENTES ---
    analisis += f"3. Longitud de cola (Lq = {Lq:.2f} clientes):\n"
    if Lq < 1:
        analisis += "   → La cola es casi inexistente.\n\n"
    elif Lq < 3:
        analisis += "   → Cola promedio razonable.\n\n"
    else:
        analisis += "   → La cola es considerable y requiere atención.\n\n"

    # --- CONCLUSIÓN GENERAL ---
    analisis += "4. Conclusión general:\n"
    if rho < 0.80:
        analisis += "   → El sistema opera adecuadamente. No se requieren inversiones.\n"
    else:
        analisis += "   → El sistema tiene riesgo de congestión. Se recomienda evaluar mejoras.\n"

    return analisis

# ---------------------------------------------------------------
#   FUNCIÓN QUE CALCULA LOS INDICADORES DEL MODELO M/M/1
# ---------------------------------------------------------------
def calcular_mm1():
    try:
        # Obtener los valores ingresados por el usuario desde las cajas de texto
        lam = float(entry_lam.get())  # Tasa de llegada λ
        mu = float(entry_mu.get())   # Tasa de servicio μ

        # Validar que los valores sean positivos
        if lam <= 0 or mu <= 0:
            messagebox.showerror("Error", "Los valores de λ y μ deben ser positivos.")
            return
        
        # Validar estabilidad del sistema
        if lam >= mu:
            messagebox.showerror("Error", "Debe cumplirse λ < μ para que el sistema sea estable.")
            return

        # -----------------------------------------------------------
        # CÁLCULOS DEL MODELO M/M/1
        # -----------------------------------------------------------
        rho = lam / mu                       # Utilización del sistema
        L = rho / (1 - rho)                  # Número promedio de clientes en el sistema
        Lq = (rho**2) / (1 - rho)            # Número promedio en la cola
        W = 1 / (mu - lam)                   # Tiempo promedio en el sistema
        Wq = rho / (mu - lam)                # Tiempo promedio en la cola

        # Conversión de tiempos a segundos para mejor interpretación
        W_seg = W * 60
        Wq_seg = Wq * 60

        # -----------------------------------------------------------
        # TEXTO DE RESULTADOS CON EXPLICACIÓN (OPCIÓN C)
        # -----------------------------------------------------------
        resultado_texto = (
            f"RESULTADOS DEL MODELO M/M/1\n"
            f"-----------------------------------------\n"
            f"λ (Tasa de llegada): {lam} clientes/min\n"
            f"μ (Tasa de servicio): {mu} clientes/min\n\n"

            f"ρ (Intensidad del tráfico): {rho:.2f}\n"
            f"→ Indica que el servidor está ocupado el {rho*100:.1f}% del tiempo.\n\n"

            f"L (Clientes en el sistema): {L:.2f}\n"
            f"→ En promedio hay {L:.2f} clientes entre cola y servicio.\n\n"

            f"Lq (Clientes en la cola): {Lq:.2f}\n"
            f"→ En promedio {Lq:.2f} clientes esperan su turno.\n\n"

            f"W (Tiempo total en el sistema): {W:.2f} min ({W_seg:.0f} seg)\n"
            f"→ Tiempo desde que el cliente llega hasta que se retira.\n\n"

            f"Wq (Tiempo de espera en la cola): {Wq:.2f} min ({Wq_seg:.0f} seg)\n"
            f"→ Tiempo que el cliente espera antes de ser atendido.\n\n"
        )

        # -----------------------------------------------------------
        # AGREGAR ANÁLISIS Y RECOMENDACIONES
        # -----------------------------------------------------------
        analisis = generar_analisis(rho, W, Wq, L, Lq)

        # Texto final mostrado al usuario
        texto_final = resultado_texto + "\n" + analisis

        # Mostrar resultados dentro del cuadro de texto
        text_resultados.config(state="normal")
        text_resultados.delete(1.0, tk.END)
        text_resultados.insert(tk.END, texto_final)
        text_resultados.config(state="disabled")

    except ValueError:
        messagebox.showerror("Error", "Debe ingresar números válidos en los campos.")

# ---------------------------------------------------------------
#   FUNCIÓN PARA LIMPIAR CAMPOS Y RESULTADOS
# ---------------------------------------------------------------
def limpiar_campos():
    entry_lam.delete(0, tk.END)
    entry_mu.delete(0, tk.END)
    text_resultados.config(state="normal")
    text_resultados.delete(1.0, tk.END)
    text_resultados.config(state="disabled")
    entry_lam.focus()

# ---------------------------------------------------------------
#   INTERFAZ GRÁFICA CON TKINTER
# ---------------------------------------------------------------
ventana = tk.Tk()
ventana.title("Simulador Modelo M/M/1 - Teoría de Colas")
ventana.geometry("620x750")
ventana.resizable(False, False)

titulo = tk.Label(ventana, text="Simulador Modelo M/M/1", font=("Arial", 20, "bold"))
titulo.pack(pady=15)

lbl_lam = tk.Label(ventana, text="Tasa de Llegada (λ):", font=("Arial", 13))
lbl_lam.pack()
entry_lam = tk.Entry(ventana, font=("Arial", 12), width=25)
entry_lam.pack(pady=5)
lbl_mu = tk.Label(ventana, text="Tasa de Servicio (μ):", font=("Arial", 13))
lbl_mu.pack()
entry_mu = tk.Entry(ventana, font=("Arial", 12), width=25)
entry_mu.pack(pady=5)

btn_calcular = tk.Button(
    ventana, text="Calcular", font=("Arial", 12),
    bg="#5cb85c", fg="white", width=20,
    command=calcular_mm1
)
btn_calcular.pack(pady=10)

btn_limpiar = tk.Button(
    ventana, text="Limpiar Información", font=("Arial", 12),
    bg="#f0ad4e", width=20,
    command=limpiar_campos
)
btn_limpiar.pack(pady=5)

lbl_res = tk.Label(ventana, text="Resultados:", font=("Arial", 15, "bold"))
lbl_res.pack(pady=10)

text_resultados = tk.Text(ventana, height=25, width=70, font=("Arial", 11))
text_resultados.pack()
text_resultados.config(state="disabled")

ventana.mainloop()
