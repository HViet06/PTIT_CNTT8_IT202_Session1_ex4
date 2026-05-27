# dữ liệu được nhập bnawgf input thì luôn trả về kiểu str
# mã bệnh nhân có thể dùng str, nhiệt độ thì dùng float, nhịp tim dùng int
# ép kiểu 1:
temperature = float(input("Nhập nhiệt độ: "))
heart_rate = int(input("Nhập nhịp tim: "))

# ép kiểu 2:
temperature_str = input("Nhập nhiệt độ: ")
heart_rate_str = input("Nhập nhịp tim: ")
temperature = float(temperature_str)
heart_rate = int(heart_rate_str)


"""
| Tiêu chí               | Giải pháp 1 | Giải pháp 2       |
| ---------------------- | ----------- | ----------------- |
| Số lượng biến cần dùng | Ít hơn      | Nhiều hơn         |
| Tốn bộ nhớ             | Thấp        | Cao hơn           |
| Độ ngắn gọn của code   | Ngắn gọn    | Dài hơn           |
| Dễ đọc                 | Cao         | Trung bình        |
| Dễ debug               | Trung bình  | Cao               |
| Theo dõi dữ liệu gốc   | Không lưu   | Có lưu            |
| Tốc độ xử lý           | Nhanh hơn   | Chậm hơn một chút |
"""

# chọn giải pháp 2: vì có khả năng kiểm soát tốt hơn
print("===== HỆ THỐNG TIẾP NHẬN SINH HIỆU =====")
patient_id = input("Nhập mã bệnh nhân: ")
temperature_str = input("Nhập nhiệt độ cơ thể: ")
heart_rate_str = input("Nhập nhịp tim: ")

temperature = float(temperature_str)
heart_rate = int(heart_rate_str)

print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print("Mã bệnh nhân:", patient_id)
print(f"Nhiệt độ cơ thể: {temperature} độ C")
print("⇒ Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print("⇒ Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối")