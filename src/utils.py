#добавим здесь функции валидации для загрузки файла
import pdfplumber
from fastapi import HTTPException, UploadFile, status
from config import settings
import errors
async def file_size_validate(file: UploadFile) -> None:
    file.file.seek(0,2)
    size = file.file.tell()
    await file.seek(0)

    max_size = settings.max_pdf_size_mb * 1024 * 1024

    if size > max_size:
        raise HTTPException(
            status_code=status.HTTP_413_CONTENT_TOO_LARGE,
            detail=errors.FILE_TOO_LARGE,
        )

async def extracting_text(file: UploadFile) -> str:
    try:
        with pdfplumber.open(file.file) as pdf:            
            text = ""
            for page in pdf.pages:
                text+= page.extract_text() or ""
            if not text.strip():
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                    detail=errors.EMPTY_PDF
                )
            return text

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=errors.INVALID_FILE_TYPE
        )
    finally:
        await file.seek(0)



