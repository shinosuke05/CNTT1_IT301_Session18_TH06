# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách ưu tiên | Chọn `1` (chuỗi) | In danh sách đã xếp theo ưu tiên: `<stt>. <mã> <tên> \| <hạng> \| <điểm> điểm \| <giờ>` | Bẫy 1: tra hạng qua `TIER_RANK` (số), không so chuỗi. Bẫy 2: bằng nhau nhiều tầng thì xét tiếp điểm -> giờ -> mã. Bẫy 3: không dùng `reverse=True`. Không sửa danh sách gốc |
| 2. Thêm hành khách chờ | Chọn `2`, `code`, `name`, `tier_text`, `points_text`, `time_text` (đều là chuỗi) | Thêm tuple vào cuối `waitlist`, in `Đã thêm <mã>` | Kiểm tra đúng thứ tự: `Lỗi: Mã hành khách phải có dạng VN và 4 chữ số` -> `Lỗi: Hành khách đã trong danh sách chờ: <mã>` -> `Lỗi: Tên hành khách không được để trống` -> `Lỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường` -> `Lỗi: Điểm tích lũy phải là số nguyên từ 0 đến 10000000` -> `Lỗi: Giờ check-in phải có dạng HH:MM` |
| 3. Cấp ghế Thương gia | Chọn `3`, `seats_text` (chuỗi) | In `Được nâng hạng:`, danh sách `k` người được cấp, và `Còn <n> hành khách chờ`; người còn lại giữ nguyên thứ tự đăng ký | Bẫy 4: nếu danh sách trống in `Lỗi: Danh sách chờ đang trống`; nếu `k` không hợp lệ hoặc ngoài `1..n` in `Lỗi: Số ghế phải từ 1 đến <n>` |
| 4. Thoát | Chọn `4` (chuỗi) | In `Tạm biệt!` và thoát chương trình | Nhập ngoài `1..4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình
text
Khởi tạo waitlist = make_waitlist()
Lặp vô hạn:
    In menu chính (show_menu)
    Đọc choice từ bàn phím (strip)
    Nếu choice == "1":
        Gọi rows = priority_list(waitlist)
        In danh sách bằng show_rows(rows)
    Ngược lại nếu choice == "2":
        Đọc code, name, tier_text, points_text, time_text
        Thử gọi added_code = add_passenger(waitlist, code, name, tier_text, points_text, time_text)
            Thành công: in "Đã thêm <added_code>"
            ValueError: in "Lỗi: <thông báo>"
    Ngược lại nếu choice == "3":
        Đọc seats_text
        Thử gọi upgraded = upgrade(waitlist, seats_text)
            Thành công: in "Được nâng hạng:", gọi show_rows(upgraded), in "Còn <len(waitlist)> hành khách chờ"
            ValueError: in "Lỗi: <thông báo>"
    Ngược lại nếu choice == "4":
        In "Tạm biệt!" và thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
## 3. Khóa tuple, chạy tay
### Khóa tuple của `priority_list`
python
key=lambda r: (TIER_RANK[r[2]], -r[3], r[4], r[0])
Hành khách	Hạng thẻ	Điểm	Giờ	Mã	Khóa tuple (rank, -points, time, code)
An	Bạc	52000	06:40	VN1001	(3, -52000, '06:40', 'VN1001')
Bình	Vàng	88000	06:55	VN1002	(1, -88000, '06:55', 'VN1002')
Chi	Bạch kim	150000	07:20	VN1003	(0, -150000, '07:20', 'VN1003')
Dũng	Vàng	88000	06:30	VN1004	(1, -88000, '06:30', 'VN1004')
Giang	Titan	61000	06:10	VN1005	(2, -61000, '06:10', 'VN1005')
Hà	Thường	0	06:05	VN1006	(4, 0, '06:05', 'VN1006')
Khánh	Vàng	120000	07:05	VN1007	(1, -120000, '07:05', 'VN1007')
## 4. Hai cách làm sai và kết quả sai
So tên hạng thẻ như chuỗi (bảng mã Unicode):

Trong thứ tự chữ cái Unicode: "Bạc" < "Bạch kim" < "Thường" < "Titan" < "Vàng".

Hậu quả: Bạc (An) bị xếp lên trên cả Bạch kim (Chi); Thường (Hà) bị xếp lên trên cả Titan (Giang) và Vàng (Khánh, Dũng, Bình).

Thứ tự sai thu được: VN1001 (Bạc) -> VN1003 (Bạch kim) -> VN1006 (Thường) -> VN1005 (Titan) -> VN1007, VN1004, VN1002 (Vàng).

Dùng khóa (TIER_RANK[r[2]], r[3], r[4]) kèm reverse=True:

Khi bật reverse=True, toàn bộ các tiêu chí trong tuple đều bị đảo ngược.

Hậu quả:

Hạng thẻ bị đảo: Thường (4) lên đầu, Bạch kim (0) xuống cuối cùng.

Giờ check-in cũng bị đảo: giữa Dũng (06:30) và Bình (06:55) cùng hạng Vàng, cùng 88000 điểm thì người check-in muộn hơn (Bình) lại được ưu tiên trước người check-in sớm (Dũng).

## 5. Big-O
Tra cứu TIER_RANK[tier]: O(1) trung bình vì TIER_RANK là một dict (bảng băm - hash table). Python tính hàm băm của khóa chuỗi tên hạng và truy cập trực tiếp ô nhớ tương ứng thay vì duyệt tuần tự qua danh sách TIERS.

priority_list(waitlist): O(n log n) (với n = len(waitlist)), do sorted() dùng thuật toán Timsort chạy một lần duy nhất với khóa tuple tính trong O(1).

upgrade(waitlist, seats_text): O(n log n) do gọi priority_list(waitlist) (O(n log n)), sau đó tạo tập set gồm k mã (O(k)) và lọc lại waitlist (O(n)). Vì k <= n, tổng độ phức tạp vẫn là O(n log n).