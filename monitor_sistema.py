import tkinter as tk
from tkinter import ttk
import psutil
import os

class MonitorDojo:
    def __init__(self, root):
        self.root = root
        self.root.title("Dojo Monitor - Pop!_OS")
        self.root.geometry("300x450")
        self.root.attributes("-topmost", True)  # Sempre visível
        self.root.configure(bg='#1a1b26') # Cor escura estilo Pop!_OS

        self.style = ttk.Style()
        self.style.theme_use('clam')

        # Labels
        self.create_label("SISTEMA", ("Arial", 14, "bold"), "#7aa2f7")
        self.cpu_label = self.create_label("CPU: 0%")
        self.temp_label = self.create_label("Temp CPU: 0°C")
        self.ram_label = self.create_label("RAM: 0%")

        self.create_label("\nARMAZENAMENTO", ("Arial", 12, "bold"), "#bb9af7")
        self.ssd_label = self.create_label("SSD (/): Calculando...")
        self.hd_label = self.create_label("HD (hdrede): Calculando...")

        self.update_data()

    def create_label(self, text, font=("Arial", 11), color="#c0caf5"):
        label = tk.Label(self.root, text=text, font=font, fg=color, bg='#1a1b26', anchor="w", padx=20)
        label.pack(fill="x")
        return label

    def get_size(self, bytes):
        for unit in ['', 'K', 'M', 'G', 'T']:
            if bytes < 1024: return f"{bytes:.1f}{unit}B"
            bytes /= 1024

    def update_data(self):
        # CPU e RAM
        cpu_usage = psutil.cpu_percent()
        ram = psutil.virtual_memory()

        # Temperatura (Ajustado para Linux)
        temps = psutil.sensors_temperatures()
        cpu_temp = 0
        if 'coretemp' in temps:
            cpu_temp = temps['coretemp'][0].current

        # Discos
        ssd = psutil.disk_usage('/')
        # Ajustado para o seu novo ponto de montagem
        hd_path = os.path.expanduser("~/hdrede")
        try:
            hd = psutil.disk_usage(hd_path)
            hd_text = f"HD: {self.get_size(hd.free)} livres ({hd.percent}%)"
        except:
            hd_text = "HD: Não montado"

        # Atualizar Labels
        self.cpu_label.config(text=f"CPU: {cpu_usage}%")
        self.temp_label.config(text=f"Temp CPU: {cpu_temp}°C")
        self.ram_label.config(text=f"RAM: {ram.percent}% ({self.get_size(ram.used)})")
        self.ssd_label.config(text=f"SSD: {self.get_size(ssd.free)} livres ({ssd.percent}%)")
        self.hd_label.config(text=hd_text)

        self.root.after(2000, self.update_data) # Atualiza a cada 2 segundos

if __name__ == "__main__":
    root = tk.Tk()
    app = MonitorDojo(root)
    root.mainloop()
