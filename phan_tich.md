
# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Ghi đơn mới | Số thứ tự món 1-5, số ly 1-20 | Mã đơn tự sinh và thông báo đã ghi đơn | Món sai: Món phải là số từ 1 đến 5; số ly sai: Số ly phải là số nguyên từ 1 đến 20 |
| 2. Báo cáo cuối ca | Sổ đơn | Tổng số ly, số món, món bán chạy nhất và 3 đơn gần nhất | Sổ rỗng: Ca này chưa có đơn nào |
| 3. Tra cứu đơn | Mã đơn | Thông tin đơn tìm được | Không tìm thấy đơn |
| 4. Đo so sánh | n = 5000, 10000, 20000 | Thời gian bản cũ và bản mới | Không nhập dữ liệu |
| 5. Thoát | Chọn 5 | Đã chốt ca. Hẹn gặp lại! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Các đoạn của report_slow

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Big-O |
|---|---|---|---|---|
| 1 | Tìm các món khác nhau | Kiểm tra `in`, nối list bằng `+` | Kiểm tra tối đa d món cho mỗi đơn, nối list khi phát hiện món mới | O(nd + d²) |
| 2 | Tính số ly từng món | Duyệt toàn bộ sổ cho mỗi món | d lần duyệt n đơn | O(nd) |
| 3 | Tính tổng ly | Duyệt sổ một lần | n đơn | O(n) |
| 4 | Lấy đơn gần nhất | `insert(0)` cho từng đơn, sau đó `pop()` | Chèn đầu list n lần, mỗi lần có thể dịch các phần tử | O(n²) |

Trong đó n là số đơn và d là số món khác nhau.

Đoạn lấy đơn gần nhất dùng `insert(0)` trong vòng lặp. Mỗi lần chèn ở đầu list, các phần tử phía sau phải dịch vị trí. Khi số đơn tăng, số lần dịch phần tử tăng rất lớn.

Đây là đoạn gây chậm đáng kể khi số đơn lớn. Đoạn tính số ly từng món cũng tốn thời gian vì phải duyệt lại toàn bộ sổ d lần.

## 3. Thiết kế report_fast

- Duyệt sổ một lần để tính tổng số ly và tổng số ly của từng món.
- Lưu tên món và số ly trong hai list riêng, tìm món bằng vòng lặp.
- Khi gặp món mới, thêm vào cuối list. Khi món đã có, cập nhật số ly.
- Tìm món bán nhiều nhất bằng cách duyệt danh sách đếm. Nếu bằng số ly thì không cập nhật, giữ món xuất hiện trước.
- Duyệt sổ từ cuối về đầu để lấy top đơn gần nhất, thêm mã vào cuối list kết quả.
- Không thay đổi dữ liệu sổ đơn.

### Thay thế các đoạn của bản cũ

| Bản cũ | Bản mới |
|---|---|
| Kiểm tra món bằng list và nối list | Dùng 2 list lưu tên món và tổng ly, cập nhật bằng chỉ số |
| Duyệt toàn bộ sổ cho từng món | Cộng số ly ngay khi duyệt đơn |
| Duyệt sổ tính tổng ly riêng | Tính tổng ly ngay trong lượt duyệt |
| `insert(0)` và `pop()` | Duyệt ngược, `append()` và dừng khi đủ top |

## 4. Big-O và số đo

| Bản | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| report_slow | O(n² + nd + d²) | O(n + d) |
| report_fast | O(nd) | O(d + top) |

Với dữ liệu giả lập có 30 món cố định, d = 30. Vì d không tăng theo n, report_fast thực tế có tốc độ gần tuyến tính theo số đơn.

Phiên bản Python, máy đo: ghi thông tin thực tế sau khi chạy.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 5.000 | | |
| 10.000 | | |
| 20.000 | | |

### Nhận xét

Bản cũ sử dụng nhiều thao tác list tốn kém, đặc biệt là chèn phần tử vào đầu list. Bản mới tận dụng việc duyệt sổ theo chiều ngược để lấy đơn gần nhất, không phải chèn đầu list.

Bản mới cũng tính tổng ly và số ly của từng món trong cùng một lượt duyệt. Điều này giúp tránh việc phải quét lại sổ cho từng món.

## 5. Nghiên cứu mở rộng

### Cách đo thời gian đáng tin

`time.perf_counter()` là bộ đếm thời gian có độ phân giải cao, phù hợp để đo khoảng thời gian thực hiện một đoạn code. Ta lấy giá trị trước và sau khi chạy rồi trừ cho nhau.

Để kết quả đáng tin hơn, nên chạy nhiều lần thay vì chỉ đo một lần. Các lần chạy có thể khác nhau do CPU, các chương trình khác đang chạy hoặc các yếu tố của hệ điều hành.

Có thể sử dụng:
- Giá trị nhỏ nhất để tham khảo tốc độ khi ít bị ảnh hưởng bởi các tác vụ khác.
- Trung vị để đại diện cho mức thời gian điển hình, ít bị ảnh hưởng bởi một lần đo quá cao hoặc quá thấp.
- Giá trị lớn nhất để thấy mức dao động của các lần chạy.

`timeit.repeat()` thực hiện đo nhiều lượt và trả về danh sách thời gian. Trong bài này, repeat = 5 và number = 10, tức đo 5 lượt, mỗi lượt chạy hàm 10 lần.

### Kết quả nghiên cứu

| Cách đo | Nhỏ nhất | Lớn nhất | Trung vị |
|---|---|---|---|
| 20 lần perf_counter | Điền số đo | Điền số đo | Điền số đo |
| timeit.repeat | Điền số đo | Điền số đo | Điền số đo |

### Giải thích

Các lần đo có thể chênh nhau vì máy tính không chỉ chạy chương trình đang đo. CPU có thể xử lý tác vụ khác, hệ điều hành có thể chuyển tiến trình, hoặc các yếu tố môi trường làm thời gian tăng lên.

`perf_counter` cho phép đo từng lần riêng biệt, giúp nhìn rõ độ dao động. `timeit.repeat` giúp đo nhiều lượt với số lần chạy được xác định, thuận tiện để so sánh hiệu năng.

Em không nên dựa vào một lần đo duy nhất để kết luận chương trình nhanh hay chậm. Chạy nhiều lần rồi xem nhỏ nhất và trung vị sẽ có cơ sở tốt hơn.

### Nguồn tham khảo

1. Python Documentation, `time` module: https://docs.python.org/3.10/library/time.html
2. Python Documentation, `timeit` module: https://docs.python.org/3.10/library/timeit.html
