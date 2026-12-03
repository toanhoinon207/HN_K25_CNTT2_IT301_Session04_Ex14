# Phân tích và thiết kế: mã xác thực theo bộ đếm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `otp_value_v1(seed, counter, mod)` | `seed`: int; `counter`: int; `mod`: int | Số nguyên là kết quả `seed` mũ `counter` chia lấy dư cho `mod` | `mod` = 1 trả về 0; `counter` = 0 trả về `1 % mod` |
| `otp_value_v2(seed, counter, mod)` | `seed`: int; `counter`: int; `mod`: int | Số nguyên là kết quả `seed` mũ `counter` chia lấy dư cho `mod` | `mod` = 1 trả về 0; `counter` = 0 trả về `1 % mod` |
| `otp_message(seed, counter, mod)` | `seed`: int; `counter`: int; `mod`: int | Chuỗi thông báo chứa mã xác thực đủ 6 chữ số | `counter < 0`: "Bộ đếm không hợp lệ."; `mod < 1` hoặc `mod > 1000000`: "Cấu hình thiết bị không hợp lệ." |

## 2. Giải pháp 1

Ý tưởng: Sử dụng đệ quy để tính kết quả bằng cách giảm `counter` đi 1 sau mỗi lần gọi. Trường hợp cơ sở là khi `counter = 0`, trả về `1 % mod`. Mỗi lần quay lui nhân kết quả với `seed` và lấy phần dư cho `mod`.

Minh họa trên ví dụ ở mục 1:
- counter = 0: trả về 1.
- counter = 1: 1 * 7 % 1000000 = 7.
- counter = 2: 7 * 7 % 1000000 = 49.
- counter = 3: 49 * 7 % 1000000 = 343.

Mã giả:

```text
HÀM otp_value_v1(seed, counter, mod):
    NẾU counter = 0:
        TRẢ VỀ 1 chia lấy dư mod

    result = otp_value_v1(seed, counter - 1, mod)

    TRẢ VỀ (result * seed) chia lấy dư mod
```

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:

1. Bài toán con là gì?
2. Điều kiện dừng là gì? Khi counter = 0, trả về 1 % mod.
3. Kết quả bài toán lớn được tạo từ bài toán con như thế nào?

* Với counter = n, có tổng cộng n + 1 lời gọi hàm, bao gồm cả lời gọi tại counter = 0.

## 3. Giải pháp 2

Ý tưởng: Liên tục chia đôi bộ đếm. Nếu bộ đếm lẻ, nhân kết quả hiện tại với cơ số, sau đó bình phương cơ số và lấy phần dư cho mod

Minh họa trên ví dụ ở mục 1:
Ban đầu:
- result = 1
- base = 7
- counter = 3

| Vòng | Counter | Result | Base bình phương |
|---|---|---|---|
| 1 | 3 | 7 | 49 |
| 2 | 1 | 343 |	2401 |

Sau vòng 2, counter bằng 0 nên dừng.

Mã giả:

```text
HÀM otp_value_v2(seed, counter, mod):
    result = 1 chia lấy dư mod
    base = seed chia lấy dư mod

    TRONG KHI counter > 0:
        NẾU counter là số lẻ:
            result = result * base chia lấy dư mod

        base = base * base chia lấy dư mod
        counter = counter chia nguyên cho 2

    TRẢ VỀ result
```

Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất:

1. Bài toán con là gì?
2. Điều kiện dừng là gì?
3. Kết quả bài toán lớn được tạo từ bài toán con như thế nào?
- Đây là giải pháp sử dụng vòng lặp, không phải đệ quy nên không có call stack tăng theo bộ đếm.

## 4. Đo thời gian và số lời gọi

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| 100 | 6.21001236140728e-05 | 2.778000198304653e-06 | 101 | 1 |
| 200 | 6.970018148422241e-05 | 3.772199619561434e-06 | 201 | 1 |
| 400 | 0.00016520032659173012 | 4.104499705135822e-06 | 401 | 1 |
| 800 | 0.0002212999388575554 | 2.9021999798715113e-06 | 801 | 1 |

Phiên bản Python và máy đo: 3.12.10 - Windows-11-10.0.26300-SP0

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n) | O(log n) |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(n) | O(1) |
| Kết quả đo | Thời gian tăng khi counter tăng | Thời gian tăng rất chậm khi counter tăng |
| Dễ đọc, dễ bảo trì | Dễ hiểu nhưng dễ gặp lỗi đệ quy sâu | Dễ đọc, sử dụng vòng lặp và phép chia đôi |
| Phù hợp với bối cảnh | Không phù hợp với bộ đếm lớn | Phù hợp với thiết bị có bộ xử lý yếu và bộ đếm lớn |

Giải pháp được chọn và lý do: Chọn giải pháp 2 – Lũy thừa modulo bằng bình phương và nhân để sử dụng trong hàm otp_message.

Lý do:

1. Có độ phức tạp thời gian O(log n), nhanh hơn đáng kể so với O(n) của giải pháp đệ quy.
2. Không sử dụng đệ quy nên không gặp lỗi RecursionError khi bộ đếm lên đến 1 tỷ.
3. Chỉ sử dụng bộ nhớ phụ O(1), phù hợp với thiết bị có tài nguyên hạn chế.
4. Trong mỗi bước đều lấy phần dư sau phép nhân, giúp hạn chế kích thước số trung gian.
5. Đáp ứng yêu cầu tính mã xác thực nhanh cho cả bộ đếm nhỏ và bộ đếm lớn.

## 6. Chạy tay

| Lời gọi / vòng | Giải pháp 1 (đệ quy) | Giải pháp 2 (bình phương và nhân) |
|---|---|---|
| Ban đầu | `counter = 13` | `result = 1`, `base = 3`, `counter = 13` |
| 1 | `counter = 0` -> trả về `1` | `result = 3`, `base = 9`, `counter = 6` |
| 2 | `counter = 1` -> `1 × 3 = 3` | `result = 3`, `base = 81`, `counter = 3` |
| 3 | `counter = 2` -> `3 × 3 = 9` | `result = 243`, `base = 561`, `counter = 1` |
| 4 | `counter = 3` -> `9 × 3 = 27` | `result = 323`, `base = 721`, `counter = 0` |
| 5 | `counter = 4` -> `27 × 3 = 81` | Kết thúc |
| 6 | `counter = 5` -> `81 × 3 = 243` |  |
| 7 | `counter = 6` -> `243 × 3 = 729` |  |
| 8 | `counter = 7` -> `729 × 3 % 1000 = 187` |  |
| 9 | `counter = 8` -> `187 × 3 % 1000 = 561` |  |
| 10 | `counter = 9` -> `561 × 3 % 1000 = 683` |  |
| 11 | `counter = 10` -> `683 × 3 % 1000 = 49` |  |
| 12 | `counter = 11` -> `49 × 3 = 147` |  |
| 13 | `counter = 12` -> `147 × 3 = 441` |  |
| 14 | `counter = 13` -> `441 × 3 % 1000 = 323` |  |
| **Kết quả** | **323** | **323** |

Tổng số phép nhân: giải pháp 1: 13, giải pháp 2: 7