import sys

def page(path):
    pages = {"/": "Day la trang chu", "/admin": "Day la trang quan tri"}
    return pages.get(path, "404")

duong_dan = sys.argv[1] if len(sys.argv) > 1 else "/admin"
print(duong_dan, page(duong_dan))
for value in ["80", "443", "8080", "abc"]:
    try:
        port = int(value)
        if 0 < port < 65536:
            print("Port", port)
    except ValueError:
        print("Invalid port:", value)
