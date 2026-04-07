from uuid import UUID
from fastapi import APIRouter, HTTPException
from app.services import utils

router = APIRouter()

@router.delete("/{poll_id}")
def delete_poll(poll_id: UUID):
    if not utils.get_poll(poll_id):
        raise HTTPException(status_code=404, detail="Ese poll no existe")
    
    utils.delete_poll(poll_id)
    
    return {"message": "el poll se borro"}