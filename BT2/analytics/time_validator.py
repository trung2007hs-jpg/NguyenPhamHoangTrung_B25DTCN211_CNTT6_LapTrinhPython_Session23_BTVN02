from datetime import datetime

def parse_and_inspect_date(date_str):
    """
    Chuyển đổi chuỗi ngày tháng sang đối tượng datetime.
    Sử dụng try-except để bẫy lỗi các ngày không tồn tại (Ví dụ: 31/06).
    Trả về đối tượng datetime nếu hợp lệ, trả về None nếu thất bại.
    """
    time_format = "%Y-%m-%d"
    try:
        valid_date = datetime.strptime(date_str, time_format)
        return valid_date
    except ValueError:
        return None