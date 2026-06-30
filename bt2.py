# PHẦN 1: PHÂN TÍCH LỖI
# Endpoint hiện tại có Path Parameter không?

# Trả lời: Có. Endpoint hiện tại @app.get("/orders/status/{status}") có sử dụng Path Parameter.

# Path Parameter trong bài này là gì?

# Trả lời: Path Parameter trong bài này là {status}.

# Khi gọi /orders/status/pending, biến status nhận giá trị gì?

# Trả lời: Biến status sẽ nhận giá trị là một chuỗi văn bản: "pending".

# Vì sao API hiện tại trả về sai dữ liệu?

# Trả lời: Vì trong logic xử lý của hàm get_orders_by_status, lập trình viên mới chỉ định nghĩa tham số nhận vào chứ chưa hề viết logic lọc (filter) dữ liệu dựa trên biến status đó. Hàm đang trực tiếp trả về toàn bộ danh sách orders gốc ban đầu.

# Dòng code nào đang khiến API bỏ qua giá trị status?

# Trả lời: Dòng code khiến API bỏ qua dữ liệu là câu lệnh return cuối cùng:

# Python
# return orders

# Code sau sửa:
from fastapi import FastAPI, HTTPException

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]


VALID_STATUSES = ["pending", "paid", "cancelled"]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):

    if status not in VALID_STATUSES:
        return {"message": "Trạng thái đơn hàng không hợp lệ"}
        
    filtered_orders = [order for order in orders if order["status"] == status]
    

    return filtered_orders
# PHẦN 3: ĐÁNH GIÁ KẾT QUẢ THEO TEST CASE
# Sau khi cập nhật logic trên, mã nguồn đảm bảo vượt qua toàn bộ các Test Case:

# Test Case 1 (GET /orders/status/pending): Trả về đúng mảng gồm 2 đơn hàng có id: 1 và id: 4.

# Test Case 2 (GET /orders/status/paid): Trả về đúng mảng gồm 1 đơn hàng của khách hàng Trần Thị Bình (id: 2).

# Test Case 3 (GET /orders/status/shipping): Nhận diện shipping nằm ngoài danh sách hợp lệ và trả về ngay phản hồi: {"message": "Trạng thái đơn hàng không hợp lệ"}.