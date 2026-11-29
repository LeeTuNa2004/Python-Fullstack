from fastapi import FastAPI
from pydantic import BaseModel, Field

# Khởi tạo ứng dụng FastAPI với tiêu đề hiển thị trên trang tài liệu /docs
app = FastAPI(title="Bai tap ve FastAPI dau tien")

# Khuôn dữ liệu bắt buộc khi người dùng gửi POST lên /items
class PortRequest(BaseModel):
    hostname: str = Field(..., min_length=1, description="Ten thiet bi: ")  # Bắt buộc có kiểu : str
    interface: str = Field(..., min_length=1, description="Ten cong: ")  # Bắt buộc có kiểu : str
    vlan_id: int = Field(..., ge=1, le=4094, description="VLAN ID hop le tu 1 den 4094")  # Kiểu : int

# Danh sách lưu tạm trên RAM để thử nghiệm (tắt uvicorn thì dữ liệu này reset)
items = []

# Endpoint kiểm tra nhanh xem server FastAPI đã khởi động và phản hồi chưa
@app.get("/health")
def health():
    return {"status": "ok"}

# Endpoint lấy toàn bộ danh sách mục đang lưu trên RAM
@app.get("/items")
def get_items():
    return {"total": len(items), "data": items}

# Nhận JSON từ Client, kiểm tra qua PortRequest rồi thêm vào danh sách items
@app.post("/items", status_code=201)
def add_item(req: PortRequest):  # Khai báo : PortRequest để FastAPI validate JSON body
    new_item = req.model_dump()
    items.append(new_item)
    return {
        "message": "Da them thanh cong",
        "total": len(items),
        "item": new_item,
    }
