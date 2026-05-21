# (1) Phân tích và Thiết kế giải pháp
# 1. Phân tích Input/Output
# Input (Dữ liệu đầu vào):
# Tổng số phòng học cần kiểm tra (Số nguyên).
# Số hàng ghế của từng phòng (Số nguyên).
# Số ghế trên mỗi hàng (Số nguyên).
# Output (Kết quả đầu ra):
# Sơ đồ chỗ ngồi dạng hình chữ nhật gồm các ký tự *.
# Hoặc các thông báo lỗi tương ứng khi gặp bẫy dữ liệu.
# 2. Đề xuất giải pháp xử lý 3 bẫy dữ liệu 
# Để xử lý các bẫy này một cách mượt mà, tụi mình dùng các câu lệnh rẽ nhánh if - elif - else phối hợp với lệnh điều hướng vòng lặp:
# Bẫy 1 (Số phòng le 0): Kiểm tra ngay từ đầu. Nếu dính bẫy, in thông báo và dừng toàn bộ chương trình (dùng hàm exit() hoặc lệnh break).
# Bẫy 2 (Số hàng hoặc số ghế le 0): Kiểm tra sau khi nhập thông tin của phòng đó. Nếu dính bẫy, in thông báo bỏ qua và dùng lệnh continue để nhảy sang phòng tiếp theo luôn.
# Bẫy 3 (Số hàng hoặc số ghế > 10): Nếu dính bẫy, in thông báo và dừng toàn bộ chương trình ngay lập tức.
# 3. Mô tả luồng chương trình 
# Bắt đầu
# Nhập tổng số phòng học
# Nếu tổng số phòng <= 0:
#     In "Số lượng phòng học không hợp lệ"
#     Kết thúc chương trình

# Chạy vòng lặp từ phòng thứ 1 đến phòng cuối cùng:
#     Nhập số hàng ghế
#     Nhập số ghế trên mỗi hàng
    
#     Nếu (số hàng > 10) hoặc (số ghế > 10):
#         In "Phòng quá lớn. Dừng nhập dữ liệu"
#         Kết thúc chương trình
        
#     Nếu (số hàng <= 0) hoặc (số ghế <= 0):
#         In "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này"
#         Bỏ qua phần in sơ đồ, chuyển sang phòng kế tiếp (continue)
        
#     Nếu dữ liệu hợp lệ:
#         Chạy vòng lặp để in sơ đồ dấu * theo số hàng và số ghế
# Kết thúc

# (2) Triển khai Code Python hoàn chỉnh
import sys

# Bước 1: Nhập và kiểm tra tổng số phòng học (Bẫy 1)
total_rooms = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if total_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
    sys.exit() # Dừng chương trình ngay lập tức

# Bước 2: Duyệt qua từng phòng học để xử lý dữ liệu
for room_index in range(1, total_rooms + 1):
    print(f"\n--- Kiểm tra phòng học thứ {room_index} ---")
    
    # Nhập dữ liệu kích thước của phòng hiện tại
    row_count = int(input("Nhập số hàng ghế của phòng: "))
    seat_per_row = int(input("Nhập số ghế trên mỗi hàng: "))
    
    # Kiểm tra phòng quá lớn (Bẫy 3)
    if row_count > 10 or seat_per_row > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        sys.exit() # Dừng toàn bộ hệ thống
        
    # Kiểm tra dữ liệu không hợp lệ (Bẫy 2)
    if row_count <= 0 or seat_per_row <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue # Bỏ qua các lệnh phía dưới, nhảy sang phòng tiếp theo
        
    # Bước 3: In sơ đồ phòng học bằng dấu * nếu dữ liệu hợp lệ
    print(f"Sơ đồ chỗ ngồi phòng {room_index}:")
    for row in range(row_count):
        # In một hàng gồm các ký tự *
        print("*" * seat_per_row)