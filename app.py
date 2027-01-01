import os
from dotenv import load_dotenv
import logging
from seed_admin import seed_database
#import fastapi class

from fastapi import FastAPI, Depends, Request,HTTPException,status # Depnds is added so records are persisted to the database
#imports the classes from models
from models import engine,Base ,get_db,Category, Product, ProductField, ProductFieldOption, Order, OrderItem, OrderItemFieldValue 
#we need to do data validation using pydantic
from pydantic import BaseModel
#this import allows enabling of CORS
from fastapi.middleware.cors import CORSMiddleware
#tells fastapi of the separate route that will communicate to it
from fastapi_limiter import FastAPILimiter
from fastapi_limiter.depends import RateLimiter
import redis.asyncio as redis   # they allow us to use ratelimiters




from routes.Auth import router as auth_router
from routes.Category import router as category_router
from routes.Product import router as product_router
from routes.ProductField import router as productfield_router
from routes.ProductFieldOption import router as productfieldoption_router
from routes.Order import router as order_router
from routes.checkout import router as checkout_router
from routes.OrderItem import router as orderitem_router
from routes.OrderItemFieldValue import router as orderitemfieldvalue_router
from routes.mpesa import router as mpesa_router
from routes.mpesa_callback import router as mpesa_callback_router



# Base.metadata.create_all(bind=engine)  #this line creates a missing table suppose the backend is in production


#create an instance
app=FastAPI()

REDIS_URL = os.getenv("REDIS_URL")

@app.on_event("startup")
async def startup():
    # 1. Automatic Seeding on Startup
    try:
        seed_database()
        logging.info("Database successfully checked/seeded.")
    except Exception as e:
        logging.error(f"Seeding failed: {e}")

    # 2. Redis Connection Handling
    if REDIS_URL:
        try:
            redis_connection = redis.from_url(
                REDIS_URL,
                encoding="utf-8",
                decode_responses=True
            )
            await FastAPILimiter.init(redis_connection)
            logging.info("Redis initialized successfully.")
        except Exception as e:
            logging.error(f"Failed to connect to Redis: {e}")
    else:
        logging.warning("REDIS_URL not set. Rate limiter disabled.") #initializes redis to work with rate limiter

#acts as blueprint for the route
app.include_router(auth_router)
app.include_router(category_router)
app.include_router(product_router)
app.include_router(order_router)
app.include_router(productfield_router)
app.include_router(productfieldoption_router)
app.include_router(checkout_router)
app.include_router(orderitem_router)
app.include_router(orderitemfieldvalue_router)
app.include_router(mpesa_router)
app.include_router(mpesa_callback_router)

#allow access from all servers
app.add_middleware(CORSMiddleware,  allow_origins=["http://localhost:3000","https://no-limit-frontend.vercel.app",],allow_credentials=True,allow_headers=["*"],allow_methods=["*"])



# app.mount(
#     "/uploads",
#     StaticFiles(directory="uploads"),
#     name="uploads"
# )     #if you database has /uploads/yaga   the online link will be {link}/uploads/yaga


#rate limiter code below 

#custom identifier that pulls user id from request state or headers
async def get_user_id_identifier(request:Request)->str:
    if hasattr(request.state,"user")and request.state.user:
        return f"user:{request.state.user.id}"

#fallbacks to ip if user hasnet logged in or registered
    auth_header=request.headers.get("Authorization")
    if auth_header:
        return f"token:{auth_header}"   
    return f"ip:{request.client.host}" 

#custom callback:changes the default 429 error message
async def custom_callback(request:Request,response,pexpire:int):
    #pexpire is the milliseconds left till the rate limit resets
    seconds_left=max(1,pexpire//1000)
    raise HTTPException(
        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
        detail={
            "error":"slow down!",
            "message":f"You have exceeded your limit, please try again in {seconds_left}seconds.",
            "retry_after_seconds":seconds_left
        }
    )




# no rate limit here: Docker calls this every few seconds
@app.get("/health")
def health():
    return {"status": "ok"}


#apply to a route using custom identifier and callback in 
#create routes and access resources 
@app.get("/",
         dependencies=[
             Depends(RateLimiter(times=10,minutes=1,identifier=get_user_id_identifier,callback=custom_callback))
         ])
def read_root():
    return{"Hello":"world!"}

