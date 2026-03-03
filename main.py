from fastapi import FastAPI
from models import Products
app = FastAPI()
@app.get("/")
def greet():
    return "Hello, World!"
products=[
    Products(id=1,name="Laptop",description="A high-performance laptop",price=999.99,quantity=10),
    Products(id=2,name="Smartphone",description="A powerful smartphone",price=499.99,quantity=20),
]
@app.get("/products")
def get_products():
    return products

@app.get("/products/{product_id}")
def get_product(product_id:int):
    for product in products:
        if product.id == product_id:
            return product
    return {"message":"Product not found"}

@app.post("/products")
def add_product(product:Products):
    products.append(product)
    return {"message":"Product added successfully"}

@app.put("/products/{product_id}")
def update_product(product_id:int, updated_product:Products):
    for index, product in enumerate(products):
        if product.id == product_id:
            products[index] = updated_product
            return {"message":"Product updated successfully"}
    return {"message":"Product not found"} 

@app.delete("/products/{product_id}")
def delete_product(product_id:int):
    for index, product in enumerate(products):
        if product.id == product_id:
            del products[index]
            return {"message":"Product deleted successfully"}
    return {"message":"Product not found"}