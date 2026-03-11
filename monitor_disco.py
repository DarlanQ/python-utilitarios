import shutil
import subprocess
import os

# Configurações
CAMINHO = "/mnt/hdrede"  # O seu HD de 1 TB
LIMITE_GB = 150          # Limite de segurança

def enviar_notificacao(mensagem):
    """Envia uma notificação visual para o ambiente GNOME do Pop!_OS."""
    try:
        subprocess.run([
            "notify-send", 
            "-u", "critical", 
            "-i", "drive-harddisk", 
            "Alerta de Espaço em Disco", 
            mensagem
        ])
    except FileNotFoundError:
        print("Erro: notify-send não encontrado. Está num ambiente Linux?")

def verificar_espaco():
    # Obtém estatísticas do disco (total, usado, livre) em bytes
    total, usado, livre = shutil.disk_usage(CAMINHO)
    
    # Converte bytes para Gigabytes
    livre_gb = livre / (2**30)
    
    print(f"Espaço livre em {CAMINHO}: {livre_gb:.2f} GB")

    if livre_gb < LIMITE_GB:
        msg = f"Atenção! O HD de 1 TB tem apenas {livre_gb:.2f} GB disponíveis."
        enviar_notificacao(msg)

if __name__ == "__main__":
    verificar_espaco()
    
