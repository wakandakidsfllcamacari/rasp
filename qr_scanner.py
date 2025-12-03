from picamera2 import Picamera2
from pyzbar.pyzbar import decode
from PIL import Image
import time
import sys

# --- 1. Inicializa Ambas as Câmeras ---

# Inicializa a Câmera 0
try:
    picam0 = Picamera2(0) # Tenta abrir a câmera de índice 0
    config0 = picam0.create_preview_configuration(main={"size": (640, 480)})
    picam0.configure(config0)
    picam0.start()
    print("✅ Câmera 0 iniciada.")
except Exception as e:
    print(f"❌ Erro ao iniciar Câmera 0: {e}")
    sys.exit()

# Inicializa a Câmera 1
try:
    picam1 = Picamera2(1) # Tenta abrir a câmera de índice 1
    config1 = picam1.create_preview_configuration(main={"size": (640, 480)})
    picam1.configure(config1)
    picam1.start()
    print("✅ Câmera 1 iniciada.")
except Exception as e:
    print(f"❌ Erro ao iniciar Câmera 1: {e}")
    # Se a Câmera 1 falhar, podemos continuar com a Câmera 0, mas para este teste, saímos:
    picam0.stop()
    sys.exit()

time.sleep(1) # Tempo para ambas as câmeras estabilizarem
print("Aponte o QR Code para qualquer uma das lentes. Pressione Ctrl+C para sair.")

# --- 2. Loop de Captura e Decodificação ---

def scan_and_decode(camera_obj, camera_id):
    """Função para capturar e decodificar em uma câmera específica."""
    im_array = camera_obj.capture_array()
    im_pil = Image.fromarray(im_array)
    decoded_objects = decode(im_pil)

    if decoded_objects:
        for obj in decoded_objects:
            data = obj.data.decode('utf-8')
            print("-" * 30)
            print(f"✅ QR Code Encontrado na Câmera {camera_id}!")
            print(f"Dados: {data}")
            print("-" * 30)
            return True # Retorna True se encontrou o código
    return False # Retorna False se não encontrou

# --- 3. Execução Principal ---
while True:
    try:
        qr_found = False
        
        # Tenta escanear na Câmera 0
        if scan_and_decode(picam0, 0):
            qr_found = True
        
        # Tenta escanear na Câmera 1
        if not qr_found and scan_and_decode(picam1, 1):
            qr_found = True
        
        # Pequena pausa para evitar sobrecarga
        time.sleep(0.1) 

    except KeyboardInterrupt:
        print("\nPrograma encerrado pelo usuário.")
        break
    except Exception as e:
        print(f"Ocorreu um erro geral: {e}")
        break

# --- 4. Limpeza ---
picam0.stop()
picam1.stop()
print("Ambas as câmeras paradas.")
