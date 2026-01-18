from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from notes.models import Note


async def create_note(
    db: AsyncSession,
    *,
    user_id: int,
    title: str,
    content: str,
) -> Note:
    """
    Create a new note in the database.
    This function creates a new Note object with the provided details and persists
    it to the database. The note is associated with a user and contains a title
    and content.
    Args:
        db (AsyncSession): The asynchronous database session for executing queries.
        user_id (int): The ID of the user who owns the note.
        title (str): The title of the note.
        content (str): The content/body of the note.
    Returns:
        Note: The created Note object with all fields populated, including any
              database-generated values.
    Raises:
        SQLAlchemyError: If a database error occurs during commit or refresh.
    """
    note = Note(
        user_id=user_id,
        title=title,
        content=content,
    )
    db.add(note)
    await db.commit()
    await db.refresh(note)
    return note

async def get_notes_for_user(
    db: AsyncSession,
    *,
    user_id: int,
) -> list[Note]:
    """
    Retrieve all notes associated with a specific user.

    This asynchronous function queries the database to fetch all notes
    that belong to the given user ID.

    Args:
        db (AsyncSession): The asynchronous database session used to execute the query.
        user_id (int): The unique identifier of the user whose notes are to be retrieved.

    Returns:
        list[Note]: A list of Note objects belonging to the specified user.
                  Returns an empty list if the user has no notes.
    """
    stmt = select(Note).where(Note.user_id == user_id)
    result = await db.execute(stmt)
    return result.scalars().all()

