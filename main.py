from fastapi import FastAPI, Depends
from models import Product
from database import session
import database_model
from database import engine
from sqlalchemy.orm import Session

app = FastAPI()

database_model.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return "Welcome to My app"



products = [
    Product(id=1,name="Phone", description="This is phone", price= 1000, quantity= 155),
    Product(id=2,name="Speaker", description="This is speaker", price= 599, quantity= 200),
    Product(id=3,name="Laptop", description="This is laptop", price= 1599, quantity= 90),
    Product(id=4,name="Camera", description="This is camera", price= 2000, quantity= 50),
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def initdb():
    db = session()

    Count = db.query(database_model.Product).count

    if Count == 0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))
    db.commit()

initdb()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
  
    db_produts = db.query(database_model.Product).all()

    return db_produts
     

 


@app.get("/product/{id}")
def get_product_by_ID(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
            return db_product        
    return "Product not found"

 
@app.post("/product")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product


@app.put("/product/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "product Updated"
    else:
        return "No product found"
        

@app.delete("/product")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()

    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Deleted"
    else:
        return "No Product Found"
