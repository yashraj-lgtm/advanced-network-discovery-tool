import socket


COMMON_PORTS = {

    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "RPC",
    139: "NETBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP"
}


def scan_ports(ip):

    open_ports = []

    for port, service in COMMON_PORTS.items():

        try:

            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

            sock.settimeout(0.5)

            result = sock.connect_ex((ip, port))

            if result == 0:

                open_ports.append({
                    "Port": port,
                    "Service": service
                })

            sock.close()

        except:
            pass

    return open_ports