import os
import re
import pandas as pd
from .config import DATA_ROOT_DIR

# Biểu thức chính quy (Regex) để trích xuất dữ liệu từ file văn bản
SCORE_PATTERN = re.compile(r'(RB\d+_\w+)\s*\|\s*Phạt:\s*([\d\.]+)\s*điểm')
LOG_PATTERN = re.compile(r'^\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([\d\.E\+\-]+)\s*\|\s*([\d\.E\+\-]+)')
TOTAL_SCORE_PATTERN = re.compile(r'BENCHMARK SCORE\):\s*([\d\.]+)')

def parse_txt_log(file_path):
    """
    Đọc và phân tích file log tiến trình của NSGA-II.
    Trích xuất các chỉ số: Số thế hệ (n_gen), Số nghiệm Pareto (n_nds), Lỗi trung bình (cv_avg).
    """
    data = []
    if not os.path.exists(file_path): 
        return None
        
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            match = LOG_PATTERN.match(line)
            if match:
                data.append([
                    int(match.group(1)),   # n_gen
                    float(match.group(5)), # cv_avg
                    int(match.group(3))    # n_nds
                ])
                
    if not data: 
        return None
    return pd.DataFrame(data, columns=['n_gen', 'cv_avg', 'n_nds'])

def parse_benchmark_scores(file_path):
    """
    Đọc và phân tích file Benchmark Log.
    Trích xuất điểm phạt của từng ràng buộc (RB) và tính tổng điểm.
    """
    scores = {}
    total_val = 0.0
    if not os.path.exists(file_path): 
        return scores, total_val
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            match = SCORE_PATTERN.search(line)
            if match:
                val = float(match.group(2).strip())
                scores[match.group(1)] = val
                total_val += val
                
    return scores, total_val

def load_integrated_data():
    """
    Quét toàn bộ thư mục dữ liệu, nạp và tổng hợp log của tất cả các cấu hình thử nghiệm.
    Trả về một từ điển chứa DataFrame tiến trình và điểm số Benchmark của từng cấu hình.
    """
    integrated_data = {}
    if not os.path.exists(DATA_ROOT_DIR): 
        return integrated_data

    categories = [
        'RB4_CongBang', 'RB6_KhoangCach', 'RB7_CongBangKhoangCach', 
        'RB8_NhieuCaCungNgayKhacCoSo', 'RB9_NghiNgoiChuaDu'
    ]
    
    # Duyệt qua các thư mục con có định dạng tên là 'so_vong_lap_so_ca_the' (VD: 200_100)
    for folder_name in os.listdir(DATA_ROOT_DIR):
        folder_path = os.path.join(DATA_ROOT_DIR, folder_name)
        if os.path.isdir(folder_path) and re.match(r'^\d+_\d+$', folder_name):
            txt_file, bench_file = None, None
            
            for f in os.listdir(folder_path):
                if f.endswith('.txt') and 'Benchmark' not in f: 
                    txt_file = os.path.join(folder_path, f)
                elif 'Benchmark_Log' in f: 
                    bench_file = os.path.join(folder_path, f)
            
            df_log = parse_txt_log(txt_file) if txt_file else None
            bench_scores, total_score_from_file = parse_benchmark_scores(bench_file)
            
            if df_log is not None:
                actual_max_gen = int(df_log['n_gen'].max())
                integrated_data[folder_name] = {
                    'log_df': df_log,
                    'scores': bench_scores,
                    'total_score': total_score_from_file,
                    'actual_gen': actual_max_gen
                }
                
    return integrated_data