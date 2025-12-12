from ipaddress import *

net = ip_network("ip/mask", 0)

net[0]  # Вытащить адрес сети
net[-1]  # Широк

net.num_addresses  # кол-во адресов
net.network_address  # адрес сети
net.netmask  # маска

net.hosts()  # без сети и широк

for s in range(0, 33):
    net = ip_network("ip/" + str(s), 0)  # перебор масок
    # net = ip_network(f"ip/{s}", 0)  # перебор масок

for s in range(0, 256):
    net = ip_network("16." + str(s) + ".40.231/mask", 0)  # перебор ip
    # net = ip_network(f"16.{s}.40.231/mask", 0)  # перебор ip

ip2 = bin(int(ip))[2:].zfill(32)  # перевод ip в двоичку

ip = ip_address("ip")  # первращает строку в ip

for ip in net:
    if ip == ip_address("16.214.40.231"):  # сравниваем ip