from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class UpdateProductRequest(BaseModel):
    code: str
    name: str
    price: int
    stock: int

@app.put("/products/{product_id}")
def update_product(product_id: int, request: UpdateProductRequest):
    req_data = request.model_dump()
    
    target_product = None
    for p in products:
        if p["id"] == product_id:
            target_product = p
            break
            
    if target_product is None:
        return {"detail": "Product not found"}
        
    is_code_exist = False
    for p in products:
        if p["code"] == req_data["code"] and p["id"] != product_id:
            is_code_exist = True
            break
            
    if is_code_exist == True:
        return {"detail": "Product code already exists"}
        
    if req_data["name"].strip() == "":
        return {"detail": "Name cannot be empty"}
        
    if req_data["price"] <= 0:
        return {"detail": "Price must be greater than 0"}
        
    if req_data["stock"] < 0:
        return {"detail": "Stock must be greater than or equal to 0"}
        
    target_product["code"] = req_data["code"]
    target_product["name"] = req_data["name"]
    target_product["price"] = req_data["price"]
    target_product["stock"] = req_data["stock"]
    
    return target_product

# Input:
# Path Parameter: product_id
# Request Body: code, name, price, stock 
# Output thành công: Trả về dữ liệu sản phẩm sau khi cập nhật
# Output thất bại: Trả về JSON lỗi trong trường detail 

# 1 (Duyệt list): Sử dụng vòng lặp for để duyệt qua từng phần tử trong danh sách products
# Tìm sản phẩm có id trùng với product_id để cập nhật tiếp tục duyệt vòng lặp khác để so khớp trùng mã code

# 2 (Dùng dict): Chuyển đổi cấu trúc danh sách products ban đầu thành một Dictionary với Key là id và Value là thông tin sản phẩm 
# giúp tìm kiếm thực hiện trực tiếp thông qua Key mà không cần dùng vòng lặp

# Tiêu chí Tốc độ tìm kiếm:
# 1: Chậm vì phải duyệt tuần tự qua từng sản phẩm, độ phức tạp là O(N).
# 2: Rất nhanh vì có thể truy xuất trực tiếp qua Key, độ phức tạp là O(1).

# Tiêu chí Bộ nhớ:
# 1: Tiết kiệm bộ nhớ vì giữ nguyên cấu trúc dữ liệu ban đầu.
# 2: Tốn bộ nhớ hơn do phải khởi tạo thêm một cấu trúc dữ liệu mới để ánh xạ (map) lại danh sách.

# Tiêu chí Dễ hiểu:
# 1: Rất dễ hiểu, sử dụng các vòng lặp for cơ bản, trực quan cho người mới học.
# 2: Khó hiểu hơn vì đòi hỏi tư duy về cấu trúc Key-Value và bước chuyển đổi dữ liệu.

# Tiêu chí Dễ bảo trì:
# 1: Khó bảo trì và tối ưu khi số lượng sản phẩm trong hệ thống tăng lên quá lớn.
# 2: Dễ bảo trì, dễ mở rộng quy mô hệ thống lớn và tối ưu mã nguồn về lâu dài.

# Tiêu chí Bối cảnh phù hợp:
# 1: Phù hợp với bài tập nhỏ, danh sách dữ liệu ngắn hoặc ứng dụng có ít phần tử.
# 2: Phù hợp với các hệ thống thực tế có lượng dữ liệu lớn, cần tối ưu hiệu năng và tốc độ phản hồi API.

# Kết luận lựa chọn:
# Nên chọn 1 cho bài toán này. Lý do vì tập dữ liệu mẫu ban đầu rất nhỏ, việc duyệt list giúp code tường minh, dễ viết, 
# dễ hiểu và đáp ứng hoàn hảo các yêu cầu cơ bản của đề bài mà không làm phức tạp hóa mã nguồn