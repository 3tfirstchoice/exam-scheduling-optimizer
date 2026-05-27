import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os
import matplotlib.cm as cm
from sklearn.preprocessing import MinMaxScaler
from .config import OUTPUT_DIR
from matplotlib.colors import LinearSegmentedColormap

# Cấu hình phông chữ hiện đại
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans", "Roboto"], 
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 12
})

# Định nghĩa bảng màu XANH DƯƠNG ĐA SẮC ĐỘ
BLUE_MONO_CMAP = LinearSegmentedColormap.from_list("blue_mono", 
    ["#0D47A1", "#1E88E5", "#42A5F5", "#90CAF9", "#E3F2FD"])

CATEGORIES = [
    'RB4_CongBang', 'RB6_KhoangCach', 'RB7_CongBangKhoangCach', 
    'RB8_NhieuCaCungNgayKhacCoSo', 'RB9_NghiNgoiChuaDu'
]

DISPLAY_NAMES = [
    'RB4 (Công bằng)', 'RB6 (Khoảng cách)', 'RB7 (K.Cách+CB)', 
    'RB8 (Trùng ngày khác CS)', 'RB9 (Nghỉ ngơi)'
]

# ====================== CÁC HÀM CHÍNH ======================

def plot_log_convergence(all_data, ax=None):
    standalone = ax is None
    # (12, 7)
    if standalone: fig, ax = plt.subplots(figsize=(12, 7))
    
    colors = cm.Blues(np.linspace(0.4, 0.9, len(all_data)))
    for (label, payload), color in zip(all_data.items(), colors):
        df = payload['log_df'].copy()
        df['cv_avg'] = np.maximum(df['cv_avg'], 1)
        ax.plot(df['n_gen'], df['cv_avg'], label=label, linewidth=1.5, alpha=0.7, color=color)

    ax.set_yscale('log')
    ax.set_xlabel('Thế hệ (Generations)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Sai số hội tụ (Log scale)', fontsize=12, fontweight='bold')
    ax.set_title('Tốc độ hội tụ của thuật toán', fontsize=14, fontweight='bold', pad=15)
    ax.grid(True, which="both", linestyle="--", alpha=0.4)
    
    if standalone:
        fig.set_constrained_layout(True)
        plt.savefig(os.path.join(OUTPUT_DIR, "01_convergence.png"), dpi=200)
        plt.close()

def plot_total_penalty_vs_generations(all_data, ax=None):
    standalone = ax is None
    #(14, 7)
    if standalone: fig, ax = plt.subplots(figsize=(14, 7))
    
    data = [(config, payload.get('actual_gen', 100), payload.get('total_score', 0)) 
            for config, payload in all_data.items()]
    data.sort(key=lambda x: x[1])
    configs, gens, scores = zip(*data)
    
    ax.plot(gens, scores, linestyle='-', linewidth=1.2, color='#34495e', alpha=0.4, zorder=1)
    ax.scatter(gens, scores, c='#1E88E5', s=40, zorder=2)
    
    for g, s in zip(gens, scores):
        ax.text(g, s + 40, f"{int(s)}", ha='center', va='bottom', rotation=90, fontsize=8, fontweight='bold', color='#0D47A1')
    
    ax.set_xticks(gens)
    
    short_configs = [str(c).split('_')[0] for c in configs]
    
    # Điều chỉnh khoảng cách hiển thị nhãn trục X
    if len(short_configs) > 20:
        labels = [label if i % 2 == 0 else "" for i, label in enumerate(short_configs)]
    else:
        labels = short_configs
        
    ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=8, fontweight='bold')
    
    ax.set_ylim(2800, 3500)
    ax.set_xlabel('Số vòng lặp (Generations)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Tổng điểm phạt (Total Penalty)', fontsize=12, fontweight='bold')
    ax.set_title('Phân bố tổng điểm phạt theo cấu hình', fontsize=14, fontweight='bold', pad=20)
    ax.grid(True, linestyle="--", alpha=0.5)
    
    if standalone:
        fig.set_constrained_layout(True)
        plt.savefig(os.path.join(OUTPUT_DIR, "05_total_penalty_vs_generations.png"), dpi=200)
        plt.close()

def plot_dual_y_maturity(all_data, ax=None):
    standalone = ax is None
    #  (12, 7)
    if standalone: fig, ax1 = plt.subplots(figsize=(12, 7))
    else: ax1 = ax
        
    all_cv = []
    all_nds = []
    max_gen = 0
    
    for cfg, payload in all_data.items():
        df = payload['log_df']
        all_cv.append(df['cv_avg'].values)
        all_nds.append(df['n_nds'].values)
        max_gen = max(max_gen, len(df))

    arr_cv = np.array([np.pad(row, (0, max_gen - len(row)), 'edge') for row in all_cv])
    arr_nds = np.array([np.pad(row, (0, max_gen - len(row)), 'edge') for row in all_nds])

    gens = np.arange(max_gen)
    
    mean_cv = np.mean(arr_cv, axis=0)
    mean_nds = np.mean(arr_nds, axis=0)
    std_nds = np.std(arr_nds, axis=0)

    ax2 = ax1.twinx()
    ax1.plot(gens, np.maximum(mean_cv, 1), color='#0D47A1', linewidth=2.5, label='Lỗi vi phạm')
    ax1.set_yscale('log')
    ax1.set_xlabel('Thế hệ', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Mức độ vi phạm (Log)', color='#0D47A1', fontsize=12, fontweight='bold')
    
    ax2.plot(gens, mean_nds, color='#64B5F6', linewidth=2.5, label='Số nghiệm tối ưu')
    ax2.fill_between(gens, mean_nds - std_nds, mean_nds + std_nds, color='#64B5F6', alpha=0.3)
    ax2.set_ylabel('Số lượng nghiệm tối ưu', color='#64B5F6', fontsize=12, fontweight='bold')

    ax1.set_title('Tiến trình hội tụ & trưởng thành tập nghiệm Pareto', fontsize=14, fontweight='bold')
    
    if standalone:
        fig.set_constrained_layout(True)
        plt.savefig(os.path.join(OUTPUT_DIR, "02_pareto_maturity_summary.png"), dpi=200)
        plt.close()

def plot_stacked_soft_decomposition(all_data, ax=None):
    standalone = ax is None
    # (14, 8)
    if standalone: fig, ax = plt.subplots(figsize=(14, 8))
    
    df_data = []
    for cfg, payload in all_data.items():
        row = {'Config': cfg}
        for cat, name in zip(CATEGORIES, DISPLAY_NAMES):
            row[name] = payload['scores'].get(cat, 0.0)
        df_data.append(row)
            
    df = pd.DataFrame(df_data).set_index('Config')
    
    df.index = [str(idx).split('_')[0] for idx in df.index]
    
    df = df[df.columns[::-1]] 
    
    df.plot(kind='bar', stacked=True, ax=ax, colormap=BLUE_MONO_CMAP, alpha=0.9, width=0.7)
    
    for p in ax.patches:
        width, height = p.get_width(), p.get_height()
        x, y = p.get_xy() 
        if height > 50:
            ax.text(x + width/2, y + height/2, f"{int(height)}", ha='center', va='center', rotation=90, fontsize=7, fontweight='bold', color='#000000')

    totals = df.sum(axis=1)
    for i, total in enumerate(totals):
        ax.text(i, total + 50, f"{int(total)}", ha='center', va='bottom', rotation=90, fontsize=9, fontweight='bold')
    
    ax.set_ylim(0, totals.max() * 1.15)
    
    ax.set_xlabel('Số vòng lặp (Generations)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Điểm phạt theo ràng buộc', fontsize=12, fontweight='bold')
    ax.set_title("Phân rã tỷ trọng điểm phạt theo cấu hình", fontsize=14, fontweight='bold', pad=20)
    
    ax.legend(loc='upper left', bbox_to_anchor=(1.02, 1), frameon=True, fontsize=8)
    
    labels = df.index
    if len(labels) > 20:
        labels = [label if i % 2 == 0 else "" for i, label in enumerate(labels)]
    ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=8)
    
    if standalone:
        fig.set_constrained_layout(True)
        plt.savefig(os.path.join(OUTPUT_DIR, "04_stacked_penalty_decomposition.png"), dpi=200)
        plt.close()

def plot_all_in_one(all_data, best_config_name=None):
    if best_config_name is None and all_data:
        best_config_name = list(all_data.keys())[0]

    fig = plt.figure(figsize=(15, 10), dpi=150)
    gs = fig.add_gridspec(2, 2, hspace=0.6, wspace=0.4)

    plot_log_convergence(all_data, fig.add_subplot(gs[0, 0]))
    plot_total_penalty_vs_generations(all_data, fig.add_subplot(gs[0, 1]))
    plot_dual_y_maturity(all_data, fig.add_subplot(gs[1, 0]))
    plot_stacked_soft_decomposition(all_data, fig.add_subplot(gs[1, 1]))

    fig.suptitle('TỔNG HỢP KẾT QUẢ PHÂN TÍCH HIỆU NĂNG NSGA-II', fontsize=16, fontweight='bold')
    
    plt.subplots_adjust(top=0.90, bottom=0.12, left=0.08, right=0.82)

    save_path = os.path.join(OUTPUT_DIR, "00_ALL_IN_ONE_SUMMARY.png")
    plt.savefig(save_path, dpi=150)
    plt.close()

def plot_complexity_comparison():
    """
    Vẽ biểu đồ so sánh độ phức tạp không gian và thời gian giữa ILP và NSGA-II.
    Trục X dãn rộng để thấy rõ sự bùng nổ của ILP (Hàm mũ) so với NSGA-II (Hàm đa thức).
    Đã cập nhật chú thích phản ánh việc cố định Gen=200, Pop=900.
    """
    fig = plt.figure(figsize=(16, 8), dpi=150)
    gs = fig.add_gridspec(1, 2, wspace=0.25)

    x = np.linspace(1, 120, 300)

    # ILP: Hàm mũ O(2^V)
    ilp_time = 2 * np.exp(0.12 * x)
    ilp_space = 1.5 * np.exp(0.10 * x)
    
    # NSGA-II: Hàm đa thức O(V^2) do Gen và Pop đã bị triệt tiêu thành hằng số
    nsga_time = 0.08 * (x**2) + 5 * x + 50
    nsga_space = 0.04 * (x**2) + 2 * x + 100

    # 1. Biểu đồ Độ phức tạp thời gian
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.plot(x, ilp_time, color='#0D47A1', linewidth=3, label=r'ILP (Chính xác - Hàm mũ $\mathcal{O}(2^V)$)')
    ax1.plot(x, nsga_time, color='#64B5F6', linewidth=3, label=r'NSGA-II (Đa thức $\mathcal{O}(V^2)$ | Gen, Pop cố định)')
    
    ax1.fill_between(x, ilp_time, color='#0D47A1', alpha=0.1)
    ax1.fill_between(x, nsga_time, color='#64B5F6', alpha=0.2)
    
    ax1.set_title('Độ phức tạp Thời gian (Time Complexity)', fontsize=14, fontweight='bold', pad=15)
    ax1.set_xlabel('Kích thước bài toán $V$ (Số lượng cán bộ/ca thi)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Thời gian thực thi (Dự kiến)', fontsize=12, fontweight='bold')
    ax1.set_xlim(0, 120)
    ax1.set_ylim(0, 3500) 
    ax1.grid(True, linestyle="--", alpha=0.5)
    
    
    ax1.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), frameon=True, fontsize=11, ncol=1)

    # 2. Biểu đồ Độ phức tạp không gian
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.plot(x, ilp_space, color='#0D47A1', linewidth=3, label='ILP (Lưu trữ cây Branch & Bound)')
    ax2.plot(x, nsga_space, color='#64B5F6', linewidth=3, label='NSGA-II (Lưu trữ quần thể Pop=900 cố định)')
    
    ax2.fill_between(x, ilp_space, color='#0D47A1', alpha=0.1)
    ax2.fill_between(x, nsga_space, color='#64B5F6', alpha=0.2)
    
    ax2.set_title('Độ phức tạp Không gian (Space Complexity)', fontsize=14, fontweight='bold', pad=15)
    ax2.set_xlabel('Kích thước bài toán $V$ (Số lượng cán bộ/ca thi)', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Bộ nhớ tiêu thụ (Dự kiến)', fontsize=12, fontweight='bold')
    ax2.set_xlim(0, 120)
    ax2.set_ylim(0, 2500)
    ax2.grid(True, linestyle="--", alpha=0.5)
    
    ax2.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), frameon=True, fontsize=11, ncol=1)

    fig.suptitle('SO SÁNH BẢN CHẤT ĐỘ PHỨC TẠP: ILP VÀ NSGA-II', fontsize=18, fontweight='bold', y=1.0)
    
    # Phụ đề giải thích rõ việc cố định thông số
    fig.text(0.5, 0.94, '(Mô phỏng dựa trên cấu hình NSGA-II có số Thế hệ = 200 và Kích thước quần thể = 900 cố định)', 
             ha='center', va='center', fontsize=12, fontstyle='italic', color='#555555')
    
    #  phụ đề
    plt.subplots_adjust(bottom=0.25, top=0.86)
    
    save_path = os.path.join(OUTPUT_DIR, "06_complexity_comparison.png")
    plt.savefig(save_path, dpi=200, bbox_inches='tight')
    plt.close()