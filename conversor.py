import fitz  # PyMuPDF
import pypandoc
import os

# --- Verifica/Baixa o Pandoc ---
try:
    pypandoc.get_pandoc_version()
except OSError:
    print("Baixando binário do Pandoc...")
    from pypandoc.pandoc_download import download_pandoc
    download_pandoc()

def converter_pdf_para_epub_ponte(caminho_pdf, caminho_epub):
    # Verifica se o arquivo existe no caminho especificado
    if not os.path.exists(caminho_pdf):
        print(f"ERRO CRÍTICO: Não encontrei o arquivo neste caminho:\n{caminho_pdf}")
        return

    print(f"1. Lendo: {os.path.basename(caminho_pdf)}...")
    
    try:
        doc = fitz.open(caminho_pdf)
        conteudo_html = ""
        
        # Extrai o texto como HTML para manter negritos e estrutura básica
        for pagina in doc:
            conteudo_html += pagina.get_text("html")
            # Adiciona uma quebra visual entre páginas
            conteudo_html += "<div style='page-break-after: always;'></div>"
            
        print("2. Enviando para o Pandoc gerar o Epub...")
        
        # Converte o HTML extraído para Epub
        pypandoc.convert_text(
            conteudo_html,
            'epub',
            format='html',
            outputfile=caminho_epub,
            extra_args=['--metadata', f'title={os.path.basename(caminho_pdf)}']
        )
        
        print(f"SUCESSO! Arquivo salvo em:\n{caminho_epub}")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

# --- SEUS CAMINHOS ---
caminho_pdf = r"C:\Users\mathe\OneDrive\Área de Trabalho\Livros_de_Programacao\Entendendo_Algoritmos.pdf"
caminho_epub = r"C:\Users\mathe\OneDrive\Área de Trabalho\Livros_de_Programacao\Entendendo_Algoritmos.epub"

# Chama a função NOVA (ponte)
converter_pdf_para_epub_ponte(caminho_pdf, caminho_epub)