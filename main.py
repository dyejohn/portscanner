
import socket
import subprocess

def is_host_online(ip):
    # Use '-n 1' for Windows, '-c 1' for Unix
    result = subprocess.run(['ping', '-n', '1', '-w', '500', ip],
                            stdout=subprocess.DEVNULL)
    return result.returncode == 0

def scan_local_network(ports=None, timeout=0.5):
    if ports is None:
        ports = [
            21,  # FTP
            22,  # SSH
            23,  # Telnet
            25,  # SMTP
            53,  # DNS
            80,  # HTTP
            110,  # POP3
            139,  # NetBIOS
            143,  # IMAP
            443,  # HTTPS
            445,  # SMB
            3389,  # RDP
            8080  # HTTP-alt
        ]
    for i in range(1, 255):
        ip = f"192.168.1.{i}"
        if is_host_online(ip):
            print(f"{ip} is online. Scanning ports...")
            for port in ports:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.settimeout(timeout)
                    try:
                        s.connect((ip, port))
                        print(f"Port {port} open on {ip}")
                    except (socket.timeout, ConnectionRefusedError, OSError):
                        pass

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    scan_local_network()

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
