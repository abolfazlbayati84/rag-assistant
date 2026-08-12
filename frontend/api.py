import os

import requests


API_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000",
)


def get_documents():

    response = requests.get(
        f"{API_URL}/documents"
    )

    response.raise_for_status()

    return response.json()["documents"]


def upload_document(
    uploaded_file,
):

    response = requests.post(
        f"{API_URL}/upload",
        files={
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
            )
        },
    )

    response.raise_for_status()

    return response.json()


def delete_document(
    filename: str,
):

    response = requests.delete(
        f"{API_URL}/documents/{filename}"
    )

    response.raise_for_status()

    return response.json()


def ask_question(
    question: str,
    history: list,
    sources: list[str],
):

    response = requests.post(
        f"{API_URL}/chat",
        json={
            "question": question,
            "history": history,
            "sources": sources,
        },
    )

    response.raise_for_status()

    return response.json()