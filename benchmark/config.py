import os

# Thư mục gốc chứa tập hợp các thư mục con cấu hình (D:\data)
DATA_ROOT_DIR = r"D:\data"

# Cấu hình thư mục xuất biểu đồ đầu ra (sẽ tự tạo thư mục outputs ngang hàng với run_benchmark.py)
OUTPUT_DIR = "outputs"

# Đảm bảo thư mục đầu ra luôn tồn tại
os.makedirs(OUTPUT_DIR, exist_ok=True)