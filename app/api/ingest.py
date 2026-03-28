from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
import tempfile
import shutil
from pathlib import Path

from app.ingestion.service import ingest_demos
from app.api.deps import get_current_user

router = APIRouter(prefix="/ingest", tags=["ingest"])

@router.post("/demo")

def ingest_demo(
                file: UploadFile=File(...),
                current_user = Depends(get_current_user),
):
    if not file.filename or not file.filename.lower().endswith(".dem"):
        raise HTTPException(status_code=400, detail="Only .dem files supported")
    
    MAX_FILE_SIZE = 1024 * 1024 * 1024  # 1 GB

    file.file.seek(0, 2)
    file_size = file.file.tell()
    file.file.seek(0)

    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="Demo file too large (max 1GB)"
        )
    
    with tempfile.NamedTemporaryFile(
        suffix=".dem",
        delete=False
    ) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = Path(tmp.name)
    try:
        match_ids = ingest_demos(
                                    user_id=current_user.id,
                                    demo_paths=tmp_path
                                )
    finally:
        tmp_path.unlink(missing_ok=True)
    
    return {
        "status" : "demos ingested",
        "match_ids" : match_ids,
    }