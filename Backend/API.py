from typing import Union

from fastapi import FastiAPI

app = FastAPI()

@app.get("/")
def read_root():
   return {"Hello" : "World"}
   
@app.get("/items{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
   return {"Item_id": item_id, "q": q}