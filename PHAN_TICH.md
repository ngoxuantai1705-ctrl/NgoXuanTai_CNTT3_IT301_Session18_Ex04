# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

### 1.1. Bảng Input / Output từng chức năng

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem thứ tự lên máy bay** | Lựa chọn `"1"` (`str`) | Danh sách hành khách đã sắp xếp theo thứ tự ưu tiên:<br>`<stt>. <mã vé> \| <nhóm> \| ghế <ghế>`<br>Ví dụ: `1. VJ1004 \| Hỗ trợ đặc biệt \| ghế 18B`<br>(Không làm thay đổi danh sách gốc) | Danh sách chờ rỗng:<br>`Danh sách chờ đang trống.` |
| **2. Check-in hành khách** | Lựa chọn `"2"` (`str`), sau đó nhập:<br>- Mã vé (`str`, dạng `VJ` + 4 chữ số, không phân biệt hoa thường)<br>- Nhóm (`str`: `Hỗ trợ đặc biệt`, `SkyBoss`, `Thường`, không phân biệt hoa thường)<br>- Ghế (`str`: hàng `1-40` + chữ `A-F`, không phân biệt hoa thường) | Chuẩn hóa dữ liệu, thêm hành khách vào danh sách chờ, sắp xếp lại danh sách và in:<br>`Đã check-in <MÃ VÉ>`<br>Ví dụ: `Đã check-in VJ1007` | Tất cả lỗi in sau tiền tố `Lỗi: `:<br>- Sai định dạng mã vé: `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`<br>- Trùng mã vé: `Lỗi: Hành khách đã check-in: <mã>`<br>- Sai tên nhóm: `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`<br>- Sai định dạng ghế: `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`<br>- Trùng ghế: `Lỗi: Ghế <ghế> đã có người` |
| **3. Mời khách lên máy bay** | Lựa chọn `"3"` (`str`), sau đó nhập số lượng `k` (`str`, chuyển sang `int` trong `[1, n]`) | Xóa `k` hành khách đứng đầu theo thứ tự lên máy bay khỏi danh sách chờ và in:<br>`Mời lên máy bay: <mã 1>, <mã 2>, ...`<br>(Nếu mời hết khách, thông báo thêm `Tất cả hành khách đã lên máy bay.`) | - Danh sách chờ rỗng: `Danh sách chờ đang trống.`<br>- `k` không phải số nguyên, `k <= 0` hoặc `k > n`: `Lỗi: Số khách phải từ 1 đến <n>` |
| **4. Thoát** | Lựa chọn `"4"` (`str`) | In `Còn <n> khách chờ. Tạm biệt!` và kết thúc chương trình | Không có |
| **Lựa chọn menu khác** | Chuỗi bất kỳ khác `"1"`, `"2"`, `"3"`, `"4"` (`str`) | Quay lại hiển thị menu | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

### 1.2. Phân tích trường hợp thông thường và các trường hợp biên (Edge Cases)

- **Trường hợp thông thường**:
  - Khởi động với 6 hành khách mẫu từ `make_passengers()`.
  - Xem danh sách trả về thứ tự đúng theo 3 tiêu chí mà không làm biến đổi danh sách truyền vào `boarding_order()`.
  - Check-in dữ liệu có khoảng trắng thừa hoặc viết thường (ví dụ `" vj1007 "`, `"thường"`, `" 25d "`) được chuẩn hóa thành `["VJ1007", "Thường", "25D"]` trước khi lưu.
  - Mời `k` khách (`1 <= k < n`) lấy đúng `k` người đầu theo thứ tự lên máy bay và xóa khỏi danh sách chờ.

- **Các trường hợp biên (Edge Cases)**:
  1. **Mã vé không hợp lệ**: sai tiền tố (`VN1008`), thiếu/thừa chữ số (`VJ123`, `VJ12345`), chứa chữ cái ở phần số (`VJ12A4`), rỗng `""`.
  2. **Trùng mã vé / trùng ghế khác hoa thường**: ví dụ nhập `vj1002` khi `VJ1002` đã check-in, hoặc nhập `31f` khi `31F` đã có người → phải chuẩn hóa trước khi so sánh trùng lặp.
  3. **Tên nhóm sai hoặc có khoảng trắng**: `"VIP"`, `""`, `" skyboss "` (hợp lệ sau khi `.strip()` và so sánh không phân biệt hoa thường).
  4. **Ghế ở biên và ngoài biên**:
     - Biên hợp lệ: `1A`, `1F`, `40A`, `40F`.
     - Ngoài biên / sai cú pháp: `0A`, `41A`, `12G`, `A12`, `12`, `""`, `-5A`.
  5. **Số khách mời `k` không hợp lệ**: `k = 0`, số âm `-1`, lớn hơn số khách chờ (`k > n`), nhập chữ (`"abc"`, `""`).
  6. **Mời hết toàn bộ hành khách (`k == n`)**: danh sách chờ trở thành rỗng `[]`.
  7. **Thao tác khi danh sách chờ rỗng**: chọn mục `1` hoặc mục `3` khi `len(passengers) == 0` phải thông báo danh sách trống, không gây lỗi.
  8. **Nhập sai lựa chọn menu**: `"0"`, `"6"`, `"abc"`, `""` → báo lỗi và tiếp tục vòng lặp, chương trình tuyệt đối không dừng đột ngột.

---

## 2. Luồng chương trình

Chương trình tách biệt hai tầng:
- **`len_may_bay.py` (tầng nghiệp vụ)**: xử lý kiểm tra, chuẩn hóa dữ liệu, sắp xếp Insertion Sort và mời khách; không gọi `input()` hay `print()`, mọi dữ liệu sai đều ném `ValueError` với thông báo chính xác.
- **`main.py` (tầng giao diện CLI)**: hiển thị menu, nhận dữ liệu người dùng, gọi hàm nghiệp vụ trong khối `try ... except ValueError` và in kết quả hoặc `Lỗi: <thông báo>`.

### Mã giả luồng chính (`main.py`)

```text
KHỞI TẠO passengers = make_passengers()

LẶP VÔ HẠN:
    Gọi show_menu()
    Đọc choice = input().strip()

    NẾU choice == "1":
        NẾU passengers rỗng:
            In "Danh sách chờ đang trống."
        NGƯỢC LẠI:
            ordered = boarding_order(passengers)   // trả về list mới, không sửa passengers
            Duyệt index, p trong ordered (bắt đầu từ 1):
                In "{index}. {p[0]} | {p[1]} | ghế {p[2]}"

    NẾU choice == "2":
        Đọc ticket, group, seat từ người dùng
        THỬ:
            ma_ve = check_in(passengers, ticket, group, seat)
            passengers = boarding_order(passengers)  // sắp xếp lại sau mỗi lần check-in
            In "Đã check-in " + ma_ve
        BẮT ValueError AS err:
            In "Lỗi: " + err

    NẾU choice == "3":
        NẾU passengers rỗng:
            In "Danh sách chờ đang trống."
            TIẾP TỤC vòng lặp
        Đọc k_text từ người dùng
        THỬ:
            boarded = board(passengers, k_text)
            In "Mời lên máy bay: " + nối các mã vé trong boarded bằng ", "
            NẾU passengers rỗng:
                In "Tất cả hành khách đã lên máy bay."
        BẮT ValueError AS err:
            In "Lỗi: " + err

    NẾU choice == "4":
        In "Còn {len(passengers)} khách chờ. Tạm biệt!"
        THOÁT vòng lặp

    NGƯỢC LẠI:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

---

## 3. Khóa so sánh ba tiêu chí

Mỗi hành khách được lưu dưới dạng `[mã_vé, nhóm, ghế]`. Để sắp xếp theo 3 tiêu chí trong cùng một phép so sánh tuple tăng dần của Python, ta thiết kế hàm khóa `boarding_key(passenger)`:

```python
boarding_key(passenger) = (group_rank(nhóm), -hàng_ghế, chữ_ghế)
```

### Giải thích từng thành phần của khóa

1. **Tiêu chí 1 – Nhóm ưu tiên (tăng dần theo hạng `0 -> 1 -> 2`)**:
   - Dùng danh sách `GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]`.
   - Ánh xạ tên nhóm (không phân biệt hoa thường) sang chỉ số hạng:
     - `"Hỗ trợ đặc biệt"` → `0` (ưu tiên cao nhất)
     - `"SkyBoss"` → `1`
     - `"Thường"` → `2` (ưu tiên thấp nhất)
   - Khi sắp xếp khóa tăng dần, `0 < 1 < 2` nên thứ tự luôn là **Hỗ trợ đặc biệt → SkyBoss → Thường**.

2. **Tiêu chí 2 – Hàng ghế (giảm dần: hàng lớn hơn lên trước)**:
   - Theo nguyên tắc lên máy bay từ cuối lên đầu, hành khách ở hàng `31` phải lên trước hàng `12`.
   - Tuy nhiên, thuật toán Insertion Sort của ta sắp xếp theo thứ tự **khóa tăng dần** (`key_trái <= key_phải`).
   - Để biến thứ tự **giảm dần** của số hàng thành thứ tự **tăng dần**, ta đổi dấu số hàng thành `-row_number`:
     - Hàng `31` → `-31`
     - Hàng `12` → `-12`
     - Vì `-31 < -12`, hàng `31` có khóa nhỏ hơn và sẽ đứng trước hàng `12`.

3. **Tiêu chí 3 – Chữ ghế trong cùng hàng (tăng dần `A -> F`)**:
   - Python so sánh ký tự theo mã ASCII/Unicode: `'A' < 'B' < 'C' < 'D' < 'E' < 'F'`.
   - Do đó đưa trực tiếp `seat_letter` (đã viết hoa) vào vị trí thứ 3 của tuple.
   - Ví dụ cùng nhóm `Thường` và cùng hàng `31`: `(2, -31, 'A') < (2, -31, 'F')`, nên ghế `31A` đứng trước `31F`.

Python so sánh hai tuple theo thứ tự từ điển (từng phần tử từ trái sang phải): chỉ xét tiêu chí sau khi các tiêu chí trước bằng nhau. Cách thiết kế 1 tuple 3 thành phần giúp tách gọn logic so sánh và giữ nguyên mã nguồn Insertion Sort đơn giản, rõ ràng.

---

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### 4.1. Mô tả giải thuật từng bước

Đầu vào: danh sách `passengers` gồm $n$ hành khách.
Đầu ra: danh sách mới `ordered_list` gồm $n$ hành khách đã sắp xếp theo `boarding_key` tăng dần (không làm thay đổi `passengers`).

1. **Bước 1**: Tạo bản sao độc lập `ordered_list = [passenger[:] for passenger in passengers]` để bảo toàn danh sách gốc.
2. **Bước 2**: Xem phần tử đầu tiên `ordered_list[0]` là đoạn đã được sắp xếp (độ dài 1).
3. **Bước 3**: Lặp chỉ số `i` từ `1` đến `n - 1`:
   - Lưu phần tử cần chèn: `current_passenger = ordered_list[i]` và khóa của nó `current_key = boarding_key(current_passenger)`.
   - Đặt chỉ số duyệt ngược `j = i - 1`.
   - Trong khi `j >= 0` và `boarding_key(ordered_list[j]) > current_key`:
     - Dịch phần tử `ordered_list[j]` sang phải 1 vị trí: `ordered_list[j + 1] = ordered_list[j]`.
     - Giảm `j` đi 1 (`j = j - 1`).
   - Chèn `current_passenger` vào vị trí thích hợp: `ordered_list[j + 1] = current_passenger`.
4. **Bước 4**: Sau khi duyệt hết `i = n - 1`, trả về `ordered_list`.

- **Độ phức tạp**:
  - Thời gian tốt nhất (danh sách đã gần đúng thứ tự, như sau mỗi lần check-in): $O(n)$.
  - Thời gian trung bình và xấu nhất: $O(n^2)$.
  - Không gian phụ: $O(n)$ do tạo bản sao mới để không sửa danh sách gốc.

### 4.2. Lưu đồ thuật toán Insertion Sort

```mermaid
flowchart TD
    A(["Bắt đầu boarding_order(passengers)"]) --> B["Sao chép ordered_list = [p[:] for p in passengers]<br/>n = len(ordered_list)"]
    B --> C["i = 1"]
    C --> D{"i < n ?"}
    D -- "Sai" --> K(["Trả về ordered_list & Kết thúc"])
    D -- "Đúng" --> E["current = ordered_list[i]<br/>current_key = boarding_key(current)<br/>j = i - 1"]
    E --> F{"j >= 0 và<br/>boarding_key(ordered_list[j]) > current_key ?"}
    F -- "Đúng" --> G["ordered_list[j + 1] = ordered_list[j]<br/>j = j - 1"]
    G --> F
    F -- "Sai" --> H["ordered_list[j + 1] = current"]
    H --> I["i = i + 1"]
    I --> D
```

### 4.3. Chạy tay thuật toán trên 6 hành khách mẫu

#### Dữ liệu đầu vào và khóa so sánh

| Chỉ số ban đầu | Mã vé | Nhóm | Ghế | Khóa `boarding_key` |
|---|---|---|---|---|
| 0 | `VJ1001` | Thường | `12C` | `(2, -12, 'C')` |
| 1 | `VJ1002` | SkyBoss | `2A` | `(1, -2, 'A')` |
| 2 | `VJ1003` | Thường | `31F` | `(2, -31, 'F')` |
| 3 | `VJ1004` | Hỗ trợ đặc biệt | `18B` | `(0, -18, 'B')` |
| 4 | `VJ1005` | Thường | `31A` | `(2, -31, 'A')` |
| 5 | `VJ1006` | SkyBoss | `1C` | `(1, -1, 'C')` |

> Ký hiệu `|` ngăn cách giữa **vùng đã sắp xếp** (bên trái) và **vùng chưa sắp xếp** (bên phải).

#### Trạng thái ban đầu
- `[VJ1001 | VJ1002, VJ1003, VJ1004, VJ1005, VJ1006]`

#### Chi tiết từng bước lặp

1. **Bước `i = 1` — Chèn `VJ1002` có khóa `(1, -2, 'A')`**:
   - `j = 0`: so sánh `VJ1001 (2, -12, 'C') > (1, -2, 'A')` → **Đúng** → dịch `VJ1001` từ ô `0` sang ô `1`, `j = -1`.
   - Dừng vòng `while` vì `j < 0`. Chèn `VJ1002` vào ô `j + 1 = 0`.
   - **Sau bước 1** (1 lần dịch): `[VJ1002, VJ1001 | VJ1003, VJ1004, VJ1005, VJ1006]`

2. **Bước `i = 2` — Chèn `VJ1003` có khóa `(2, -31, 'F')`**:
   - `j = 1`: so sánh `VJ1001 (2, -12, 'C') > (2, -31, 'F')` (cùng nhóm `2`, `-12 > -31`) → **Đúng** → dịch `VJ1001` từ ô `1` sang ô `2`, `j = 0`.
   - `j = 0`: so sánh `VJ1002 (1, -2, 'A') > (2, -31, 'F')` → **Sai** → dừng vòng `while`.
   - Chèn `VJ1003` vào ô `j + 1 = 1`.
   - **Sau bước 2** (1 lần dịch): `[VJ1002, VJ1003, VJ1001 | VJ1004, VJ1005, VJ1006]`

3. **Bước `i = 3` — Chèn `VJ1004` có khóa `(0, -18, 'B')`**:
   - `j = 2`: so sánh `VJ1001 (2, -12, 'C') > (0, -18, 'B')` → **Đúng** → dịch `VJ1001` từ ô `2` sang ô `3`, `j = 1`.
   - `j = 1`: so sánh `VJ1003 (2, -31, 'F') > (0, -18, 'B')` → **Đúng** → dịch `VJ1003` từ ô `1` sang ô `2`, `j = 0`.
   - `j = 0`: so sánh `VJ1002 (1, -2, 'A') > (0, -18, 'B')` → **Đúng** → dịch `VJ1002` từ ô `0` sang ô `1`, `j = -1`.
   - Dừng vòng `while` vì `j < 0`. Chèn `VJ1004` vào ô `j + 1 = 0`.
   - **Sau bước 3** (3 lần dịch): `[VJ1004, VJ1002, VJ1003, VJ1001 | VJ1005, VJ1006]`

4. **Bước `i = 4` — Chèn `VJ1005` có khóa `(2, -31, 'A')`**:
   - `j = 3`: so sánh `VJ1001 (2, -12, 'C') > (2, -31, 'A')` → **Đúng** → dịch `VJ1001` từ ô `3` sang ô `4`, `j = 2`.
   - `j = 2`: so sánh `VJ1003 (2, -31, 'F') > (2, -31, 'A')` (cùng nhóm `2`, cùng hàng `-31`, `'F' > 'A'`) → **Đúng** → dịch `VJ1003` từ ô `2` sang ô `3`, `j = 1`.
   - `j = 1`: so sánh `VJ1002 (1, -2, 'A') > (2, -31, 'A')` → **Sai** → dừng vòng `while`.
   - Chèn `VJ1005` vào ô `j + 1 = 2`.
   - **Sau bước 4** (2 lần dịch): `[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001 | VJ1006]`

5. **Bước `i = 5` — Chèn `VJ1006` có khóa `(1, -1, 'C')`**:
   - `j = 4`: so sánh `VJ1001 (2, -12, 'C') > (1, -1, 'C')` → **Đúng** → dịch `VJ1001` từ ô `4` sang ô `5`, `j = 3`.
   - `j = 3`: so sánh `VJ1003 (2, -31, 'F') > (1, -1, 'C')` → **Đúng** → dịch `VJ1003` từ ô `3` sang ô `4`, `j = 2`.
   - `j = 2`: so sánh `VJ1005 (2, -31, 'A') > (1, -1, 'C')` → **Đúng** → dịch `VJ1005` từ ô `2` sang ô `3`, `j = 1`.
   - `j = 1`: so sánh `VJ1002 (1, -2, 'A') > (1, -1, 'C')` (cùng nhóm `1`, `-2 < -1` nên không lớn hơn) → **Sai** → dừng vòng `while`.
   - Chèn `VJ1006` vào ô `j + 1 = 2`.
   - **Sau bước 5** (3 lần dịch): `[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]`

#### Kết quả cuối cùng (tổng cộng 10 lần dịch chuyển)

| Thứ tự | Mã vé | Nhóm ưu tiên | Ghế | Khóa so sánh |
|---|---|---|---|---|
| 1 | `VJ1004` | Hỗ trợ đặc biệt | `18B` | `(0, -18, 'B')` |
| 2 | `VJ1002` | SkyBoss | `2A` | `(1, -2, 'A')` |
| 3 | `VJ1006` | SkyBoss | `1C` | `(1, -1, 'C')` |
| 4 | `VJ1005` | Thường | `31A` | `(2, -31, 'A')` |
| 5 | `VJ1003` | Thường | `31F` | `(2, -31, 'F')` |
| 6 | `VJ1001` | Thường | `12C` | `(2, -12, 'C')` |


### 4.1. Mô tả giải thuật từng bước

Đầu vào: danh sách `passengers` gồm $n$ hành khách.
Đầu ra: danh sách mới `ordered_list` gồm $n$ hành khách đã sắp xếp theo `boarding_key` tăng dần (không làm thay đổi `passengers`).

1. **Bước 1**: Tạo bản sao độc lập `ordered_list = [passenger[:] for passenger in passengers]` để bảo toàn danh sách gốc.
2. **Bước 2**: Xem phần tử đầu tiên `ordered_list[0]` là đoạn đã được sắp xếp (độ dài 1).
3. **Bước 3**: Lặp chỉ số `i` từ `1` đến `n - 1`:
   - Lưu phần tử cần chèn: `current_passenger = ordered_list[i]` và khóa của nó `current_key = boarding_key(current_passenger)`.
   - Đặt chỉ số duyệt ngược `j = i - 1`.
   - Trong khi `j >= 0` và `boarding_key(ordered_list[j]) > current_key`:
     - Dịch phần tử `ordered_list[j]` sang phải 1 vị trí: `ordered_list[j + 1] = ordered_list[j]`.
     - Giảm `j` đi 1 (`j = j - 1`).
   - Chèn `current_passenger` vào vị trí thích hợp: `ordered_list[j + 1] = current_passenger`.
4. **Bước 4**: Sau khi duyệt hết `i = n - 1`, trả về `ordered_list`.

- **Độ phức tạp**:
  - Thời gian tốt nhất (danh sách đã gần đúng thứ tự, như sau mỗi lần check-in): $O(n)$.
  - Thời gian trung bình và xấu nhất: $O(n^2)$.
  - Không gian phụ: $O(n)$ do tạo bản sao mới để không sửa danh sách gốc.

### 4.2. Lưu đồ thuật toán Insertion Sort

```mermaid
flowchart TD
    A(["Bắt đầu boarding_order(passengers)"]) --> B["Sao chép ordered_list = [p[:] for p in passengers]<br/>n = len(ordered_list)"]
    B --> C["i = 1"]
    C --> D{"i < n ?"}
    D -- "Sai" --> K(["Trả về ordered_list & Kết thúc"])
    D -- "Đúng" --> E["current = ordered_list[i]<br/>current_key = boarding_key(current)<br/>j = i - 1"]
    E --> F{"j >= 0 và<br/>boarding_key(ordered_list[j]) > current_key ?"}
    F -- "Đúng" --> G["ordered_list[j + 1] = ordered_list[j]<br/>j = j - 1"]
    G --> F
    F -- "Sai" --> H["ordered_list[j + 1] = current"]
    H --> I["i = i + 1"]
    I --> D
```

### 4.3. Chạy tay thuật toán trên 6 hành khách mẫu

#### Dữ liệu đầu vào và khóa so sánh

| Chỉ số ban đầu | Mã vé | Nhóm | Ghế | Khóa `boarding_key` |
|---|---|---|---|---|
| 0 | `VJ1001` | Thường | `12C` | `(2, -12, 'C')` |
| 1 | `VJ1002` | SkyBoss | `2A` | `(1, -2, 'A')` |
| 2 | `VJ1003` | Thường | `31F` | `(2, -31, 'F')` |
| 3 | `VJ1004` | Hỗ trợ đặc biệt | `18B` | `(0, -18, 'B')` |
| 4 | `VJ1005` | Thường | `31A` | `(2, -31, 'A')` |
| 5 | `VJ1006` | SkyBoss | `1C` | `(1, -1, 'C')` |

> Ký hiệu `|` ngăn cách giữa **vùng đã sắp xếp** (bên trái) và **vùng chưa sắp xếp** (bên phải).

#### Trạng thái ban đầu
- `[VJ1001 | VJ1002, VJ1003, VJ1004, VJ1005, VJ1006]`

#### Chi tiết từng bước lặp

1. **Bước `i = 1` — Chèn `VJ1002` có khóa `(1, -2, 'A')`**:
   - `j = 0`: so sánh `VJ1001 (2, -12, 'C') > (1, -2, 'A')` → **Đúng** → dịch `VJ1001` từ ô `0` sang ô `1`, `j = -1`.
   - Dừng vòng `while` vì `j < 0`. Chèn `VJ1002` vào ô `j + 1 = 0`.
   - **Sau bước 1** (1 lần dịch): `[VJ1002, VJ1001 | VJ1003, VJ1004, VJ1005, VJ1006]`

2. **Bước `i = 2` — Chèn `VJ1003` có khóa `(2, -31, 'F')`**:
   - `j = 1`: so sánh `VJ1001 (2, -12, 'C') > (2, -31, 'F')` (cùng nhóm `2`, `-12 > -31`) → **Đúng** → dịch `VJ1001` từ ô `1` sang ô `2`, `j = 0`.
   - `j = 0`: so sánh `VJ1002 (1, -2, 'A') > (2, -31, 'F')` → **Sai** → dừng vòng `while`.
   - Chèn `VJ1003` vào ô `j + 1 = 1`.
   - **Sau bước 2** (1 lần dịch): `[VJ1002, VJ1003, VJ1001 | VJ1004, VJ1005, VJ1006]`

3. **Bước `i = 3` — Chèn `VJ1004` có khóa `(0, -18, 'B')`**:
   - `j = 2`: so sánh `VJ1001 (2, -12, 'C') > (0, -18, 'B')` → **Đúng** → dịch `VJ1001` từ ô `2` sang ô `3`, `j = 1`.
   - `j = 1`: so sánh `VJ1003 (2, -31, 'F') > (0, -18, 'B')` → **Đúng** → dịch `VJ1003` từ ô `1` sang ô `2`, `j = 0`.
   - `j = 0`: so sánh `VJ1002 (1, -2, 'A') > (0, -18, 'B')` → **Đúng** → dịch `VJ1002` từ ô `0` sang ô `1`, `j = -1`.
   - Dừng vòng `while` vì `j < 0`. Chèn `VJ1004` vào ô `j + 1 = 0`.
   - **Sau bước 3** (3 lần dịch): `[VJ1004, VJ1002, VJ1003, VJ1001 | VJ1005, VJ1006]`

4. **Bước `i = 4` — Chèn `VJ1005` có khóa `(2, -31, 'A')`**:
   - `j = 3`: so sánh `VJ1001 (2, -12, 'C') > (2, -31, 'A')` → **Đúng** → dịch `VJ1001` từ ô `3` sang ô `4`, `j = 2`.
   - `j = 2`: so sánh `VJ1003 (2, -31, 'F') > (2, -31, 'A')` (cùng nhóm `2`, cùng hàng `-31`, `'F' > 'A'`) → **Đúng** → dịch `VJ1003` từ ô `2` sang ô `3`, `j = 1`.
   - `j = 1`: so sánh `VJ1002 (1, -2, 'A') > (2, -31, 'A')` → **Sai** → dừng vòng `while`.
   - Chèn `VJ1005` vào ô `j + 1 = 2`.
   - **Sau bước 4** (2 lần dịch): `[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001 | VJ1006]`

5. **Bước `i = 5` — Chèn `VJ1006` có khóa `(1, -1, 'C')`**:
   - `j = 4`: so sánh `VJ1001 (2, -12, 'C') > (1, -1, 'C')` → **Đúng** → dịch `VJ1001` từ ô `4` sang ô `5`, `j = 3`.
   - `j = 3`: so sánh `VJ1003 (2, -31, 'F') > (1, -1, 'C')` → **Đúng** → dịch `VJ1003` từ ô `3` sang ô `4`, `j = 2`.
   - `j = 2`: so sánh `VJ1005 (2, -31, 'A') > (1, -1, 'C')` → **Đúng** → dịch `VJ1005` từ ô `2` sang ô `3`, `j = 1`.
   - `j = 1`: so sánh `VJ1002 (1, -2, 'A') > (1, -1, 'C')` (cùng nhóm `1`, `-2 < -1` nên không lớn hơn) → **Sai** → dừng vòng `while`.
   - Chèn `VJ1006` vào ô `j + 1 = 2`.
   - **Sau bước 5** (3 lần dịch): `[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]`

#### Kết quả cuối cùng (tổng cộng 10 lần dịch chuyển)

| Thứ tự | Mã vé | Nhóm ưu tiên | Ghế | Khóa so sánh |
|---|---|---|---|---|
| 1 | `VJ1004` | Hỗ trợ đặc biệt | `18B` | `(0, -18, 'B')` |
| 2 | `VJ1002` | SkyBoss | `2A` | `(1, -2, 'A')` |
| 3 | `VJ1006` | SkyBoss | `1C` | `(1, -1, 'C')` |
| 4 | `VJ1005` | Thường | `31A` | `(2, -31, 'A')` |
| 5 | `VJ1003` | Thường | `31F` | `(2, -31, 'F')` |
| 6 | `VJ1001` | Thường | `12C` | `(2, -12, 'C')` |