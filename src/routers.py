from fastapi import APIRouter, UploadFile
from utils import file_size_validate, extracting_text
from ollama_handler import ask_llm

router = APIRouter()


@router.post("/pdf", tags=["Работа с PDF"], summary="Загрузка pdf")
async def upload_pdf(file: UploadFile):
    await  file_size_validate(file)
    text = await extracting_text(file)

    result = await ask_llm(text)


    return result


