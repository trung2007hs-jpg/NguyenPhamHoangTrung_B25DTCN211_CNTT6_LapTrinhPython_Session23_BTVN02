import os

def safe_create_dir(path):
    """
    Kiểm tra an toàn cấu trúc thư mục, nếu chưa tồn tại mới tiến hành tạo.
    Tự động bỏ qua nếu thư mục đã có sẵn để tránh gây sập ứng dụng (FileExistsError).
    """
    if not os.path.exists(path):
        os.makedirs(path)
        return True
    return False