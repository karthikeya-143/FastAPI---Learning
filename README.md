# FastAPI Product API

This is a simple RESTful API built with FastAPI that manages a list of products. It demonstrates basic CRUD operations using Pydantic models and in-memory data storage.

## Features

- **List all products** (`GET /products`)
- **Get a single product** by ID (`GET /products/{product_id}`)
- **Add a new product** (`POST /products`)
- **Update an existing product** (`PUT /products/{product_id}`)
- **Delete a product** (`DELETE /products/{product_id}`)

## Getting Started

### Prerequisites

- Python 3.8 or higher
- `pip` package manager

### Installation

1. Clone or download the repository.
2. Navigate into the project directory:

   ```bash
   cd c:\Users\DELL\OneDrive\Documents\FastApi
   ```

3. (Optional) Create and activate a virtual environment:

   ```bash
   python -m venv myenv
   myenv\Scripts\activate      # Windows PowerShell
   ```

4. Install dependencies:

   ```bash
   pip install fastapi uvicorn pydantic
   ```

### Running the Application

Start the server using Uvicorn:

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

### API Documentation

Once the server is running, you can access the interactive API documentation provided by FastAPI:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### Example Usage

Use curl or any HTTP client to interact with the endpoints:

- **Get all products**:
  ```bash
  curl http://127.0.0.1:8000/products
  ```

- **Get a specific product**:
  ```bash
  curl http://127.0.0.1:8000/products/1
  ```

- **Add a new product**:
  ```bash
  curl -X POST "http://127.0.0.1:8000/products" -H "Content-Type: application/json" -d '{"id":3,"name":"Tablet","description":"A new tablet","price":299.99,"quantity":15}'
  ```

- **Update a product**:
  ```bash
  curl -X PUT "http://127.0.0.1:8000/products/1" -H "Content-Type: application/json" -d '{"id":1,"name":"Laptop","description":"A high-performance laptop","price":899.99,"quantity":8}'
  ```

- **Delete a product**:
  ```bash
  curl -X DELETE "http://127.0.0.1:8000/products/2"
  ```

## Project Structure

```
main.py        # FastAPI application with endpoints
models.py      # Pydantic model definition for Product
README.md      # Project documentation
``` 

## Notes

- This project uses in-memory list storage. Data will not persist after the server stops.
- For production use, connect a database and implement proper error handling.

---

Feel free to extend or modify the API as needed!