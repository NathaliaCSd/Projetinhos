# um escaner de portas permite verificar quais portas de um host estao abertas, fechadas ou filtradas

import socket
import errno

def scan_ports(host, start_port, end_port):
    print(f"Escaneando portas em {host}...")
    
    #verifica se o endereco eh ipv4 ou ipv6
    try: 
        addr_info = socket.getaddrinfo(host, None)
        family = addr_info[0][0]
    except socket.gaierror as e:
        print(f"Erro ao resolver o endereco host {host}: {e}")
        return
    
    #itera sobre o intervalo de portas dado pelo usuario
    for port in range(start_port, end_port + 1):
        #cria um socket TCP/IP
        sock = socket.socket(family, socket.SOCK_STREAM)
        sock.settimeout(1) #define tempo limite para a conexao
        
        #tenta se conectar a porta 
        try:
            result = sock.connect_ex((host, port))
            
            if result == 0:
                print(f"Porta {port} esta aberta")
            elif result == errno.ECONNREFUSED:
                print(f"Porta {port} esta fechada")
            else:
                print(f"Porta {port} esta filtrada ou erro")
        except Exception as e:
            print(f"Erro ao escanear a porta {port}: {e}")
        finally:
            sock.close()
        
        
if __name__ == "__main__":
    target_host = input("Endereco IP do alvo: ")
    start_port = int(input("Porta inicial: "))
    end_port = int(input("Porta final: "))
    
    scan_ports(target_host, start_port, end_port)