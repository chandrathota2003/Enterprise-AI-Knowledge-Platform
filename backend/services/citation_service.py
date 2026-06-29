def build_citations(
    retrieved_chunks: list,
    max_citations: int = 3
):
    """
    Convert retrieved chunks into
    structured citations.
    """

    citations = []

    seen = set()

    for chunk in retrieved_chunks:

        citation_key = (
            chunk.get("source"),
            chunk.get("page"),
            chunk.get("section")
        )

        if citation_key in seen:
            continue

        seen.add(citation_key)

        citations.append({
            "source": chunk.get("source"),
            "page": chunk.get("page"),
            "section": chunk.get(
                "section",
                "Unknown"
            )
        })

        if len(citations) >= max_citations:
            break

    return citations