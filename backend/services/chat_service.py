from backend.database.db import (
    SessionLocal
)

from backend.database.models import (
    ChatSession,
    ChatMessage
)


def create_session():

    db = SessionLocal()

    try:

        session = ChatSession()

        db.add(session)

        db.commit()

        db.refresh(session)

        return session.id

    finally:

        db.close()


def add_message(
    session_id: int,
    role: str,
    message: str
):

    db = SessionLocal()

    try:

        msg = ChatMessage(
            session_id=session_id,
            role=role,
            message=message
        )

        db.add(msg)

        db.commit()

    finally:

        db.close()


def get_recent_messages(
    session_id: int,
    limit: int = 5
):

    db = SessionLocal()

    try:

        messages = (
            db.query(ChatMessage)
            .filter(
                ChatMessage.session_id == session_id
            )
            .order_by(
                ChatMessage.created_at.desc()
            )
            .limit(limit)
            .all()
        )

        return list(
            reversed(messages)
        )

    finally:

        db.close()


def get_sessions(limit: int = 30):

    db = SessionLocal()

    try:

        sessions = (
            db.query(ChatSession)
            .order_by(
                ChatSession.created_at.desc()
            )
            .limit(limit)
            .all()
        )

        session_items = []

        for session in sessions:

            first_user_message = (
                db.query(ChatMessage)
                .filter(
                    ChatMessage.session_id == session.id,
                    ChatMessage.role == "user"
                )
                .order_by(
                    ChatMessage.created_at.asc()
                )
                .first()
            )

            latest_message = (
                db.query(ChatMessage)
                .filter(
                    ChatMessage.session_id == session.id
                )
                .order_by(
                    ChatMessage.created_at.desc()
                )
                .first()
            )

            title = (
                first_user_message.message
                if first_user_message
                else "New chat"
            )

            session_items.append({
                "id": session.id,
                "title": title[:80],
                "created_at": session.created_at,
                "updated_at": (
                    latest_message.created_at
                    if latest_message
                    else session.created_at
                )
            })

        return session_items

    finally:

        db.close()


def get_session_messages(
    session_id: int
):

    db = SessionLocal()

    try:

        messages = (
            db.query(ChatMessage)
            .filter(
                ChatMessage.session_id == session_id
            )
            .order_by(
                ChatMessage.created_at.asc()
            )
            .all()
        )

        return [
            {
                "id": message.id,
                "role": message.role,
                "content": message.message,
                "created_at": message.created_at
            }
            for message in messages
        ]

    finally:

        db.close()
