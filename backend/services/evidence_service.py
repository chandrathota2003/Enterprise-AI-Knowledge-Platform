def select_best_evidence(
    answer: str,
    retrieved_chunks: list,
    top_k: int = 1
):
    """
    Select chunks that best support
    the generated answer.
    """

    scored_chunks = []

    answer_words = set(
        answer.lower().split()
    )

    for chunk in retrieved_chunks:

        chunk_words = set(
            chunk["text"].lower().split()
        )

        overlap = len(
            answer_words.intersection(
                chunk_words
            )
        )

        scored_chunks.append(
            (overlap, chunk)
        )

    scored_chunks.sort(
        reverse=True,
        key=lambda x: x[0]
    )

    return [
        chunk
        for _, chunk
        in scored_chunks[:top_k]
    ]