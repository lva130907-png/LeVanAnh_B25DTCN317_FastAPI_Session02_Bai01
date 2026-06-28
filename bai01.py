"""
1. Trace luồng xử lý khi gọi /students:
    Client gửi request GET /students
    FastAPI tìm endpoint tương ứng
    Gọi hàm get_students()
    Hàm trả về {"students": students}
    FastAPI tự chuyển thành JSON và trả về client

2. Không nên trả về string vì 
    Trả về string chỉ là dữ liệu thô, không có cấu trúc
    JSON dạng object ({}) dễ mở rộng, dễ thêm dữ liệu và thông báo sau này

3. Lỗi trong thiết kế REST endpoint
    Không dùng động từ (/getStudents).
    Nên dùng danh từ số nhiều: GET /students.
"""
from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return {"students": students}
