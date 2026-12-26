"""Đối chiếu duy nhất gateway IPv4 mặc định với bảng ARP cục bộ."""
import ipaddress
import subprocess
import sys
from scapy.all import ARP, Ether, conf, srp1

iface, local, gateway = conf.route.route("0.0.0.0")
if not any(ipaddress.ip_address(gateway) in ipaddress.ip_network(net)
           for net in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")):
    raise SystemExit("No private gateway")
print("Gateway", gateway)
reply = None
if "--confirm" in sys.argv and sys.argv[-1] == gateway:
    reply = srp1(Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=gateway),
                 iface=iface, timeout=3, verbose=False)
    if reply and reply.haslayer(ARP) and reply[ARP].op == 2 and reply[ARP].psrc == gateway:
        print("ARP reply", gateway, reply[ARP].hwsrc)
    else:
        print("No ARP reply")
        reply = None
else:
    print("Cache only")
print("arp -a", gateway)
cache = subprocess.check_output(["arp", "-a", gateway, "-N", local], errors="replace")
for line in cache.splitlines():
    fields = line.split()
    if fields and fields[0] == gateway:
        print(line.strip())
        if reply:
            print("MAC match:", fields[1].lower().replace("-", ":") == reply[ARP].hwsrc.lower())
