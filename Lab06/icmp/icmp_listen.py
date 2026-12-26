from pathlib import Path
from scapy.all import ICMP, IP, conf, sniff, wrpcap

original = Path(__file__).with_name("icmp_original.pcap")
original.unlink(missing_ok=True)


def show(pkt):
    ic = pkt[ICMP]
    print(f"{pkt[IP].src} -> {pkt[IP].dst}  Type {ic.type}  ID {ic.id}  Seq {ic.seq}", flush=True)
    if ic.type == 8 and not original.exists():
        wrpcap(str(original), pkt[IP])
        print("Saved", original.name)


sniff(iface=conf.loopback_name, filter="icmp and src host 127.0.0.1 and dst host 127.0.0.1",
      started_callback=lambda: print("Waiting for local ping", flush=True),
      prn=show, count=6, timeout=30, store=False)
