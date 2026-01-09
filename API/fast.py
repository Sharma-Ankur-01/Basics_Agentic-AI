from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def read_root():
    return {'first':'one', 'second':'two'}

@app.get('/call/start/')
def read_call_start():
    return {'call':'call 123...', 'start':'beginning'}

# for curated port number: uvicorn <file name>:<app> --reload --port <port number you want>
# ex: uvicorn fast:app --reload --port 8001 //--> returns: http://127.0.0.1:8001

@app.get('/hello/{name}')
def greeting(name:str):
    return {'greeting':f'hello {name}',
            'name length': len(name)}

@app.get('/info')
def info(age: int, city: str = 'Unknown'):
    return{'age' : age,
           'city' : city,
           'adult' : age >= 18}

# part-2

fpi = FastAPI()

@fpi.get('/')
def read_root():
    return {'started':'Home'}
            
@fpi.post('/test/{name}')
def test_post(name: str):
    return {'message': 'post func working',
            'name': name,
            'status': 'Success'}

# part-3

from pydantic import BaseModel
from fastapi import Form

appn = FastAPI()

@appn.post('/form-items')
async def create_form(
    name: str = Form(...),
    age: int = Form(...),
    description: str = Form(...),
    price: float = Form(...),
    tax: float = Form(...) ):
    return {
        'name': name,
        'age': age,
        'description': description,
        'price': price,
        'tax': tax
    }

class Item(BaseModel):
    name: str 
    age: int 
    descr: str | None = None
    price: float
    tax: float | None = None

@appn.post('/json_item')
async def create_item(item: Item):
    return {'status': 'Item added', 'response':item}

@appn.post('/json_item_2')
async def create_item(item: Item):
    return {'name': item.name, 'age': item.age, 'description': item.descr, 'price': item.price, 'tax': item.tax}