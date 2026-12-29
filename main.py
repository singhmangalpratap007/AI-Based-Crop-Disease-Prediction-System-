from fastapi import FastAPI

from models import Product

app = FastAPI()

@app.get("/")
def greet():
    return "Welcome to Mangal"


products = [
    Product(id=1, name="Product 1", price=10.99,description="This is product 1", quantity=5),
    Product(id=2, name="Product 2", price=19.99,description="This is product 2", quantity=10),
]

@app.get("/products")
def get_products():
    return products