import os

def create_log_dir(dir_name: str) -> None:
    """
    Kiểm tra an toàn và tạo thư mục nếu chưa tồn tại, tránh lỗi FileExistsError.
    """
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)