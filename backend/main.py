from fastapi import FastAPI, UploadFile, File

app = FastAPI(title="FinePrint API")


@app.get("/")
def home():
    return {
        "message": "Welcome to the FinePrint API!"
    }


@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "message": "Document uploaded successfully!"
    }