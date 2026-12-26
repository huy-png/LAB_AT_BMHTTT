from datetime import datetime
from pathlib import Path
import time
import psutil

for i in range(1, 4):
    cpu = psutil.cpu_percent(1)
    text = f"CPU {cpu}%  RAM {psutil.virtual_memory().percent}%"
    text += f"  Disk {psutil.disk_usage(Path(__file__).anchor).percent}%"
    print(f"Local {i}  {datetime.now():%H:%M:%S}  {text}", flush=True)
    if i < 3:
        time.sleep(60)
