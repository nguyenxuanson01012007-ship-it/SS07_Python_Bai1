"""1. Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
-Trong Python, chuỗi (string) là kiểu dữ liệu immutable (không thể thay đổi trực tiếp).
-Phương thức strip() tạo ra chuỗi mới đã xử lý, nhưng chương trình không gán lại vào biến.
-Vì vậy giá trị cũ của student_name vẫn giữ nguyên

2.Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A"?
- tương tự .strip() ở trên 
-title cũng trả về 1 chuỗi mới chương trình ko gán lại 

3. Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
- upper() chỉ tạo chuỗi mới viết hoa.
- Không có phép gán lại nên biến student_code vẫn giữ nguyên giá trị cũ.

4.Vì sao email.lower() không làm email chuyển thành chữ thường?
-- lower() cũng hoạt động tương tự:
--Trả về chuỗi mới
-- Không thay đổi trực tiếp biến gốc.

"""


student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "


student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()


print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)