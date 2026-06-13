import math

def calculate_disk_blocks(size_bytes, block_size=4096):
    """
    Tính chính xác số khối phân vùng (Block) chiếm dụng trên ổ đĩa.
    Sử dụng toán học làm tròn lên (math.ceil) để tính đúng dung lượng thực tế.
    """
    if size_bytes <= 0:
        return 0
    return math.ceil(size_bytes / block_size)