import qrcode
import os

# --- Configuração do QR Code ---

# 1. O dado que você quer codificar.
# Deve ser exatamente o nome do arquivo que seu script espera!
data_to_encode = '5.mp4' 

# 2. Definições do Arquivo de Saída
# O nome do arquivo de saída será baseado no dado, para facilitar a organização.
output_filename = f'qrcode_{data_to_encode}.png'

# 3. Definições de Estilo (Opcional, mas recomendado para leitura)
# Box size: tamanho de cada "quadradinho"
# Border: espessura da borda branca (mínimo 4)
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

# --- Processo de Geração ---

# Adiciona os dados
qr.add_data(data_to_encode)
qr.make(fit=True)

# Cria a imagem (preto e branco padrão)
# back_color e fill_color controlam as cores
img = qr.make_image(fill_color="black", back_color="white")

# Salva a imagem no diretório atual
img.save(output_filename)

# --- Confirmação ---
print(f"✅ QR Code gerado com sucesso!")
print(f"Arquivo salvo como: {os.path.abspath(output_filename)}")
print(f"Dados contidos: '{data_to_encode}'")
