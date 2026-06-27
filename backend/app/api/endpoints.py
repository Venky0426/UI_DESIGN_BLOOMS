from fastapi import APIRouter, HTTPException, Request
from app.models.schemas import ConversionRequest, ConversionResponse
from app.services.conversion_service import ConversionService

router = APIRouter()

@router.post("/convert", response_model=ConversionResponse)
async def convert_question(request: Request, body: ConversionRequest):
    try:
        models = request.app.state.models
        service = ConversionService(models)
        response = service.process_conversion(body)
        return response
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
