# Lab 1 — Mã hóa đối xứng cổ điển

Lab 1 hướng dẫn xây dựng ứng dụng Java Swing để mã hóa, giải mã và khảo sát điểm yếu của các mật mã cổ điển. Giao diện được thiết kế bằng NetBeans GUI Builder, dự án được build bằng Maven và phần nâng cao dùng SQL Server để lưu lịch sử thao tác.

Hướng dẫn từng bước và mã mẫu nằm trong [LAB1_HuongDan.docx](../LAB1_HuongDan.docx).

## Phạm vi dự án

- **Bài 1.1–1.6** triển khai Caesar, Vigenère, Rail Fence, Playfair, hoán vị cột (Transposition) và Autokey. Mỗi thuật toán có form riêng để mã hóa, giải mã, mở và lưu tệp văn bản.
- **Nâng cao 01** dùng `frm_TongHop` để chọn và chạy cả sáu thuật toán. `frm_KetNoiSQL` kiểm tra kết nối cơ sở dữ liệu, còn `frm_LichSu` hiển thị các thao tác đã lưu.
- **Nâng cao 02** dùng `frm_TanCong` để thử 26 khóa Caesar, thống kê tần suất chữ cái và suy ra chuỗi khóa Vigenère từ một cặp bản rõ và bản mã.
- **Menu chính** `frm_Menu` mở từng form và là điểm khởi chạy của ứng dụng.

## Môi trường

| Công cụ | Yêu cầu |
| --- | --- |
| JDK | Bản 17 hoặc 21. Maven biên dịch với `release=17`. |
| Apache NetBeans | Bản 20 trở lên, có GUI Builder cho Swing. |
| Maven | Dùng bản tích hợp trong NetBeans. Lần build đầu cần Internet để tải thư viện, gồm `mssql-jdbc` phiên bản `12.8.1.jre11`. |
| SQL Server và SSMS | SQL Server 2022 Express và SQL Server Management Studio cho phần lưu lịch sử. |

## Trình tự thực hiện

1. Tạo project Maven `LAB1_MaHoaCoDien` với package `week_01` và cấu hình `pom.xml` theo Phần 1 của tài liệu.
2. Tạo lớp dùng chung `FileTextIO`, sau đó triển khai và kiểm thử từng thuật toán bằng dữ liệu ở Bảng 1.1.
3. Thực hiện phần tổng hợp và lưu lịch sử. Bật TCP/IP và Mixed Mode cho instance `SQLEXPRESS`, dùng cổng `14333`, rồi chạy các script ở mục 3.4 để tạo database `LAB1_MaHoaCoDien` và tài khoản `lab1_user`. Nhập mật khẩu đã thiết lập vào form kết nối khi chạy ứng dụng.
4. Thực hiện ba thí nghiệm phân tích mật mã ở Phần 4 và ghi kết quả vào báo cáo. Với phần SQL Server, chụp ảnh bảng lịch sử trong ứng dụng và kết quả truy vấn trong SSMS.
5. Tạo `frm_Menu`, chạy project bằng **F6** trong NetBeans và kiểm tra từng nút mở đúng form.
