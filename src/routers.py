from fastapi import APIRouter, UploadFile
from src.models import ResponseType
from src.utils import file_size_validate, extracting_text
from src.ollama_handler import ask_llm

router = APIRouter()


@router.post("/pdf", tags=["Работа с PDF"], summary="Основная функция")
async def handle_pdf(file: UploadFile):
    await  file_size_validate(file)
    text = await extracting_text(file)

    result = await ask_llm(text)


    return result


