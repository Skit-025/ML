# from fastapi import FastAPI
# app=FastAPI()

# @app.post('/student')
# async def std_api(name:str=None,age:int=17,course:str='Engineering'):
#     if age<18:
#         return{
#             "Error":'Invalid age/Under age',
#             'is_adult':False
#         }
#     elif age>=18:
#         return{
#     "message": f"Welcome {name}",
#     "your_course": f"{course}",
#     "your_age": age,
#     "is_adult": True


#Student api

# from pydantic import BaseModel,Field
# from fastapi import FastAPI

# app=FastAPI()

# class Student(BaseModel):
#     name:str=Field(...,min_length=3,max_length=50)
#     age:int=Field(...,gt=0,lt=100)
#     course:str=Field(...,min_length=3,max_length=50)

# @app.post('/student')
# async def std_api(student: Student):
#     if student.age < 18:
#         return{
#             "Error":'Invalid age/Under age',
#             'is_adult':False
#         }
#     elif student.age>=18:
#         return{
#     "message": f"Welcome {student.name}",
#     "your_course": f"{student.course}",
#     "your_age": student.age,
#     "is_adult": True
# }
    
#Book api request body.....

# from pydantic import BaseModel,Field
# from fastapi import FastAPI

# app=FastAPI()

# class Books(BaseModel):
#     title:str=Field(...,min_length=10,max_length=20)
#     author:str=Field(...,min_length=2,max_length=30)
#     pages:int=Field(gt=0,lt=2000)
#     price:float=Field(gt=0,lt=1000000)

# @app.post('/books')
# async def book_store(books:Books):
#     is_long = books.pages >= 300
#     discounted = round(books.price - books.price * 0.1, 2)
#     return {
#         "message": f"Book '{books.title}' registered successfully!",
#         "author": books.author,
#         "is_long_book": is_long,
#         "discounted_price": discounted
#     }

#path parameters
# from fastapi import FastAPI

# app=FastAPI()

# @app.get('/user/{user_id}/post/{post_id}')
# async def functiona(user_id:int,post_id:int):
#     return{
#     "user_id": user_id,
#     "post_id": post_id,
#     "message": f"Fetching post {post_id} of user {user_id}"
#     }

#Query parameters
# from fastapi import FastAPI

# app=FastAPI()

# @app.get('/products')
# async def tory(category:str,min_price:float,max_price:float,in_stock):
#     return {
#     "category": category,
#     "price_range": f"{min_price} to {max_price}",
#     "in_stock": in_stock,
#     "message": f"Showing electronics between {min_price} and {max_price}"
# }

# # request body
# from pydantic import BaseModel ,Field
# from fastapi import FastAPI

# app=FastAPI()

# class Demo(BaseModel):
#     product:str = Field(...,min_length=3,max_length=50)
#     quantity:int= Field(...,gt=0,lt=1000)
#     price_per_unit:float= Field(...,gt=0)

# @app.post('/')
# async def adi(demo:Demo):
#     return{
#     "product": demo.product,
#     "quantity": demo.quantity,
#     "total_price":demo.price_per_unit*demo.quantity ,
#     "message": f"Order placed for {demo.quantity} x {demo.product}"
#     }

#mixed one

from pydantic import BaseModel ,Field
from fastapi import FastAPI

app=FastAPI()

class Demo(BaseModel):
    product:str = Field(...,min_length=3,max_length=50)
    quantity:int= Field(...,gt=0,lt=1000)
    price_per_unit:float= Field(...,gt=0)

@app.post('/shop/{shop_id}/order')
async def adi(shop_id: int,discount:int ,demo:Demo):
    total_price=demo.price_per_unit*demo.quantity
    discount_is=total_price*(discount/100)
    final_price=demo.price_per_unit*demo.quantity - discount_is
    return {
    "shop_id": shop_id,
    "product": demo.product,
    "total_before_discount": total_price,
    "discount_applied": f'{discount}%',
    "final_price": final_price,
    "message": f"Order placed at shop {shop_id} at price {final_price}"
    }