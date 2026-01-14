
from fastapi import FastAPI, UploadFile, Depends
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="EasyTax Cloud")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "EasyTax Cloud running"}
