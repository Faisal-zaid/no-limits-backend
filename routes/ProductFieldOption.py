from fastapi import HTTPException
from routes.Auth import admin_only
from fastapi import APIRouter, Depends #the APIRouter allows us to use routes easily than relying everything in app.py
from models import ProductFieldOption, get_db
from pydantic import BaseModel

from rate_limit import strict_limit, moderate_limit, low_limit

router=APIRouter()

#for validation of product field option i will do 
class ProductFieldOptionSchema(BaseModel):
    value:str
    field_id: int
    
#create a single product-field-option
@router.post("/productfieldoption", dependencies=[admin_only])
def create_productfieldoption(productfieldoption:ProductFieldOptionSchema, session=Depends(get_db)):
    #this is where i will come to use sqlalchemy to create records
    #now the actual code to create records
    existing = session.query(ProductFieldOption).filter(
        ProductFieldOption.field_id == productfieldoption.field_id,
        ProductFieldOption.value == productfieldoption.value).first()
    
    if existing is None:

        new_productfieldoption=ProductFieldOption(field_id=productfieldoption.field_id,
                                                  value=productfieldoption.value
                                                  ) #creates the instance of the category class
    
    #adds the instance to the transaction
        session.add(new_productfieldoption)

    #then commits the transaction
        session.commit()
    
        return{"message":"Product field option created successfully"}

    else:
        return {"message":"Product field option already exists"}

#retrieve all productfieldoptions
@router.get("/productfieldoption")
def get_productsfieldoption(session=Depends(get_db)):
    #here i will use sqlalchemy to retrieve all products
    #code to retrive productfields
    productsfieldoption=session.query(ProductFieldOption).all()
    return productsfieldoption

#retrieve a single product field option
@router.get("/productfieldoption/{productfieldoption_id}")#never forget the parameters inside
def get_productfieldoption(productfieldoption_id, session=Depends(get_db)):
    productfieldoption=session.query(ProductFieldOption).filter(ProductFieldOption.field_id==productfieldoption_id).first()
    return productfieldoption

#update a single productfieldoption
@router.patch("/productfieldoption/{productfieldoption_id}", dependencies=[admin_only])
def update_productfieldoption(productfieldoption_id, data:ProductFieldOptionSchema, session=Depends(get_db)):
    productfieldoption=session.query(ProductFieldOption).filter(ProductFieldOption.id==productfieldoption_id).first()

    if not productfieldoption:
        return{"message":"ProductFieldOption not found"}
    
    # #check to prevent duplicate values
    # if data.name:
    #     exists=session.query(Category).filter(Category.name==data.name ,Category.id!=category_id).first()

    #     if  exists:
    #         return {"message":"name used by another category"}
        
    #     if data.name:
    productfieldoption.value=data.value
    productfieldoption.field_id=data.field_id
        # if data.description is not None:
        #     Category.description==data.description

    session.commit()  
    session.refresh(productfieldoption)

    return{"message":"product-field-option updated successfully"}      

#delete a single product
@router.delete("/productfieldoption/{productfieldoption_id}", dependencies=[admin_only])
def delete_productfieldoption(productfieldoption_id,session=Depends(get_db)):
    productfieldoption = session.query(ProductFieldOption).filter(ProductFieldOption.id == productfieldoption_id).first()

    if not productfieldoption:
        raise HTTPException(status_code=404, detail="Product field option not found")

    session.delete(productfieldoption)
    session.commit()

    return {"message": "Product-field-option deleted successfully"}   