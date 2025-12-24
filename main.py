from fastapi import FastAPI, File, UploadFile
from fastapi.responses import StreamingResponse, FileResponse

app = FastAPI()


@app.post("/files")  # Загрузить олдин файл
async def upload_file(uploaded_file: UploadFile):
    file = uploaded_file.file
    filename = uploaded_file.filename
    with open(f"1_{filename}", "wb") as f:
        f.write(file.read())


@app.post("/multiple_files")  # Загружать несколько файлов
async def upload_file(uploaded_files: list[UploadFile]):
    for uploaded_file in uploaded_files:
            file = uploaded_file.file
            filename = uploaded_file.filename
            with open(f"1_{filename}", "wb") as f: # пишем
                f.write(file.read())


@app.get("/files/{filemane}") # Получить файл
async def get_file(filename: str):
     return FileResponse(filename)


def iterfile(filename:str):
    with open(filename, "rb") as file: # Читаем
        while chunk := file.read(1024 * 1024):
            yield chunk
            

@app.get("/files/streaming/{filemane}") # Получить файл
async def get_streaming_file(filename: str):
    return StreamingResponse(iterfile(filename), media_type="image13/png")