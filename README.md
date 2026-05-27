# 📊 NSGA-II Exam Scheduling Analysis Toolkit

Phân hệ phân tích dữ liệu chuyên sâu cho bài toán tối ưu hóa lịch coi thi sử dụng thuật toán di truyền đa mục tiêu **NSGA-II** kết hợp kỹ thuật **Augmented Tchebycheff Scalarization**. Công cụ này tự động hóa quy trình hậu xử lý (post-processing), chuyển đổi các file log thô thành báo cáo trực quan chất lượng cao.

## 📑 Mục Tiêu Tối Ưu Hóa (Objectives)

Hệ thống đánh giá kết quả dựa trên 3 trụ cột toán học:

1.  **Min f1(x):** Vi phạm ràng buộc cứng (Trùng lịch, đổi cơ sở).
2.  **Min f2(x):** Độ lệch chuẩn tải trọng (Đảm bảo công bằng xã hội giữa các cán bộ).
3.  **Min f3(x):** Chỉ số sức khỏe (Hạn chế ca muộn cho cán bộ lớn tuổi).

## 🏗️ Cấu Trúc Hệ Thống

- `run_benchmark.py`: Entry point điều phối toàn bộ quy trình phân tích.
- `benchmark/loader.py`: Bộ nạp dữ liệu sử dụng Regex để trích xuất thông tin từ log tiến hóa và log điểm phạt.
- `benchmark/visualizer.py`: Công cụ vẽ biểu đồ chuyên nghiệp (Matplotlib/Seaborn).
- `benchmark/description.txt`: Mô tả mô hình toán học của hệ thống.
- `benchmark/config.py`: Quản lý đường dẫn và cấu hình môi trường.

## 📥 Yêu Cầu Dữ Liệu Đầu Vào

Dữ liệu phải được đặt trong thư mục `D:\data\`. Mỗi cấu hình thử nghiệm nằm trong một thư mục con định dạng `{Population}_{Generations}` (VD: `200_900`).
Mỗi thư mục con cần chứa:

1.  **File Log tiến hóa (`.txt`):** Chứa ma trận 5 cột: `n_gen | n_eval | n_nds | cv_min | cv_avg`.
2.  **File `Benchmark_Log.txt`:** Chứa chi tiết điểm phạt của các ràng buộc mềm:
    - `RB4_CongBang`: Tải trọng công việc.
    - `RB6_KhoangCach`: Di chuyển giữa các ca.
    - `RB7_CongBangKhoangCach`: Tổng hợp khoảng cách và công bằng.
    - `RB8_NhieuCaCungNgayKhacCoSo`: Vi phạm di chuyển liên cơ sở trong ngày.
    - `RB9_NghiNgoiChuaDu`: Vi phạm thời gian hồi sức giữa các ca.

## 🚀 Hướng Dẫn Sử Dụng

1.  Cài đặt thư viện cần thiết:
    ```bash
    pip install matplotlib pandas numpy scikit-learn
    ```
2.  Kiểm tra đường dẫn dữ liệu trong `benchmark/config.py`.
3.  Thực thi phân tích:
    ```bash
    python run_benchmark.py
    ```

## 📈 Các Kết Quả Phân Tích (Outputs)

Sau khi chạy, hệ thống sẽ xuất các biểu đồ tại thư mục `/outputs/`:

1.  **01_convergence.png**: Thể hiện tốc độ giảm vi phạm (Constraint Violation) theo thang Log. Giúp đánh giá khả năng tìm vùng khả thi của từng cấu hình.
2.  **02_pareto_maturity_summary.png**: Biểu đồ trục kép (Dual-Y) so sánh mức độ hội tụ lỗi và sự tăng trưởng số lượng nghiệm không bị lấn át (Non-dominated solutions) theo thời gian.
3.  **04_stacked_penalty_decomposition.png**: Phân rã tỷ trọng 5 loại điểm phạt mềm (RB4-RB9). Giúp nhận diện ràng buộc nào đang "khó thỏa mãn" nhất.
4.  **05_total_penalty_vs_generations.png**: Tương quan giữa tổng điểm phạt cuối cùng và số vòng lặp, giúp xác định điểm bão hòa của thuật toán.
5.  **00_ALL_IN_ONE_SUMMARY.png**: Dashboard tổng hợp toàn bộ các chỉ số trên vào một khung hình duy nhất để so sánh đối chiếu nhanh.

---

_Hệ thống được thiết kế để hỗ trợ nghiên cứu tối ưu hóa vận trù học trong giáo dục._
