from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class CreateRegistrationRequest(BaseModel):
    student_id: int
    course_id: int

@app.post("/registrations", status_code=201)
def create_registration(request: CreateRegistrationRequest):
    request_dict = request.model_dump()
    req_student_id = request_dict["student_id"]
    req_course_id = request_dict["course_id"]
    
    is_duplicated = False
    for r in registrations:
        if r["student_id"] == req_student_id and r["course_id"] == req_course_id:
            is_duplicated = True
            break 
            
    if is_duplicated == True:
        return {"detail": "Student already registered this course"}

    course_capacity = 2  
    for c in courses:
        if c["id"] == req_course_id:
            course_capacity = c["capacity"]
            break

    current_student_count = 0
    for r in registrations:
        if r["course_id"] == req_course_id:
            current_student_count = current_student_count + 1
            
    if current_student_count >= course_capacity:
        return {"detail": "Course is full"}
    
    new_id = len(registrations) + 1
    
    new_registration = {
        "id": new_id,
        "student_id": req_student_id,
        "course_id": req_course_id
    }
    
    registrations.append(new_registration)
    
    return {
        "message": "Thêm học sinh mới thành công", 
        "data": new_registration
    }
    
# Input API nhận là gì?
# API nhận vào dữ liệu JSON chứa 2 thông tin: mã định danh học viên và mã định danh khóa học 

# Output khi thành công trả về giá trị gì?
# Trả về mã trạng thái 201 Created kèm dữ liệu JSON gồm thông báo thành công và thông tin phiếu đăng ký mới được tạo

# Output khi thất bại trả về giá trị gì?
# Trả về mã lỗi kèm dữ liệu JSON chứa thông tin chi tiết lỗi trong trường detail: "Student already registered this course" hoặc "Course is full" 