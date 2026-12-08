
Phân tích và thiết kế: lộ trình Ahamove

1. Input / Output
| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lộ trình | Không cần nhập | In danh sách các điểm theo thứ tự | Nếu lộ trình rỗng: Lộ trình đang trống. |
| Chèn điểm dừng | Vị trí (số nguyên), tên điểm (chuỗi) | Đã chèn vào vị trí i (dịch k điểm). | Vị trí sai: Vị trí phải từ 1 đến n + 1. Tên sai: Tên điểm dừng phải có từ 1 đến 40 ký tự. |
| Xóa điểm dừng | Vị trí (số nguyên) | Đã xóa tên điểm (dịch k điểm). | Vị trí sai hoặc lộ trình rỗng: Vị trí phải từ 1 đến n. |
| Đảo ngược | Lựa chọn menu phụ 1 | Đã đảo ngược (k lần đổi chỗ). | Menu phụ sai: Lựa chọn không hợp lệ. |
| Xoay lộ trình | Lựa chọn menu phụ 2, vị trí k | Đã xoay (k lần đổi chỗ). | Vị trí sai: Vị trí phải từ 1 đến n. |
| Thoát | Lựa chọn 5 | Chúc tài xế giao hàng thuận lợi! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

2. Luồng chương trình

- Bước 1: Tạo lộ trình mẫu bằng hàm make_route().
- Bước 2: Hiển thị menu chính.
- Bước 3: Nhập lựa chọn từ 1 đến 5.
- Bước 4: Nếu chọn 1 thì hiển thị các điểm dừng.
- Bước 5: Nếu chọn 2 thì nhập vị trí và tên điểm, kiểm tra dữ liệu rồi chèn vào lộ trình.
- Bước 6: Nếu chọn 3 thì nhập vị trí, kiểm tra dữ liệu rồi xóa điểm dừng.
- Bước 7: Nếu chọn 4 thì hiển thị menu phụ:
  - Chọn 1: Đảo ngược toàn bộ lộ trình.
  - Chọn 2: Nhập vị trí k rồi xoay lộ trình.
- Bước 8: Nếu chọn 5 thì kết thúc chương trình.
- Bước 9: Nếu nhập sai thì in thông báo lỗi và quay lại menu chính.

3. Số điểm phải dịch
Giả sử lộ trình ban đầu có n điểm. Vị trí cần thao tác là i.
| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---:|---:|---:|---|
| Chèn | n điểm | n - i + 1 điểm | 0 điểm | O(n) |
| Xóa | n - 1 điểm | n - i điểm | 0 điểm | O(n) |
Giải thích:
- Chèn ở đầu phải dịch toàn bộ n điểm sang phải.
- Chèn ở giữa chỉ dịch các điểm từ vị trí cần chèn trở về cuối.
- Chèn ở cuối không cần dịch điểm nào.
- Xóa ở đầu phải dịch n - 1 điểm sang trái.
- Xóa ở giữa chỉ dịch các điểm phía sau vị trí bị xóa.
- Xóa ở cuối không cần dịch điểm nào.

4. Xoay bằng ba lần đảo
Lộ trình ban đầu có 5 điểm:
[K​​ho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]
Yêu cầu xoay để bắt đầu từ điểm thứ k = 3.

Bước 1: Đảo đoạn đầu
Đảo hai điểm trước vị trí thứ 3:
[Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]

Bước 2: Đảo đoạn sau
Đảo các điểm từ vị trí thứ 3 đến cuối:
[Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà]

Bước 3: Đảo cả list
Đảo toàn bộ lộ trình:
[Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành]
Kết quả đúng vì ba lần đảo giúp đưa đoạn từ vị trí k đến cuối lên đầu, đồng thời giữ nguyên thứ tự các điểm trong từng đoạn.

Số lần đổi chỗ và bộ nhớ phụ:
- Đảo một đoạn có m phần tử cần m // 2 lần đổi chỗ.
- Xoay lộ trình cần:
  - Đảo đoạn đầu: (k - 1) // 2 lần.
  - Đảo đoạn sau: (n - k + 1) // 2 lần.
  - Đảo cả list: n // 2 lần.
- Tổng số lần đổi chỗ là:
  (k - 1) // 2 + (n - k + 1) // 2 + n // 2
- Độ phức tạp thời gian: O(n).
- Bộ nhớ phụ: O(1), vì chỉ sử dụng một biến tạm để đổi chỗ và sửa trực tiếp list ban đầu.
- Nếu dùng cách cắt lát thì sẽ tạo list mới, cần thêm bộ nhớ O(n).
