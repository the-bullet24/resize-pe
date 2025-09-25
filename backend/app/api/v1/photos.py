from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_photos():
    return {"photos": ["photo1.jpg", "photo2.jpg"]}
