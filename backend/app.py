from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional, List, Union
import os
from database import dbapp

# Host and port configurable here
HOST = "127.0.0.1"
PORT = 8000

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

app = FastAPI()

# Enable CORS so browser preflight (OPTIONS) requests succeed
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change to specific origin(s) in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Product(BaseModel):
    name: str
    price: float
    qty: int = 1


class Customer(BaseModel):
    organization: Optional[str] = None
    contact_person: Optional[str] = None
    designation: Optional[str] = None
    email: Optional[str] = None
    mobile: Optional[str] = None
    address: Optional[str] = None
    industries: Optional[Union[str, List[str]]] = None
    prefer_dates: Optional[str] = None


@app.post("/products")
def add_product(p: Product):
    return dbapp.add_product(p.name, p.price, p.qty)

@app.get("/products")
def list_products():
    return dbapp.list_products()

@app.post("/customers")
def add_customer(c: Customer):
    # industries may be sent as array or comma string; normalize to comma string
    industries_val = None
    if c.industries is None:
        industries_val = None
    elif isinstance(c.industries, list):
        industries_val = ','.join([str(x) for x in c.industries])
    else:
        industries_val = str(c.industries)
    return dbapp.add_customer(
        organization=c.organization,
        contact_person=c.contact_person,
        designation=c.designation,
        email=c.email,
        mobile=c.mobile,
        address=c.address,
        industries=industries_val,
        prefer_dates=c.prefer_dates,
    )


@app.get('/customers')
def list_customers():
    return dbapp.list_customers()


# Serve static files (frontend) from /
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=HOST, port=PORT, reload=True)
