from pathlib import Path
from scapy.all import IP, ICMP, Raw, rdpcap, wrpcap

path = Path(__file__).with_name("icmp_original.pcap")
if path.exists():
    packet = rdpcap(str(path))[0][IP]
    print("Source:", path.name)
else:
    packet = IP(bytes(IP(src="127.0.0.1", dst="127.0.0.1") / ICMP() / Raw(b"LAB6")))
    print("Source: offline LAB6")
modified = packet.copy()
modified[ICMP].remove_payload()
modified = modified / Raw(b"LAB6_MODIFIED")
del modified.len, modified.chksum, modified[ICMP].chksum
modified = IP(bytes(modified))
for label, p in [("Before", packet), ("After", modified)]:
    print(label, bytes(p[ICMP].payload))
    print(f"IP len={p.len}  IP checksum={p.chksum:#06x}  ICMP checksum={p[ICMP].chksum:#06x}")
out = path.with_name("icmp_modified.pcap")
wrpcap(str(out), modified)
print(out.name, "readback:", bytes(rdpcap(str(out))[0]) == bytes(modified))
modified.show()
