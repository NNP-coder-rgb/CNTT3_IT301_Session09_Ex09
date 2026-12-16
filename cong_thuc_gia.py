"""Tính giá khuyến mãi theo công thức hậu tố của bộ phận marketing Tiki."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 225000 thành "225.000"."""
    sign = "-" if amount < 0 else ""
    return sign + f"{abs(amount):,}".replace(",", ".")


OPS = "+-*/"


def evaluate(formula):
    """Giá trị số nguyên của công thức hậu tố; công thức sai báo ValueError với thông báo đúng đặc tả."""
    tokens = formula.split()
    if not tokens:
        raise ValueError("Công thức rỗng")

    stack = []  # Ngăn xếp dùng list: append() và pop() đều O(1)
    for token in tokens:  # Duyệt tuyến tính từng phần tử: O(n)
        if len(token) == 1 and token in OPS:
            if len(stack) < 2:
                raise ValueError(f"Thiếu số cho phép tính {token}")
            right = stack.pop()  # Số lấy ra trước là toán hạng bên phải
            left = stack.pop()
            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            else:
                if right == 0:
                    raise ValueError("Chia cho 0")
                stack.append(left // right)
        else:
            digits = token[1:] if token.startswith("-") else token
            if digits.isascii() and digits.isdigit():
                stack.append(int(token))
            else:
                raise ValueError(f"Ký hiệu không hợp lệ: {token}")

    if len(stack) != 1:
        raise ValueError("Thừa số, công thức chưa hoàn chỉnh")
    return stack[0]


def price_message(formula):
    """Dòng hiển thị cho người duyệt khuyến mãi."""
    try:
        return f"Giá: {money(evaluate(formula))}đ"
    except ValueError as err:
        return f"Lỗi công thức: {err}"


if __name__ == "__main__":
    for formula in ("120000 2 * 15000 -", "500000 500000 10 * 100 / -", "  99000   ",
                    "120000 * 2", "120000 2 3 *", "100000 0 /", "120000 2 x", "", "5000 8000 -"):
        print(f"{formula!r:32} -> {price_message(formula)}")
