import httpx
from src.config import settings
from src.models import ResponseType
from fastapi import HTTPException, status
import src.errors
import json
from pydantic import ValidationError


async def ask_llm(text: str) -> ResponseType:
    async with httpx.AsyncClient(timeout=300) as client:
        try:
            response = await client.post(
                url=f"{settings.ollama_url}/api/generate",
                json={
                    "model": settings.model,
                    "prompt": f'''Extract the following fields from this resume:

1. education — all education, degrees, certifications and training
2. skills — all explicitly listed skills
3. experience — all work experience, including job titles, dates and responsibilities
4. wanted_position — target/current professional position
5. special — other relevant professional information

Do not invent information.
If a field is not present, return null.

Resume:
: 
                    {text}''',
                    "stream": False,
                    "format": ResponseType.model_json_schema()
                }
            )
            response.raise_for_status()

        except httpx.TimeoutException:
            raise HTTPException(
                status_code=status.HTTP_504_GATEWAY_TIMEOUT,
                detail = src.errors.TIMEOUT
            )

        except httpx.RequestError:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=src.errors.LLM_ERROR_OLLAMA_IS_NOT_RUNNING
            )

        except httpx.HTTPStatusError:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=src.errors.LLM_ERROR_BAD_GATEWAY
            )

    try:
        data = response.json()
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=src.errors.MAKING_JSON_ERROR
        )

    try:
        result = json.loads(data["response"])
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail = src.errors.LLM_RESPONSE_JSON_ERROR
        )


    try:
        validated = ResponseType.model_validate(result)
        return validated
    except ValidationError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=src.errors.LLM_ERROR_INCORRECT_OUTPUT
        )

