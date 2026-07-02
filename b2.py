from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

VALID_STATUS = ["PENDING", "SHIPPING", "DELIVERED"]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):

    # Sửa lỗi: dùng hằng trạng thái và raise HTTPException khi dữ liệu không hợp lệ hoặc không tìm thấy đơn hàng.
    
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    if data.status not in VALID_STATUS:
        raise HTTPException(status_code=400, detail="Trạng thái không hợp lệ")

    order["status"] = data.status

    return {
        "statusCode": 200,
        "message": "Cập nhật thành công",
        "data": order
    }