from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, FastAPI!"}
@app.get('/about')
def about():
    return {'message':'welcome to about page'}
@app.get('/contactus')
def contactus():
    return {'message':'welcome to contact us page'}