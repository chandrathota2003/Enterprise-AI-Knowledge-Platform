import os

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
    Depends
)

from sqlalchemy.orm import Session

from backend.config import settings

from backend.database.db import (
    get_db
)

from backend.services.ingest_service import (
    ingest_pdf
)

from backend.services.document_service import (
    create_document
)


router = APIRouter()


@router.post("/upload")
async def upload_documents(
    files: list[UploadFile] = File(...),
    db: Session = Depends(get_db)
):

    results = []

    for file in files:

        if not file.filename.endswith(".pdf"):

            continue

        os.makedirs(
            settings.UPLOAD_DIR,
            exist_ok=True
        )

        file_path = os.path.join(
            settings.UPLOAD_DIR,
            file.filename
        )

        with open(file_path, "wb") as f:

            content = await file.read()

            f.write(content)

        result = ingest_pdf(file_path)

        create_document(
            db=db,
            filename=file.filename,
            chunk_count=result["chunks_added"]
        )

        results.append({
            "filename": file.filename,
            "chunks_added": result["chunks_added"]
        })

    return {
        "message": "Documents uploaded successfully.",
        "documents": results
    }