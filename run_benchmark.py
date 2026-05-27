from benchmark.config import OUTPUT_DIR, DATA_ROOT_DIR
from benchmark.loader import load_integrated_data
from benchmark.visualizer import (
    plot_log_convergence,
    plot_dual_y_maturity,
    plot_stacked_soft_decomposition,
    plot_total_penalty_vs_generations,
    plot_all_in_one,
    plot_complexity_comparison
)

def main():
    print("=" * 85)
    print("BẮT ĐẦU CHẠY PHÂN TÍCH TỐI ƯU DI TRUYỀN (NSGA-II)")
    print("=" * 85)
    
    integrated_data = load_integrated_data()
    
    if not integrated_data:
        print(f"[LỖI] Không tìm thấy dữ liệu tại: {DATA_ROOT_DIR}")
        return
        
    print(f"[THÀNH CÔNG] Đã nạp {len(integrated_data)} cấu hình.")
    
    # Ưu tiên chọn các cấu hình tốt nhất đã biết, nếu không có sẽ lấy cấu hình cuối cùng trong danh sách
    best_config = None
    for cfg in ['200_900', '300_900', '500_900', '1100_100']:
        if cfg in integrated_data:
            best_config = cfg
            break
            
    if not best_config:
        best_config = list(integrated_data.keys())[-1]
        
    print(f"[THÔNG TIN] Cấu hình tiêu biểu được chọn: {best_config}")
    
    # Xuất các biểu đồ phân tích thành phần
    print("\n[TIẾN TRÌNH 1/3] Đang xuất 4 biểu đồ riêng lẻ...")
    plot_log_convergence(integrated_data)
    plot_total_penalty_vs_generations(integrated_data)
    plot_dual_y_maturity(integrated_data)
    plot_stacked_soft_decomposition(integrated_data)
    
    # Xuất biểu đồ tổng hợp
    print("[TIẾN TRÌNH 2/3] Đang tạo biểu đồ tổng hợp 4-in-1...")
    plot_all_in_one(integrated_data, best_config_name=best_config)

    # Xuất biểu đồ so sánh độ phức tạp
    print("[TIẾN TRÌNH 3/3] Đang tạo biểu đồ so sánh độ phức tạp ILP vs NSGA-II...")
    plot_complexity_comparison()
    
    print("\n" + "=" * 85)
    print(f"[HOÀN TẤT] Toàn bộ biểu đồ đã được lưu tại: {OUTPUT_DIR}/")
    print("=" * 85)

if __name__ == "__main__":
    main()