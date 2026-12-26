from scapy.all import IP, TCP, conf, sniff
import os

port = int(os.getenv("LAB6_PORT", "8080"))


def show(pkt):
    tcp = pkt[TCP]
    print(f"{pkt[IP].src}:{tcp.sport} -> {pkt[IP].dst}:{tcp.dport}  Flags {tcp.flags!s:3}  Len {len(pkt)}", flush=True)


sniff(iface=conf.loopback_name, filter=f"tcp and src host 127.0.0.1 and dst host 127.0.0.1 and port {port}",
      started_callback=lambda: print("Listening on loopback", port, flush=True),
      store=False, count=20, timeout=30, prn=show)
