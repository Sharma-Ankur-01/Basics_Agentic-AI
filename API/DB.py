import sqlite3
from fastapi import FastAPI, Form

app = FastAPI ()

DB_NAME = "test.db"

# def create_db():
#     conn = sqlite3.connect(DB_NAME)
#     cursor = conn. cursor ()
#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS customers ( 
#             id INTEGER PRIMARY KEY AUTOINCREMENT, 
#             name TEXT, 
#             email TEXT)
#     """)
#     conn.commit()
#     conn.close()

# create_db()

@app.post('/customers')
def create_customer(name: str = Form(...), email: str = Form(...)):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor. execute(
        "INSERT INTO customers (name, email) VALUES (?, ?)", (name, email)
    )
    conn.commit()
    conn.close()
    return {"status": "customer added", "name": name, "email": email}

@app.post('/add-customers-form')
async def create_form(
    name: str = Form(...),
    email: int = Form(...) ):
    return {
        'status': 'customer added',
        'name': name,
        'email': email
    }

@app.get('/customers')
def get_customers():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM customers')
    rows = cursor.fetchall()
    conn.close()

    customers = [{'id': r[0], 'name': r[1], 'email': r[2]} for r in rows]
    return customers

@app.put('/customers/{id}')
async def update_customer(
    id: int,
    name: str = Form(...),
    email: str = Form(...) ):
    return {
        'status': 'customer updated',
        'name': name,
        'email': email
    }

@app.patch("/customers/{id}")
def update_customer(id: int, name: str= Form()):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("UPDATE customers SET name = ? WHERE id = ?", (name, id))
    conn.commit()
    conn.close()
    return {'status': 'customer updated',"name": name}

@app.delete("/customers/{id}")
def update_customer(id: int):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM customers WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return {'status': 'customer deleted','id': id}