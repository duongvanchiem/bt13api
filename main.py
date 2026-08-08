from fastapi import FastAPI

from database import Base, engine
from api.endpoints import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-Commerce Management API",
    description="API quản lý sản phẩm, danh mục và đơn hàng",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def root():

    return {
        "statusCode": 200,
        "error": None,
        "message": "E-Commerce Management API is running",
        "data": {
            "docs": "/docs"
        }
    }