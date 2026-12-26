import sys
from importlib.metadata import version
from pathlib import Path
from scapy.all import conf

print(sys.version.split()[0], Path(sys.executable).relative_to(Path(sys.prefix).parent))
for package in ("scapy", "requests", "psutil", "python-telegram-bot"):
    print(package, version(package))
print("Npcap", Path("C:/Windows/System32/Npcap").is_dir(), "pcap", conf.use_pcap)
print("Loopback", conf.loopback_name)
