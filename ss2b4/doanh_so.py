"""Nghiệp vụ bảng doanh số nhân viên của Thế Giới Di Động (TGDĐ).

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng nhân viên mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV01 | Nguyễn Hải | 120 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def _parse_positive_int(text, message):
    """Chuyển chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    raw_text = str(text).strip()
    if isinstance(text, bool) or not raw_text.isdigit() or int(raw_text) == 0:
        raise ValueError(message)
    return int(raw_text)


def find_staff(staff, code):
    """Tìm nhân viên theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không thấy trả None."""
    clean_code = str(code).strip().upper()
    for employee in staff:
        if employee[0].strip().upper() == clean_code:
            return employee
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên có mã code, trả về dòng nhân viên sau cập nhật.
    Lỗi (bảng giữ nguyên): "Không có nhân viên <MÃ>", "Doanh số phải là số nguyên dương"."""
    clean_code = str(code).strip().upper()
    employee = find_staff(staff, clean_code)
    if employee is None:
        raise ValueError(f"Không có nhân viên {clean_code}")

    amount = _parse_positive_int(amount_text, "Doanh số phải là số nguyên dương")
    employee[2] += amount
    return employee


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc theo mã, trả về dòng nhân viên vừa xóa.
    Không thấy báo ValueError("Không có nhân viên <MÃ>")."""
    clean_code = str(code).strip().upper()
    for index, employee in enumerate(staff):
        if employee[0].strip().upper() == clean_code:
            return staff.pop(index)
    raise ValueError(f"Không có nhân viên {clean_code}")


def ranking(staff):
    """Trả về list xếp hạng doanh số giảm dần; bằng nhau giữ thứ tự trong bảng; không đổi thứ tự staff."""
    return sorted(staff, key=lambda employee: employee[2], reverse=True)


def best_and_worst(staff):
    """Tìm (cao nhất, thấp nhất) trong một lượt duyệt; bằng nhau lấy người đứng trước; bảng rỗng trả (None, None)."""
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]

    for employee in staff[1:]:
        if employee[2] > best[2]:
            best = employee
        if employee[2] < worst[2]:
            worst = employee

    return best, worst


def count_kpi(staff, target_text):
    """Đếm số nhân viên có doanh số >= ngưỡng KPI; ngưỡng sai báo ValueError("Ngưỡng KPI phải là số nguyên dương")."""
    target = _parse_positive_int(target_text, "Ngưỡng KPI phải là số nguyên dương")
    count = 0
    for employee in staff:
        if employee[2] >= target:
            count += 1
    return count


def average_sales(staff):
    """Doanh số trung bình (float) của bảng; bảng rỗng trả None."""
    if not staff:
        return None

    total = 0
    for employee in staff:
        total += employee[2]
    return total / len(staff)