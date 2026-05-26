# Phân tích lỗi
# Dò luồng thực thi (trace code):
# Chương trình khởi tạo vòng lặp for employee_number in range(1, 4): -> chạy 3 lần cho 3 nhân viên.
# Bên trong vòng lặp, thực tập sinh lại viết:
# total_budget = 0
# tức là mỗi lần lặp lại khởi tạo lại biến tổng quỹ lương về 0.
# Sau đó nhập lương và cộng vào total_budget.
# Kết thúc vòng lặp, giá trị total_budget chỉ giữ lại lần cộng cuối cùng

# Nguyên nhân:
# Đây là lỗi logic kinh điển: khởi tạo biến cộng dồn bên trong vòng lặp.
# Biến cộng dồn phải được khởi tạo trước vòng lặp, để mỗi lần lặp chỉ cộng thêm vào giá trị hiện có, thay vì reset

# Sửa lỗi
print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")
total_budget = 0
for employee_number in range(1, 4):
    print(f"Đang xử lý nhân viên số {employee_number}")
    salary = int(input(" Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary
print(f"=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget} VNĐ")