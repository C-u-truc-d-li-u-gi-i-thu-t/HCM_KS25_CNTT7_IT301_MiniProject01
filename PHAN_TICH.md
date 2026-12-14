# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Chưa cung cấp
- **Lớp:** Chưa cung cấp
- **Link repository:** Chưa có
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** AMD64 Family 25 Model 68 Stepping 1, AuthenticAMD (16 logical processors); Windows 11 10.0.22631; Python 3.12.4.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai LinkedQueue nối node | Thêm cuối O(1), lấy đầu O(1), tìm trùng O(n) | Giữ FIFO và không cần dời phần tử khi thêm/lấy xe. | List pop(0) tốn O(n) mỗi lượt; deque nhanh nhưng không đáp ứng yêu cầu tự cài queue bằng node. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và bộ đếm `_lien_tiep` | Chọn hàng, dequeue, cập nhật bộ đếm đều O(1) | Tôn trọng giới hạn ưu tiên liên tiếp mà vẫn giữ FIFO riêng từng hàng. | Gộp thành một list cần tìm/lọc loại xe; có thể làm sai thứ tự đến. |
| Xe rời hàng chờ (FR-07) | Duyệt và nối lại node trong LinkedQueue | Tìm O(n), gỡ node O(1) sau khi tìm thấy | Xóa đúng xe mà không dựng lại toàn bộ hàng. | Mảng/list phải dịch phần tử sau vị trí xóa, O(n). |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List cho thứ tự lịch; hai LinkedStack cho lịch sử và làm lại | Thêm lịch O(1); tìm/xóa/chèn O(n); push/pop lịch sử O(1) | List giữ thứ tự và hỗ trợ khôi phục vị trí khi undo xóa; hai stack biểu diễn thao tác gần nhất. | Một stack không tách được thao tác đã hoàn tác; linked list lịch làm truy cập theo chỉ số kém thuận tiện. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | Thêm xe O(1), tự loại xe cũ nhất | Giới hạn dung lượng và giữ xe mới nhất ở cuối. | List cần xóa đầu hoặc kiểm tra độ dài thủ công. |
| Tính tiền theo bậc (FR-08) | List các bậc giá, xử lý đệ quy | O(k) với k bậc giá | Mỗi lời gọi tính phần năng lượng của một bậc và chuyển phần dư sang bậc sau. | Lặp có thể tính được nhưng trái yêu cầu bài tập dùng đệ quy. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới bằng tail và tăng bộ đếm kích thước. |
| LinkedQueue.dequeue | O(1) | Bỏ node head, cập nhật tail nếu hàng trở thành rỗng. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ hàng để tìm phần tử đầu tiên khớp. |
| LichSac.huy_lich | O(n) | Tìm vị trí trong list và pop gây dịch các phần tử phía sau. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Stack pop O(1), nhưng hoàn tác huỷ cần chèn lại vào list tại vị trí cũ. |
| TramSac.xe_den | O(n) | Kiểm tra biển số trùng phải dò hai hàng đợi. |
| TramSac.goi_xe | O(1) | Chọn hàng theo bộ đếm ưu tiên rồi dequeue ở đầu hàng. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
Kết quả đo mẫu bằng do_goi_het (ms; phép đo thay đổi theo máy):
 n | list pop(0) | LinkedQueue | deque
1000 | 0.1 | 0.2 | 0.1
2000 | 0.3 | 0.3 | 0.1
4000 | 0.9 | 0.6 | 0.2

```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Trong phép đo mẫu, khi n tăng gấp đôi thời gian của list tăng khoảng 2–3 lần, còn LinkedQueue và deque tăng gần tuyến tính; số đo nhỏ nên có nhiễu đáng kể. pop(0) phải dịch các phần tử còn lại mỗi lần lấy, khiến tổng thời gian lấy hết n phần tử là O(n²). dequeue và popleft lấy ở đầu trong O(1), nên tổng thời gian lấy hết là O(n). VoltGo nên dùng LinkedQueue theo yêu cầu tự cài đặt của bài; deque là lựa chọn thực tế nhanh và gọn nếu không bị giới hạn đó.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng với dữ liệu phiên hợp lệ | O(n) | Cộng kWh của từng phiên đúng một lần. |
| ai_bo_phien_xong | Sai | O(n²) trong trường hợp xấu | Xóa khỏi list trong lúc duyệt làm bỏ qua phần tử xong liền kề và sửa đổi đầu vào; bo_phien_xong lọc list mới trong O(n). |
| ai_dem_luot | Đúng kết quả, chưa hiệu quả | O(n²) | count và phép dựng danh sách biển số đã gặp đều quét lại dữ liệu. |
