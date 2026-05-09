# from fastapi import FastAPI as fp
# from jack import avg

# app = fp()

# @app.get('/{name}')
# async def root(name: str):
#     greeting = f"Hello {name}"
#     average_value = avg(10, 20)
#     print(greeting)
#     print("The average is", average_value)
#     return {
#         "greeting": greeting,
#         "average": average_value
#     }

# from enum import Enum

# from fastapi import FastAPI


# class ModelName(str, Enum):
#     alexnet = "alexnet"
#     resnet = "resnet"
#     lenet = "lenet"


# app = FastAPI()


# @app.get("/models/{model_name}")
# async def get_model(model_name: ModelName):
#     if model_name is ModelName.alexnet:
#         return {"model_name": model_name, "message": "Deep Learning FTW!"}

#     if model_name.value == "lenet":
#         return {"model_name": model_name, "message": "LeCNN all the images"}

#     return {"model_name": model_name, "message": "Have some residuals"}

# from fastapi import FastAPI

# app = FastAPI()

# fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


# @app.get("/items/")
# async def read_item(skip: int = 0, limit: int = 10):
#     return fake_items_db[skip : skip + limit]


from fastapi import FastAPI

app = FastAPI()

fake_items_db = [{"name": f"Adi"}, {"age": 20}, {"msg": "hello skit"}]


@app.get("/search")
async def read_item(name: str, age: int = 18):
    return {
        "name": name,
        "age": age,
        "message": f"Hello {name}, you are {age} years old"
    }