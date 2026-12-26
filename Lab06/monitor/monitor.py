import time
from datetime import datetime
from pathlib import Path
import psutil

LOG = Path(__file__).with_name("system_monitor.log")
with LOG.open("w", encoding="utf8") as log:
    for i in range(1, 4):
        cpu = psutil.cpu_percent(1)
        net = psutil.net_io_counters()
        processes = sorted(psutil.process_iter(["name", "memory_percent"]),
                           key=lambda p: p.info["memory_percent"] or 0, reverse=True)
        names = [p.info["name"] or "?" for p in processes[:5]]
        line = (f"Sample {i}  {datetime.now():%Y-%m-%d %H:%M:%S}  CPU {cpu}%  "
                f"Memory {psutil.virtual_memory().percent}%  Disk {psutil.disk_usage(LOG.anchor).percent}%"
                f"\nNetwork TX/RX (bytes): {net.bytes_sent} / {net.bytes_recv}"
                f"\nTop 5 RAM: {', '.join(names)}")
        print(line, flush=True)
        print(line, file=log, flush=True)
        if i < 3:
            time.sleep(10)
print("Saved:", LOG.name)
