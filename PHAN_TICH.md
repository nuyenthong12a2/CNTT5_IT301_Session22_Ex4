# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các mã | Không có | `<số thứ tự>. <mã>`, cuối cùng `Có <n> mã` | |
| 2. Kiểm tra lô | Chuỗi các mã, cách nhau bằng dấu phẩy | `Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>)` hoặc `Lô <n> mã: không có mã lặp` | `Lỗi: Lô không có mã nào`, `Lỗi: Mã đơn không hợp lệ: <mã>` |
| 3. Nhập lô | Chuỗi các mã | `Đã nhập <a> mã, bỏ <b> mã trùng`; nếu `b > 0` thêm `Mã bị bỏ: <danh sách>` | Như chức năng 2; lô có một mã sai thì không nhập mã nào |
| 4. Tra một mã | Một mã (chuỗi) | `Mã <mã> ở vị trí <k>` hoặc `Chưa có mã <mã>` | `Lỗi: Mã đơn không hợp lệ: <mã>` |
| 5. Thoát | Không có | `Hệ thống có <n> mã. Tạm biệt!` | |
| Menu | Lựa chọn (chuỗi) | Chạy chức năng 1 đến 5 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Mã được chuẩn hóa trước khi so sánh, nên ` ah000201 ` và `AH000201` là một mã. Phần rỗng giữa hai dấu phẩy được bỏ qua.

## 2. Luồng chương trình

1. Tạo `stock` từ `make_stock()`, rồi tạo `known` và `positions` từ `stock`.
2. In menu, đọc lựa chọn.
3. Chạy chức năng tương ứng. Lỗi dữ liệu thì in `Lỗi: <thông báo>`.
4. Chọn 5 thì in số mã, chào và dừng; ngược lại quay về bước 2.

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

- **B1.** Tạo từ điển rỗng `first_seen` (mã → vị trí lần đầu).
- **B2.** Lấy mã tiếp theo và vị trí `j` (tính từ 1). Hết mã thì trả `None`.
- **B3.** Nếu mã đã có trong `first_seen` thì trả `(first_seen[mã], j)`.
- **B4.** Ghi `first_seen[mã] = j`, quay lại B2.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["first_seen = {}"]
    B --> C{"Còn mã?"}
    C -- Không --> D([Trả None])
    C -- Có --> E["Lấy mã và vị trí j"]
    E --> F{"Mã có trong first_seen?"}
    F -- Có --> G(["Trả (first_seen[mã], j)"])
    F -- Không --> H["first_seen[mã] = j"]
    H --> C
```

Chạy tay với lô `AH000201, AH000202, AH000203, AH000202, AH000201`:

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---|---|---|---|
| 1 | AH000201 | Chưa | {201: 1} |
| 2 | AH000202 | Chưa | {201: 1, 202: 2} |
| 3 | AH000203 | Chưa | {201: 1, 202: 2, 203: 3} |
| 4 | AH000202 | Rồi, ở vị trí 2 | Dừng, trả (2, 4) |

(Trong bảng, `201` là viết tắt của `AH000201`.) Mã thứ 5 cũng lặp, nhưng lần lặp gặp đầu tiên là mã thứ 4.

## 4. Ba cấu trúc dữ liệu song song

| Cấu trúc | Kiểu | Dùng để |
|---|---|---|
| `stock` | list | Giữ thứ tự nhập, in danh sách |
| `known` | set | Kiểm tra mã đã có chưa, trung bình O(1) |
| `positions` | dict | Tra vị trí của một mã, trung bình O(1) |

Khi thêm một mã, cả ba phải được cập nhật. `import_batch` cập nhật `stock` và `known`, còn `main.py` cập nhật `positions` cho các mã vừa thêm.

## 5. Số phép so và Big-O

Với lô `n` = 200.000 mã không lặp:

| Cách | Số lần so hoặc tra | Big-O |
|---|---|---|
| So từng cặp | n(n - 1)/2 = **19.999.900.000** phép so | O(n²) |
| Dùng từ điển | **200.000** lần tra | O(n) trung bình |

Nhập lô `m` mã vào hệ thống đã có `s` mã: nếu tra trong list thì O(m × (s + m)); nếu tra trong set thì O(m) trung bình. Đổi lại, set và dict tốn thêm O(s + m) bộ nhớ.