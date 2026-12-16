# Phân tích và thiết kế: công thức giá hậu tố

## 1. Input / Output

| Hàm             | Đầu vào (kiểu dữ liệu)      | Trả về khi hợp lệ                              | Lỗi / trả về trong các bẫy                                                                                                                                                     |
| --------------- | --------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `evaluate`      | `formula` (`str`)           | Giá trị biểu thức (`int`), chia `/` làm tròn xuống | Báo `ValueError`:<br>- Rỗng/toàn khoảng trắng: `Công thức rỗng`<br>- Thiếu toán hạng: `Thiếu số cho phép tính <op>`<br>- Còn >1 số cuối cùng: `Thừa số, công thức chưa hoàn chỉnh`<br>- Chia 0: `Chia cho 0`<br>- Token lạ (`x`, `12a`, `1.5`, `^`...): `Ký hiệu không hợp lệ: <token>` |
| `price_message` | `formula` (`str`)           | `Giá: <money(kết quả)>đ` (`str`), vd `Giá: 225.000đ` | Bắt `ValueError` từ `evaluate` và trả về `Lỗi công thức: <thông báo>` (`str`)                                                                                                  |

## 2. Chạy tay 500000 500000 10 * 100 / -

| Phần tử  | Ngăn xếp sau phần tử           |
| -------- | ------------------------------ |
| `500000` | `[500000]`                     |
| `500000` | `[500000, 500000]`             |
| `10`     | `[500000, 500000, 10]`         |
| `*`      | `[500000, 5000000]`            |
| `100`    | `[500000, 5000000, 100]`       |
| `/`      | `[500000, 50000]`              |
| `-`      | `[450000]`                     |

Kết quả cuối cùng: `450000`.

## 3. Vị trí phát hiện từng loại lỗi

1. **Rỗng:** Ngay sau `tokens = formula.split()`, nếu `not tokens` → `ValueError("Công thức rỗng")`.
2. **Thiếu số:** Trong vòng lặp, khi gặp phép tính (`+`, `-`, `*`, `/`) mà `len(stack) < 2` → `ValueError(f"Thiếu số cho phép tính {token}")`.
3. **Chia cho 0:** Trong vòng lặp, khi gặp `/` và `right == 0` (sau khi `pop` toán hạng phải) → `ValueError("Chia cho 0")`.
4. **Ký hiệu lạ:** Trong vòng lặp, khi phần tử không phải phép tính và không phải số nguyên hợp lệ (chỉ gồm chữ số ASCII, có thể có 1 dấu `-` liền trước) → `ValueError(f"Ký hiệu không hợp lệ: {token}")`.
5. **Thừa số:** Sau khi duyệt hết mọi phần tử, nếu `len(stack) != 1` → `ValueError("Thừa số, công thức chưa hoàn chỉnh")`.

## 4. Thứ tự hai số

- Trong dạng hậu tố `a b op`, số bên trái `a` được `push` trước, số bên phải `b` được `push` sau nên nằm ở đỉnh ngăn xếp. Theo nguyên tắc **LIFO**, lần `pop()` đầu tiên lấy ra `b` (số bên phải), lần `pop()` thứ hai lấy ra `a` (số bên trái).
- Nếu nhầm thứ tự (tính `right - left` hoặc `right // left`), phép trừ và phép chia bị sai kết quả vì không có tính giao hoán (vd: `10 3 -` thành `-7` thay vì `7`; `10 3 /` thành `0` thay vì `3`; `0 5 /` bị báo nhầm `Chia cho 0`).
- **Chuyển `(120000 - 15000) * 2` sang hậu tố:** `120000 15000 - 2 *`. Kiểm tra bằng hàm: `evaluate("120000 15000 - 2 *") = 210000` (`Giá: 210.000đ`).

## 5. Bộ dữ liệu thử

| Công thức                                      | Kết quả mong đợi                                                | Kết quả chạy thật                                               |
| ---------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------- |
| `10 3 -` (Bẫy 1: thứ tự trừ)                   | `7` (`Giá: 7đ`)                                                 | `7` (`Giá: 7đ`)                                                 |
| `10 3 /` (Bẫy 1: thứ tự chia)                  | `3` (`Giá: 3đ`)                                                 | `3` (`Giá: 3đ`)                                                 |
| `"   7   -2   * "` (Bẫy 2: khoảng trắng, số âm) | `-14` (`Giá: -14đ`)                                             | `-14` (`Giá: -14đ`)                                             |
| `120000 * 2` (Bẫy 3: thiếu số)                 | `Lỗi công thức: Thiếu số cho phép tính *`                       | `Lỗi công thức: Thiếu số cho phép tính *`                       |
| `120000 2 3 *` (Bẫy 3: thừa số)                | `Lỗi công thức: Thừa số, công thức chưa hoàn chỉnh`             | `Lỗi công thức: Thừa số, công thức chưa hoàn chỉnh`             |
| `100000 0 /` (Bẫy 4: chia cho 0)               | `Lỗi công thức: Chia cho 0`                                     | `Lỗi công thức: Chia cho 0`                                     |
| `120000 2 x` (Bẫy 4: ký hiệu lạ)               | `Lỗi công thức: Ký hiệu không hợp lệ: x`                        | `Lỗi công thức: Ký hiệu không hợp lệ: x`                        |
| `"   "` (công thức rỗng)                       | `Lỗi công thức: Công thức rỗng`                                 | `Lỗi công thức: Công thức rỗng`                                 |
| `"1 " + "1 + " * 50000` (Bẫy 5: 100.001 pt)    | `50001` (`Giá: 50.001đ`)                                        | `50001` (`Giá: 50.001đ`)                                        |
| `120000 15000 - 2 *` (chuyển từ trung tố)      | `210000` (`Giá: 210.000đ`)                                      | `210000` (`Giá: 210.000đ`)                                      |

## 6. Độ phức tạp

- **Thời gian:** **O(n)** với `n` là số phần tử của công thức — tách chuỗi và duyệt từng phần tử đúng một lần; mỗi bước `append()`, `pop()` trên `list` và phép toán đều **O(1)**.
- **Bộ nhớ phụ:** **O(n)** để lưu danh sách `tokens` và ngăn xếp `stack`.
- **Trường hợp xấu nhất của độ cao ngăn xếp:** **O(n)**. Với công thức hợp lệ có `n` phần tử (gồm `(n + 1) / 2` số đứng liên tiếp trước `(n - 1) / 2` phép tính, vd `1 1 ... 1 + + ... +`), ngăn xếp đạt độ cao tối đa **`(n + 1) / 2`**; nếu công thức sai chỉ toàn số thì lên tới **`n`**.
