from sqlalchemy.ext.asyncio import AsyncSession
from notes.repositories import create_note, get_notes_for_user

from core.logging import logger


async def create_user_note(
    db: AsyncSession,
    *,
    user_id: int,
    title: str,
    content: str,
):
    """
    Create a new note for a user.
    This function validates the note title and creates a new note in the database
    for the specified user. It ensures that the title is not empty before proceeding
    with note creation.
    Args:
        db (AsyncSession): The asynchronous database session for executing queries.
        user_id (int): The unique identifier of the user who owns the note.
        title (str): The title of the note. Must not be empty or contain only whitespace.
        content (str): The content/body of the note.
    Returns:
        The created note object from the database.
    Raises:
        ValueError: If the title is empty or contains only whitespace characters.
    """
    if not title.strip():
        raise ValueError("Title cannot be empty")
    
    logger.info(
        "Note created",
        extra={
            "user_id": user_id,
            "note_title": title
        }
    )

    return await create_note(
        db,
        user_id=user_id,
        title=title,
        content=content,
    )

async def list_user_notes(
    db: AsyncSession,
    *,
    user_id: int,
):
    """
    Retrieve all notes belonging to a specific user.

    Args:
        db (AsyncSession): The asynchronous database session for executing queries.
        user_id (int): The unique identifier of the user whose notes are to be retrieved.

    Returns:
        list: A list of note objects associated with the specified user.
    """
    return await get_notes_for_user(db, user_id=user_id)
