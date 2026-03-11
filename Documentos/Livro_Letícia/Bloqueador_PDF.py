from pypdf import PdfReader, PdfWriter

def proteger_pdf_para_impressao(input_pdf, output_pdf, senha_mestra):
    reader = PdfReader(input_pdf)
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    # Valor 2052 permite: 
    # 4 (Impressão básica) + 2048 (Impressão em alta resolução)
    # Bloqueia: Edição, cópia de texto e modificações.
    permissao_impressao = 2052

    writer.encrypt(
        user_password="", 
        owner_password=senha_mestra,
        permissions_flag=permissao_impressao
    )

    with open(output_pdf, "wb") as f:
        writer.write(f)
    
    print(f"\n[OK] Livro da Letícia protegido!")
    print(f"Destino: {output_pdf}")

if __name__ == "__main__":
    proteger_pdf_para_impressao(
        "O_Mundo_das_Descobertas_de_Leo.pdf", 
        "Leo_Final_Para_Impressao.pdf", 
        "lm1066"
    )
