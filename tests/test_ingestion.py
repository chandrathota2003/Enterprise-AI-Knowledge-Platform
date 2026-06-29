from backend.services.ingest_service import ingest_pdf


result = ingest_pdf(
    "sample.pdf"
)

print(result)