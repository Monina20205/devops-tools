def hacer_ping(ip):
    if ip.startswith("192"):
        return True
    else:
        return False
lista_ips = ["192.168.1.1", "10.0.0.5", "192.168.1.50", "8.8.8.8"]

for ip in lista_ips:
    if hacer_ping(ip) is True:
        print(f"{ip} responde")
    else:
        print(f"{ip} time out")