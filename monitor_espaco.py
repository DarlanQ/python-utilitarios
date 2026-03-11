import subprocess
import json
import os

# Configurações
REMOTO = "Google One do Darlan:"
LIMITE_ALERTA_PERCENTUAL = 10  # Alerta quando restar menos de 10%

def enviar_notificacao(mensagem, urgencia="normal"):
    """Envia uma notificação visual para o GNOME/Debian"""
    try:
        subprocess.run([
            "notify-send",
            "-u", urgencia,
            "Monitor de Armazenamento",
            mensagem
        ])
    except FileNotFoundError:
        print(f"Alerta: {mensagem}")

def checar_espaco():
    try:
        # Usamos --json para facilitar o parsing via Python
        resultado = subprocess.run(
            ["rclone", "about", REMOTO, "--json"],
            capture_output=True, text=True, check=True
        )
        dados = json.loads(resultado.stdout)

        total = dados.get("total", 0)
        livre = dados.get("free", 0)

        if total > 0:
            percentual_livre = (livre / total) * 100
            livre_gb = livre / (1024**3)  # Converte bytes para GB

            print(f"Espaço livre: {percentual_livre:.2f}% ({livre_gb:.2f} GB)")

            if percentual_livre < LIMITE_ALERTA_PERCENTUAL:
                msg = f"Atenção! Restam apenas {percentual_livre:.1f}% ({livre_gb:.1f} GB) no Google One."
                enviar_notificacao(msg, "critical")
            else:
                # Opcional: Notificação de status ok
                # enviar_notificacao(f"Espaço em dia: {percentual_livre:.1f}% livres.")
                pass

    except Exception as e:
        print(f"Erro ao monitorar: {e}")

if __name__ == "__main__":
    checar_espaco()
