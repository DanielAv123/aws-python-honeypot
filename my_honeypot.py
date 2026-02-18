import socket

# Configurações
IP = "0.0.0.0"  # Escutar em todas as interfaces de rede
PORTA = 80      # Porta que queremos fingir que é um site

# Criar o "Ouvido" (Socket)
# socket.AF_INET = Usar IPv4
# socket.SOCK_STREAM = Usar protocolo TCP
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((IP, PORTA))
server.listen(5)

print(f"--- HONEYPOT ATIVO NA PORTA {PORTA} ---")

while True:
    # Aceitar a ligação de alguém
    client, addr = server.accept()
    print(f"[!] INTRUSÃO DETETADA! Origem: {addr[0]}")

    # Enviar uma mensagem falsa para o atacante
    client.send(b"HTTP/1.1 200 OK\n\nBem-vindo ao Servidor Seguro. Acesso Negado.")

    # Fechar a ligação
    client.close()