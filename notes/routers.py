from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import get_db
from core.dependencies import get_current_user
from notes import services
from notes.schemas import NoteCreate, NoteRead


router = APIRouter(
    prefix="/notes",
    tags=["Notes"],
)

@router.post("", response_model=NoteRead)
async def create_note(
    payload: NoteCreate,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user),
):
    """
    Create a new note for the authenticated user.

    This endpoint creates a new note with the provided title and content,
    associating it with the currently authenticated user.

    Args:
        payload (NoteCreate): The request body containing the note data (title and content).
        db (AsyncSession): Database session dependency for executing queries.
        current_user: The currently authenticated user obtained from the authentication dependency.

    Returns:
        The created note object with all its attributes.

    Raises:
        HTTPException: If a ValueError is raised during note creation (status code 400),
                       the error message is returned as the exception detail.
    """
    try:
        return await services.create_user_note(
            db,
            user_id=current_user.id,
            title=payload.title,
            content=payload.content,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.get("", response_model=list[NoteRead])
async def list_notes(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user),
):
    """
    Retrieve all notes for the current authenticated user.

    This endpoint fetches a list of all notes associated with the currently 
    authenticated user from the database.

    Args:
        db (AsyncSession): The asynchronous database session dependency for 
            executing database queries.
        current_user: The current authenticated user obtained from the 
            authentication dependency.

    Returns:
        List[Note]: A list of note objects belonging to the current user.

    Raises:
        HTTPException: If the user is not authenticated or if a database 
            error occurs during retrieval.
    """
    return await services.list_user_notes(
        db,
        user_id=current_user.id,
    )
