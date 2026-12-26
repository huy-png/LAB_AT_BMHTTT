import tkinter as tk
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "portscanner"))
from port_scanner import check, PORT

root = tk.Tk()
root.title("huy1111 | Lab 06")
result = tk.StringVar()


def refresh():
    result.set(f"127.0.0.1:{PORT}    {check(PORT)}")


tk.Label(root, textvariable=result, font=("Consolas", 17), padx=32, pady=26).pack()
tk.Button(root, text="Kiểm tra lại", command=refresh).pack(pady=16)
root.after(50, refresh)
root.mainloop()
