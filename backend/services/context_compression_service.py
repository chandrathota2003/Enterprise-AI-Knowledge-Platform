import re


def compress_context(
    query: str,
    retrieved_chunks: list,
    min_overlap: int = 2
):
    """
    Compress retrieved chunks by selecting
    highly relevant sentences only.
    """

    query_terms = set(
        query.lower().split()
    )

    compressed_results = []

    for chunk in retrieved_chunks:

        sentences = re.split(
            r'(?<=[.!?])\s+',
            chunk["text"]
        )

        relevant_sentences = []

        for sentence in sentences:

            sentence_words = set(
                sentence.lower().split()
            )

            overlap = query_terms.intersection(
                sentence_words
            )

            # ==========================
            # RELEVANCE THRESHOLD
            # ==========================

            if len(overlap) >= min_overlap:

                relevant_sentences.append(
                    sentence
                )

        compressed_text = " ".join(
            relevant_sentences
        )

        if compressed_text.strip():

            compressed_results.append({
                "text": compressed_text,
                "source": chunk["source"],
                "page": chunk["page"],
                "section": chunk.get(
                    "section",
                    "Unknown"
                )
            })

    return compressed_results