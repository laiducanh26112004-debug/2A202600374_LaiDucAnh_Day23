# Báo cáo Lab Ngày 08 - LangGraph Agent

## 1. Thông tin học sinh / nhóm

- **Họ và tên**: vinhgxd
- **Repository / Commit**: phase2-track3-day8-langgraph-agent-main
- **Ngày thực hiện**: 11/05/2026

## 2. Kiến trúc hệ thống

### Các node trong đồ thị
- **intake**: Tiếp nhận đầu vào ban đầu
- **classify**: Phân loại yêu cầu (simple, tool, missing_info, risky, error)
- **tool**: Thực thi các công cụ bổ trợ
- **evaluate**: Đánh giá kết quả và quyết định tiếp theo
- **approval**: Xử lý phê duyệt HITL (Human-In-The-Loop)
- **retry**: Thử lại khi có lỗi
- **dead_letter**: Xử lý các trường hợp lỗi nghiêm trọng
- **answer**: Tạo câu trả lời cuối cùng
- **finalize**: Kết thúc quy trình

### Các edge (quá trình điều hướng)
- Điều hướng có điều kiện dựa trên kết quả classify và evaluate
- Hỗ trợ retry loop với giới hạn số lần thử
- HITL interrupts cho các hành động risky

## 3. State Schema (Lược đồ trạng thái)

| Field | Reducer | Lý do |
|-------|---------|-------|
| messages | append | Lưu trữ lịch sử hội thoại và sự kiện |
| route | overwrite | Chỉ lưu route hiện tại |
| attempts | overwrite | Số lần thử hiện tại |
| approved | overwrite | Trạng thái phê duyệt |
| error | overwrite | Thông tin lỗi |

## 4. Kết quả Scenario

### Thống kê tổng quan
- **Tổng số kịch bản**: 20
- **Tỷ lệ thành công**: 100%
- **Số node trung bình trên mỗi kịch bản**: 6.85
- **Tổng số retry**: 9
- **Tổng số interrupts (HITL)**: 6

### Phân bố kịch bản
| Loại | Số lượng | Tỷ lệ |
|------|----------|-------|
| Simple | 3 | 15% |
| Tool | 5 | 25% |
| Missing Info | 3 | 15% |
| Risky | 6 | 30% |
| Error | 3 | 15% |

## 5. Phân tích chế độ lỗi

### 1. Retry hoặc tool failure
Hệ thống được thiết kế với cơ chế retry loop có giới hạn số lần thử. Khi một công cụ thất bại hoặc không thể kết nối, hệ thống sẽ tự động thử lại tối đa 3 lần trước khi chuyển đến node dead_letter để xử lý cuối cùng.

### 2. Hành động risky không có phê duyệt
Các hành động được đánh dấu là risky sẽ bị interrupts và đợi phê duyệt từ con người (HITL). Hệ thống ghi lại đầy đủ thông tin và trạng thái chờ phê duyệt, sau đó mới tiếp tục thực hiện khi được chấp nhận.

## 6. Bằng chứng Persistence / Recovery

Hệ thống hỗ hợn nhiều loại checkpointer:
- **Memory**: Dùng cho testing nhanh
- **SQLite**: Lưu trữ cục bộ, hỗ trợ thread_id cho mỗi lần chạy
- **PostgreSQL**: Dùng cho môi trường production

Mỗi execution đều có thread_id riêng, cho phép khôi phục lại trạng thái từ checkpoint khi cần thiết.

## 7. Công việc mở rộng

Các extension đã triển khai:
- SQLite/Postgres checkpointer factory
- Time travel - khôi phục từ checkpoints
- Tracing và metrics collection chi tiết

## 8. Kế hoạch cải tiến

Nếu có thêm một ngày, sẽ ưu tiên productionize:
- **LLM-as-Judge**: Thay thế đánh giá heuristic bằng mô hình LLM thực (Claude/GPT-4)
- **Parallel Fan-Out**: Sử dụng Send() để thực thi đồng thời các tool
- **Interactive HITL UI**: Dashboard Streamlit cho phê duyệt trực quan