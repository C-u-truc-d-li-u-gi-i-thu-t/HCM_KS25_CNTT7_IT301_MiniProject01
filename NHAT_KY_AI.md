# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT (phiên làm việc hiện tại) | Chưa tạo link chia sẻ | Phần 2: hoàn thiện tram_sac.py, tien_sac.py, do_hieu_nang.py, main.py và bản sửa trong ai_thong_ke.py; hỗ trợ ghi nhận kết quả kiểm tra. |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | Ví dụ kWh [10, 20] cho tổng 30 | Cộng một lần mỗi phiên, không thay đổi danh sách; O(n). |
| ai_bo_phien_xong | Loại bỏ khỏi sử dụng; dùng bo_phien_xong đã sửa | Hai phiên liên tiếp trạng thái xong bị bỏ qua do xóa phần tử trong lúc lặp; danh sách đầu vào cũng bị sửa | Không đáp ứng giữ thứ tự và không sửa đầu vào; bản sửa lọc một lượt, O(n). |
| ai_dem_luot | Giữ | Biển số [A, B, A] cho [(A, 2), (B, 1)] | Đúng thứ tự xuất hiện đầu tiên nhưng đếm lặp bằng count và dựng danh sách phụ; O(n²). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Lần đầu triển khai menu, nhánh hoàn tác chỉ in thông báo thao tác mà không in danh sách lịch hiện tại. Bộ test công khai yêu cầu dòng “Lịch sạc: trống” ngay sau hoàn tác nên phát hiện thiếu sót. Đã bổ sung dòng trạng thái sau hoàn tác và làm lại, sau đó chạy lại toàn bộ test công khai: 9 test đạt.
