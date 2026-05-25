# student_name = "  nguYEn vAn a  "
# student_code = "  rk-001-python  "
# email = "  Student01@GMAIL.COM  "

# student_name.strip()
# student_name.title()

# student_code.strip()
# student_code.upper()

# email.strip()
# email.lower()

# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# Vì sao email.lower() không làm email chuyển thành chữ thường?

# Trong Python, chuỗi (string) là kiểu dữ liệu bất biến (immutable).
# Điều đó có nghĩa là:

# Các phương thức như .strip(), .title(), .upper(), .lower()
# không sửa trực tiếp chuỗi gốc
# mà sẽ tạo ra một chuỗi mới

# Dòng lệnh trên chỉ tạo ra chuỗi mới đã xóa khoảng trắng, 
# nhưng vì không gán lại nên giá trị cũ của student_name vẫn giữ nguyên.
# Vì kết quả của .title() không được lưu lại.
# Code hiện tại:

# student_name.title()

# Sau khi chạy:
# Python tạo ra chuỗi mới " Nguyen Van A "
# nhưng không gán lại vào biến student_name
# Nên biến vẫn là:

# "  nguYEn vAn a  "
# Tương tự:

# student_code.upper()

# .upper() trả về chuỗi mới:

# "  RK-001-PYTHON  "

# Nhưng vì không gán lại nên student_code vẫn giữ giá trị cũ.
# email cũng tương tự

# Viết lại source code:
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()

student_code = student_code.strip().upper()

email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)