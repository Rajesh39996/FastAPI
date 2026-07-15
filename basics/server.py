from fastapi import FastAPI

app=FastAPI()

@app.get('/products/read')
def get_products():
    return {'message':"getting"}
@app.put('/products/update')
def update_products():
    return{'message':'products updated'}
