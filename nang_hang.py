"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}  # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    normalized = " ".join(text.strip().split()).lower()
    for tier in TIERS:
        if tier.lower() == normalized:
            return tier
    raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    norm_code = code.strip().upper()
    if not (len(norm_code) == 6 and norm_code.startswith("VN") and norm_code[2:].isdigit()):
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")

    for passenger in waitlist:
        if passenger[0] == norm_code:
            raise ValueError(f"Hành khách đã trong danh sách chờ: {norm_code}")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên hành khách không được để trống")

    valid_tier = check_tier(tier_text)

    points_str = points_text.strip()
    if not points_str.isdigit() or not (0 <= int(points_str) <= 10000000):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    points = int(points_str)

    time_str = time_text.strip()
    if not (len(time_str) == 5 and time_str[2] == ":" and time_str[:2].isdigit() and time_str[3:].isdigit()):
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    hour = int(time_str[:2])
    minute = int(time_str[3:])
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((norm_code, clean_name, valid_tier, points, time_str))
    return norm_code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    return sorted(waitlist, key=lambda r: (TIER_RANK[r[2]], -r[3], r[4], r[0]))


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    total = len(waitlist)
    if total == 0:
        raise ValueError("Danh sách chờ đang trống")

    seats_str = seats_text.strip()
    if not seats_str.isdigit() or not (1 <= int(seats_str) <= total):
        raise ValueError(f"Số ghế phải từ 1 đến {total}")
    k = int(seats_str)

    upgraded = priority_list(waitlist)[:k]
    upgraded_codes = {r[0] for r in upgraded}
    waitlist[:] = [r for r in waitlist if r[0] not in upgraded_codes]
    return upgraded