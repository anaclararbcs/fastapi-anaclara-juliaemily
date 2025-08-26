from fastapi import FastAPI # type: ignore

app = FastAPI(title='API da Ana Clara e da Júlia Emily')

@app.get("/")
def hello():
    return {"message": "hello world!"}
