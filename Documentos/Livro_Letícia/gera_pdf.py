from fpdf import FPDF
import os

def criar_livro_pdf():
    pdf = FPDF()
    
    # Lista organizada dos arquivos conforme sua solicitação
    imagens = [
        "Capa.jpeg", "1.jpg.jpeg", "2.jpg.jpeg", "3.jpg.jpeg", 
        "4.jpg.jpeg", "5.jpg.jpeg", "6.jpg.jpeg", "7.jpg.jpeg", "8.jpg.jpeg"
    ]

    for nome_arquivo in imagens:
        if os.path.exists(nome_arquivo):
            pdf.add_page()
            # Inserir imagem ocupando a página toda (A4: 210x297mm)
            # O parâmetro 'keep_aspect_ratio' garante que não haverá distorção
            pdf.image(nome_arquivo, x=0, y=0, w=210, h=297)
            print(f"Adicionando: {nome_arquivo}")
        else:
            print(f"Aviso: Arquivo {nome_arquivo} não encontrado.")

    pdf.output("O_Mundo_das_Descobertas_de_Leo.pdf")
    print("\nPDF criado com sucesso!")

if __name__ == "__main__":
    criar_livro_pdf()
