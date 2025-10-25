from fastapi import APIRouter, UploadFile, File

router = APIRouter(prefix="/api/v1/audio", tags=["Audio (Dev)"])

@router.post("/upload", response_model=dict)
async def upload_audio(file: UploadFile = File(...)):
    return {"filename": file.filename, "status": "uploaded"}

@router.post("/process", response_model=dict)
async def process_audio(filename: str):
    return {"filename": filename, "status": "processed"}

@router.get("/download", response_model=dict)
async def download_audio(filename: str):
    return {"filename": filename, "status": "ready-for-download"}