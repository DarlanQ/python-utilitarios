import shutil
import time
from pathlib import Path

# Configuração de caminhos
DOWNLOADS_DIR = Path.home() / "Downloads"
BACKUP_BASE_DIR = Path.home() / "Documents/Backups_Web"

# Dicionário de mapeamento (Chave no nome do arquivo -> Nome da pasta)
SITES = {
    "artes": "artes-marciais",
    "dqlifestyle": "dqlifestyle",
    "natural": "naturologia"
}

def organizar_e_limpar():
    # 1. Garante que as pastas existam
    for pasta in SITES.values():
        (BACKUP_BASE_DIR / pasta).mkdir(parents=True, exist_ok=True)

    print("--- 🚀 Iniciando Organização de Backups ---")

    # 2. Move os novos arquivos da pasta Downloads
    for arquivo in DOWNLOADS_DIR.glob("backup*.zip*"):
        nome_arquivo = arquivo.name.lower()
        for chave, pasta_destino in SITES.items():
            if chave in nome_arquivo:
                destino = BACKUP_BASE_DIR / pasta_destino / arquivo.name
                print(f"📦 Movendo: {arquivo.name} para {pasta_destino}")
                shutil.move(str(arquivo), str(destino))
                break

    # 3. Limpa arquivos mais velhos que 90 dias nas pastas de destino
    print("\n--- 🧹 Iniciando Limpeza de Arquivos Antigos (90+ dias) ---")
    agora = time.time()
    limite_segundos = 90 * 24 * 3600  # 90 dias em segundos

    for pasta in SITES.values():
        caminho_pasta = BACKUP_BASE_DIR / pasta
        for arquivo_velho in caminho_pasta.glob("*.*"):
            # Verifica a data de modificação do arquivo
            mtime = arquivo_velho.stat().st_mtime
            if agora - mtime > limite_segundos:
                print(f"🗑️ Removendo backup antigo: {arquivo_velho.name}")
                arquivo_velho.unlink() # Deleta o arquivo

    print("\n--- ✅ Tudo limpo e organizado, Darlan! ---")

if __name__ == "__main__":
    organizar_e_limpar()


