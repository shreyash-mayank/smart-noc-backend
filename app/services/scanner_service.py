from scapy.all import ARP, Ether, srp


def scan_network(network="192.168.1.0/24"):
    arp = ARP(pdst=network)

    ethernet = Ether(dst="ff:ff:ff:ff:ff:ff")

    packet = ethernet / arp

    result = srp(packet, timeout=2, verbose=False)[0]

    devices = []

    for sent, received in result:
        devices.append({
            "ip": received.psrc,
            "mac": received.hwsrc
        })

    return devices