import os 
import shutil

caminho = r"seu-caminho-aqui"
arquivos = os.listdir(caminho)

for arquivo in arquivos:
    caminho_completo_original = os.path.join(caminho, arquivo)

    if os.path.isfile(caminho_completo_original):
        nome_arquivo, extensao = os.path.splitext(arquivo)
     
        pasta_destino_nome = None

        if extensao.lower() in ['.jpg', '.jpeg', '.png', '.gif', '.bmp']:
            pasta_destino_nome = 'Imagens'
          
        elif extensao.lower() in ['.mp4', '.avi', '.mov', '.mkv']:
            pasta_destino_nome = 'Videos'

        elif extensao.lower() in ['.mp3', '.wav', '.flac']:
            pasta_destino_nome = 'Musicas'

        elif extensao.lower() in ['.pdf', '.docx', '.txt', '.xlsx']:
            pasta_destino_nome = 'Documentos'

        if pasta_destino_nome:
            pasta_final = os.path.join(caminho, pasta_destino_nome)
            if not os.path.exists(pasta_final):
                os.makedirs(pasta_final)

        shutil.move(caminho_completo_original, os.path.join(pasta_final, arquivo))