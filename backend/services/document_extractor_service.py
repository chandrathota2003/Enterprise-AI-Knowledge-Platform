import re


def extract_document_names(
    question: str
):

    matches = re.findall(
        r'([\w\-]+\.pdf)',
        question,
        re.IGNORECASE
    )

    return matches


