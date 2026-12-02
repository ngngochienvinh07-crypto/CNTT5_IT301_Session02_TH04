# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Chọn cách xem 1 hoặc 2 (str) | Cách 1: in danh sách theo thứ tự trong bảng kèm STT. Cách 2: in danh sách xếp hạng doanh số giảm dần kèm STT (bằng nhau giữ thứ tự trong bảng, không đổi bảng gốc) | Bảng trống: Chưa có nhân viên nào. Chọn sai menu phụ: Lựa chọn không hợp lệ. |
| 2 (2 thao tác) | Chọn thao tác 1 hoặc 2 (str); thao tác 1 nhập mã nhân viên (str) và doanh số đơn mới (str chuyển sang int); thao tác 2 nhập mã nhân viên cần xóa (str) | Thao tác 1: cộng doanh số và in Đã cập nhật: Mã | Họ tên | Doanh số triệu. Thao tác 2: xóa khỏi bảng và in Đã xóa MÃ - Họ tên. Còn n nhân viên. | Mã không tồn tại: Lỗi: Không có nhân viên MÃ. Doanh số không phải số nguyên dương (0, số âm, số thực, chữ, rỗng): Lỗi: Doanh số phải là số nguyên dương. Chọn sai menu phụ: Lựa chọn không hợp lệ. |
| 3 | Không cần nhập thêm (dùng danh sách staff kiểu list) | Duyệt một lượt tìm người cao nhất và thấp nhất, in 2 dòng Cao nhất: ... và Thấp nhất: ... (bằng nhau lấy người đứng trước) | Bảng trống: Chưa có nhân viên nào. |
| 4 (2 thống kê) | Chọn thống kê 1 hoặc 2 (str); thống kê 1 nhập thêm ngưỡng KPI (str chuyển sang int) | Thống kê 1: in Đạt KPI k triệu: a/n nhân viên. (tính cả doanh số bằng ngưỡng). Thống kê 2: in Doanh số trung bình: X,Y triệu. (1 chữ số thập phân, dùng dấu phẩy) | Ngưỡng KPI không phải số nguyên dương: Lỗi: Ngưỡng KPI phải là số nguyên dương. Thống kê 2 khi bảng trống: Chưa có nhân viên nào. Chọn sai menu phụ: Lựa chọn không hợp lệ. |
| Menu chính, menu phụ | Lựa chọn menu chính 1 đến 5 (str), lựa chọn menu phụ (str) | Menu chính 1 đến 4 gọi chức năng tương ứng; chọn 5 in Đã chốt bảng doanh số. Tạm biệt! và thoát chương trình | Nhập sai menu chính: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và hỏi lại. Nhập sai menu phụ: Lựa chọn không hợp lệ. và quay lại menu chính |

## 2. Luồng chương trình

```text
Bước 1: Khởi tạo danh sách nhân viên mẫu staff = make_staff()
Bước 2: Bắt đầu vòng lặp menu chính:
    - Hiển thị menu chính 5 chức năng và đọc lựa chọn từ người dùng
    - Nếu chọn "1":
        In menu phụ: 1. Theo thứ tự trong bảng  2. Xếp hạng doanh số
        Đọc cách xem:
            - Nếu staff rỗng (và lựa chọn hợp lệ "1" hoặc "2") thì in "Chưa có nhân viên nào."
            - "1": gọi print_rows(staff)
            - "2": gọi print_rows(ranking(staff))
            - Khác: in "Lựa chọn không hợp lệ."
    - Nếu chọn "2":
        In menu phụ: 1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc
        Đọc thao tác:
            - "1": nhập mã nhân viên và doanh số, gọi add_sales(staff, mã, doanh số), hợp lệ in "Đã cập nhật: <thông tin>"
            - "2": nhập mã nhân viên, gọi remove_staff(staff, mã), hợp lệ in "Đã xóa <MÃ> - <tên>. Còn <n> nhân viên."
            - Gặp ValueError thì in "Lỗi: <thông báo>"; lựa chọn phụ sai in "Lựa chọn không hợp lệ."
    - Nếu chọn "3":
        Gọi best_and_worst(staff)
        Nếu best is None thì in "Chưa có nhân viên nào."
        Ngược lại in "Cao nhất: <thông tin best>" và "Thấp nhất: <thông tin worst>"
    - Nếu chọn "4":
        In menu phụ: 1. Số nhân viên đạt KPI  2. Doanh số trung bình
        Đọc thống kê:
            - "1": nhập ngưỡng KPI, gọi count_kpi(staff, ngưỡng), hợp lệ in "Đạt KPI <ngưỡng> triệu: <đạt>/<tổng> nhân viên." (lỗi in "Lỗi: <thông báo>")
            - "2": gọi average_sales(staff), nếu None in "Chưa có nhân viên nào.", ngược lại đổi dấu chấm thập phân thành dấu phẩy và in "Doanh số trung bình: <trung bình> triệu."
            - Khác: in "Lựa chọn không hợp lệ."
    - Nếu chọn "5":
        In "Đã chốt bảng doanh số. Tạm biệt!" và thoát vòng lặp
    - Trường hợp khác:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." và lặp lại
```

## 3. Xếp hạng: sort() hay sorted()

- So sánh `sort()` và `sorted()`:
  - `staff.sort(...)` sắp xếp trực tiếp trên danh sách `staff` (in-place), làm thay đổi vĩnh viễn thứ tự gốc của bảng nhân viên nhưng không tốn thêm bộ nhớ cho danh sách mới (bộ nhớ phụ của Python Timsort tối đa O(n)).
  - `sorted(staff, ...)` tạo và trả về một danh sách mới đã sắp xếp, giữ nguyên hoàn toàn thứ tự của danh sách `staff` gốc; tốn bộ nhớ phụ O(n) để chứa danh sách mới.
- Lựa chọn và lý do: Chọn `sorted(staff, key=lambda s: s[2], reverse=True)`. Vì chức năng 1 cho phép người dùng chuyển qua lại giữa cách xem theo thứ tự bảng gốc và xem xếp hạng, dùng `sorted()` giúp bảo toàn thứ tự nhập ban đầu của bảng `staff`, đồng thời tính ổn định (stable) của Timsort tự động giữ nguyên thứ tự gốc cho những nhân viên bằng doanh số.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) |

- So sánh: Cách duyệt một lượt chỉ đi qua danh sách đúng 1 lần và dùng 2 biến lưu nhân viên cao nhất, thấp nhất nên tốn thời gian O(n) và bộ nhớ phụ O(1), nhanh hơn đáng kể và không tốn bộ nhớ tạo bản sao như cách sắp xếp tốn O(n log n) thời gian và O(n) bộ nhớ phụ.