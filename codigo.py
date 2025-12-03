import cv2
from pyzbar import pyzbar

# Índice da câmera: 0 para a maioria das webcams USB ou Pi Cameras
CAMERA_INDEX = 2

# Abre a câmera
cap = cv2.VideoCapture(CAMERA_INDEX)

if not cap.isOpened():
    print(f"[ERRO] Não foi possível abrir a câmera no índice {CAMERA_INDEX}. Verifique a conexão.")
    exit()

print("--- Leitor de QR Code Ativado ---")
print("Aponte o QR Code para a câmera.")
print("Pressione a tecla 'q' para sair.")

try:
    while True:
        # 1. Captura do Frame
        ret, frame = cap.read()
        if not ret:
            print("[AVISO] Não foi possível ler o frame da câmera.")
            cv2.waitKey(1)
            continue

        # Opcional: Redimensionar o frame para acelerar o processamento
        # frame = cv2.resize(frame, (640, 480))
        
        # 2. Decodificação do QR Code
        # pyzbar.decode retorna uma lista de objetos Decoded se encontrar algo
        barcodes = pyzbar.decode(frame)

        # 3. Processamento e Impressão
        for barcode in barcodes:
            # Pega o conteúdo do QR Code (codificado em bytes)
            qr_data = barcode.data.decode("utf-8")
            
            # Pega o tipo de código (ex: QRCODE)
            qr_type = barcode.type
            
            # Imprime no terminal
            print(f"[{qr_type}] Código lido: {qr_data}")

            # Opcional: Desenhar um retângulo verde ao redor do QR Code
            (x, y, w, h) = barcode.rect
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, qr_data, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)


        # 4. Exibição do Vídeo
        # Mostra o feed da câmera em uma janela (se você tiver um monitor)
        cv2.imshow('Leitor de QR Code (Pressione Q para Sair)', frame)

        # 5. Condição de Saída
        # Espera por 1ms. Se a tecla 'q' for pressionada, sai do loop.
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    # 6. Limpeza
    print("\n--- Encerrando o sistema. ---")
    cap.release()          # Libera a câmera
    cv2.destroyAllWindows()  # Fecha todas as janelas do OpenCV
