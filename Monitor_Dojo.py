import tkinter as tk
from tkinter import ttk
import psutil
import os
import sys

# --- LÓGICA DE CONTROLE DE INSTÂNCIA ---
def check_and_toggle():
    current_pid = os.getpid()
    script_name = os.path.basename(__file__)
    
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            # Verifica se existe outro processo rodando este mesmo script
            if proc.info['pid'] != current_pid:
                cmdline = proc.info['cmdline']
                if cmdline and script_name in cmdline[-1]:
                    proc.terminate() # Se achar, "nocauteia" o processo antigo e sai
                    sys.exit()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

# Executa a checagem antes de iniciar a interface
check_and_toggle()

class MonitorDojo:
    def __init__(self, root):
        self.root = root
        self.root.title("Dojo Monitor")
        
        # Remove bordas para não empurrar seus ícones no GNOME
        self.root.overrideredirect(True) 
        
        # Posicionamento no canto superior direito
        # (Ajuste o 1600 se sua tela for menor ou maior)
        self.root.geometry("300x420+1600+60") 
        
        self.root.attributes("-topmost", True)
        self.root.configure(bg='#1e2326') 

        # Títulos e Estilo
        self.create_label("SISTEMA - IMBÉ/RS", ("Arial", 12, "bold"), "#a7c080")
        
        self.cpu_label = self.create_label("CPU: 0%")
        self.temp_label = self.create_label("Temp: 0°C")
        self.ram_label = self.create_label("RAM: 0%")
        
        self.create_label("-" * 30, color="#475258")
        
        self.ssd_label = self.create_label("SSD: ...")
        self.hd_label = self.create_label("HD: ...")

        self.create_label("\n[ Super+C para fechar ]", ("Arial", 8, "italic"), "#7fbbb3")

        self.update_data()

    def create_label(self, text, font=("Arial", 10), color="#d3c6aa"):
        label = tk.Label(self.root, text=text, font=font, fg=color, bg='#1e2326', anchor="w", padx=15)
        label.pack(fill="x", pady=2)
        return label

    def get_size(self, bytes):
        for unit in ['', 'K', 'M', 'G', 'T']:
            if bytes < 1024: return f"{bytes:.1f}{unit}B"
            bytes /= 1024

    def update_data(self):
        try:
            cpu_usage = psutil.cpu_percent()
            ram = psutil.virtual_memory()
            temps = psutil.sensors_temperatures()
            
            cpu_temp = 0
            for name in ['coretemp', 'k10temp', 'cpu_thermal', 'acpitz']:
                if name in temps:
                    cpu_temp = temps[name][0].current
                    break

            ssd = psutil.disk_usage('/')
            hd_path = os.path.expanduser("~/hdrede")
            
            self.cpu_label.config(text=f"CPU: {cpu_usage}%")
            self.temp_label.config(text=f"Temp CPU: {cpu_temp}°C")
            self.ram_label.config(text=f"RAM: {ram.percent}% ({self.get_size(ram.used)})")
            self.ssd_label.config(text=f"SSD (/): {self.get_size(ssd.free)} livres")
            
            try:
                hd = psutil.disk_usage(hd_path)
                self.hd_label.config(text=f"HD (Rede): {self.get_size(hd.free)} livres")
            except:
                self.hd_label.config(text="HD: Desconectado")

        except Exception as e:
            pass

        self.root.after(2000, self.update_data)

if __name__ == "__main__":
    root = tk.Tk()
    app = MonitorDojo(root)
    root.mainloop()
    
    
    
