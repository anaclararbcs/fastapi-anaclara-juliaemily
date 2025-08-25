from fastapi import FastAPI

app = FastAPI(title= 'API da Ana Clara e da Júlia Emily')

@app.get("/anaclaraejulia")
def hello():
    return("message": "hello world!")