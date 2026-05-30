"""
(1) Phân tích lỗi
Câu hỏi 1: Dictionary employee gồm những key nào?
    Dictionary ban đầu bao gồm 4 keys:
    "employee_id"
    "full_name"
    "department"
    "status"

Câu hỏi 2: Vì sao dòng lệnh employee_id = employee[0] gây lỗi? Dictionary có truy cập phần tử bằng index giống list không? Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
    Dòng lệnh này gây lỗi KeyError: 0 vì hệ thống tìm kiếm một key có tên là số 0 trong dictionary nhưng không thấy.
    Dictionary không truy cập phần tử bằng chỉ số (index) giống như list, mà truy cập thông qua các Key.

Cú pháp đúng để lấy mã nhân viên:
    employee_id = employee["employee_id"]
Câu hỏi 3: Vì sao dòng lệnh full_name = employee["name"] gây lỗi? Key dùng để lấy họ tên nhân viên là gì?
    Gây lỗi KeyError: 'name' vì trong dictionary employee không tồn tại key nào tên là "name".

    Key đúng để lấy họ tên nhân viên là: "full_name"
    Cú pháp đúng:
    full_name = employee["full_name"]
Câu hỏi 4: Vì sao dòng lệnh employee["employee_status"] = "official" chưa cập nhật đúng trạng thái nhân viên? Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
Lý do lỗi: Dòng này không cập nhật key cũ mà vô tình tạo thêm một cặp key-value mới tên là "employee_status": "official". Trạng thái cũ "status": "probation" vẫn bị giữ nguyên.

Key đúng để cập nhật trạng thái là: "status"

Cú pháp đúng:

Python
employee["status"] = "official"
Câu hỏi 5: Vì sao dòng lệnh employee.append("base_salary", 15000000) gây lỗi? Dictionary có phương thức append() không? Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
     Gây lỗi AttributeError vì phương thức .append() chỉ dành cho List, không tồn tại trong Dictionary.
     Dictionary không có phương thức append().

    Cú pháp đúng để thêm mới dữ liệu:
    employee["base_salary"] = 15000000
Câu hỏi 6: Vì sao dòng lệnh del employee["team"] gây lỗi? Muốn xóa thông tin phòng ban, cần dùng key nào?
    Gây lỗi KeyError: 'team' vì trong dictionary không có key nào tên là "team".
    Key đúng để xóa thông tin phòng ban là: "department"

Cú pháp đúng:
del employee["department"] 
 """

# 1. Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# 2. Lấy mã nhân viên chính xác qua key
employee_id = employee["employee_id"]

# 3. Lấy họ tên nhân viên chính xác qua key
full_name = employee["full_name"]

# 4. Cập nhật trạng thái nhân viên từ "probation" thành "official"
employee["status"] = "official"

# 5. Thêm thông tin lương cơ bản
employee["base_salary"] = 15000000

# 6. Xóa thông tin phòng ban khi chuyển sang hệ thống phân quyền nội bộ
del employee["department"]

# 7. Hiển thị kết quả ra màn hình Console
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)