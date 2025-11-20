from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
	return {"mesage": "Hola desde Koyeb"}
