# Lab 06 • huy1111

Mở PowerShell trong thư mục chứa requirements.txt. Nếu mới giải nén, chạy

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m pip check
    $py = ".\.venv\Scripts\python.exe"

Trong thư mục dự án gốc Lab06, môi trường đã cài ở cấp trên. Dùng lệnh sau trong mỗi cửa sổ PowerShell

    $py = "..\.venv\Scripts\python.exe"

Cần Python 3.12 và Npcap cho các bài bắt gói.

    & $py hello.py
    & $py python_co_ban.py
    & $py python_co_ban.py /
    & $py kiem_tra_moi_truong.py

Chạy lần lượt từng server, mở http://127.0.0.1:8080/ và dừng bằng Ctrl+C trước khi đổi server. Từ bậc 2, thử /admin và /missing.

    & $py webserver/webserver_b1.py
    & $py webserver/webserver.py
    & $py webserver/webserver-html.py

Tại terminal thứ hai, đọc bảng ARP của gateway. Để gửi một yêu cầu ARP, chỉ khi có quyền quản lý mạng riêng, thêm --confirm và địa chỉ IPv4 gateway vừa xác nhận vào cuối lệnh đầu. Khi bắt TCP, đợi Listening rồi mở /admin. Chạy hai lệnh kiểm tra cổng khi đang bật server HTML và sau khi tắt.

    & $py netscanner/network_scanner.py
    & $py netcapture/network_capture.py
    & $py portscanner/port_scanner.py
    & $py mo_rong/port_gui.py

Sao lưu PCAP và log trước khi chạy lại. Trong lúc icmp_listen.py chờ, chạy ping -n 3 127.0.0.1 ở terminal khác. Chương trình sửa gói chỉ ghi tệp cục bộ.

    & $py icmp/icmp_listen.py
    & $py icmp/icmp_change.py
    & $py monitor/monitor.py
    & $py monitor/monitor-bot-offline.py
    & $py monitor/monitor-bot-disk.py

Chọn nhánh Local, không cần token. Bản mã được tạo với trợ giúp của AI. Tài liệu lớp yêu cầu tự gõ mã và dùng minh chứng của sinh viên. Hãy dùng bản này để thực hành và đối chiếu.
