
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Ecommerce API",
    description="Backend API for my ecommerce application",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Ecommerce API",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/api/products")
def get_products():
    return {
        "products": [
            {
                "id": 1,
                "name": "Laptop",
                "price": 50000
            },
            {
                "id": 2,
                "name": "Smartphone",
                "price": 25000
            }
        ]
    }


@app.get("/api/users")
def get_users():
    return {
        "users": [
            {
                "id": 1,
                "name": "Fanuel",
                "userId": 11
            },
            {
                 "id": 2,
                 "name": "Fanuel",
                "userId": 22
            }
        ]
    }


