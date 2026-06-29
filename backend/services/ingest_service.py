import os
import re
import uuid

from pypdf import PdfReader

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from backend.config import settings

from backend.utils.chroma_manager import (
    collection,
    generate_embedding
)


# ==========================================
# TEXT SPLITTER
# ==========================================

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.CHUNK_SIZE,
    chunk_overlap=settings.CHUNK_OVERLAP
)


# ==========================================
# PDF TEXT EXTRACTION
# ==========================================

def extract_text_from_pdf(file_path: str):
    """
    Extract text page-by-page from PDF.
    """

    reader = PdfReader(file_path)

    pages = []

    for page_number, page in enumerate(reader.pages):

        text = page.extract_text()

        if text:

            pages.append({
                "page": page_number + 1,
                "text": text
            })

    return pages


# ==========================================
# STRUCTURE-AWARE SECTION SPLITTING
# ==========================================

def split_into_sections(text: str):
    """
    Split text into structured sections.

    Returns:
    [
        {
            "section_title": "...",
            "content": "..."
        }
    ]
    """

    pattern = r'(\n\d+\.\d+.*)'

    parts = re.split(pattern, text)

    sections = []

    current_title = "General"

    current_content = ""

    for part in parts:

        part = part.strip()

        if not part:

            continue

        # ==================================
        # DETECT SECTION HEADINGS
        # ==================================

        if re.match(r'^\d+\.\d+', part):

            if current_content:

                sections.append({
                    "section_title": current_title,
                    "content": current_content.strip()
                })

            current_title = part

            current_content = ""

        else:

            current_content += "\n" + part

    # ======================================
    # FINAL SECTION
    # ======================================

    if current_content:

        sections.append({
            "section_title": current_title,
            "content": current_content.strip()
        })

    return sections


# ==========================================
# PDF INGESTION
# ==========================================

def ingest_pdf(file_path: str):
    """
    Enterprise-style PDF ingestion:
    - structure-aware chunking
    - metadata enrichment
    - recursive chunk splitting
    """

    filename = os.path.basename(file_path)

    pages = extract_text_from_pdf(file_path)

    documents = []
    metadatas = []
    ids = []

    for page_data in pages:

        page_number = page_data["page"]

        # ==================================
        # STRUCTURE-AWARE SPLITTING
        # ==================================

        sections = split_into_sections(
            page_data["text"]
        )

        for section in sections:

            section_title = section[
                "section_title"
            ]

            section_content = section[
                "content"
            ]

            # ==============================
            # RECURSIVE SPLITTING
            # ==============================

            chunks = text_splitter.split_text(
                section_content
            )

            for chunk in chunks:

                chunk_id = str(uuid.uuid4())

                documents.append(chunk)

                # ==========================
                # METADATA ENRICHMENT
                # ==========================

                metadatas.append({
                    "source": filename,
                    "page": page_number,
                    "section": section_title
                })

                ids.append(chunk_id)

    # ======================================
    # GENERATE EMBEDDINGS
    # ======================================

    embeddings = [
        generate_embedding(doc)
        for doc in documents
    ]

    # ======================================
    # STORE IN CHROMADB
    # ======================================

    collection.add(
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )

    return {
        "status": "success",
        "filename": filename,
        "chunks_added": len(documents)
    }