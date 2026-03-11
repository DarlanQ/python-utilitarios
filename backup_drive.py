import subprocess
import datetime
import os

# --- CONFIGURAÇÕES GLOBAIS (Fácil de mudar) ---
PASTA_LOCAL = "/home/darlan/Projetos"
REMOTO = "Google One do Darlan:Backup_Projetos"
LOG_FILE = os.path.expanduser("~/backup_log.txt")

# Lista de exclusão (Fica fácil de ler e editar aqui no início)
REGRAS_EXCLUSAO = [
    "--exclude", "node_modules/**",
    "--exclude", "__pycache__/**",
    "--exclude", ".venv/**",
    "--exclude", ".git/**",
    "--exclude", "*.log",      # Exclui arquivos de log pesados
    "--exclude", ".DS_Store"   # Lixo de sistema (se houver)
]

def realizar_backup():
    data_hora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{data_hora}] Iniciando sincronização limpa...")

    # Montamos o comando base
    comando_base = ["rclone", "sync", PASTA_LOCAL, REMOTO, "--progress"]

    # Concatenamos a lista base com as regras de exclusão
    comando_final = comando_base + REGRAS_EXCLUSAO

    try:
        # Executamos o comando completo
        subprocess.run(comando_final, check=True)

        with open(LOG_FILE, "a") as log:
            log.write(f"[{data_hora}] SUCESSO: Sincronização concluída.\n")
        print("\n✅ Backup finalizado com sucesso!")

    except subprocess.CalledProcessError as e:
        with open(LOG_FILE, "a") as log:
            log.write(f"[{data_hora}] ERRO: {e}\n")
        print("\n❌ Falha no backup. Verifique o log.")

if __name__ == "__main__":
    realizar_backup()
