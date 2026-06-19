from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import models, schemas
from app.database import get_db
from app.dependencies import get_current_user
from app.models import StatusEnum

router = APIRouter(prefix="/applications", tags=["Applications"])

@router.get("/", response_model=List[schemas.ApplicationOut])
def list_applications(
    status: Optional[StatusEnum] = Query(None),
    company: Optional[str] = Query(None),
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    q = db.query(models.Application).filter(models.Application.user_id == current_user.id)
    if status:
        q = q.filter(models.Application.status == status)
    if company:
        q = q.filter(models.Application.company.ilike(f"%{company}%"))
    return q.order_by(models.Application.created_at.desc()).offset(skip).limit(limit).all()

@router.post("/", response_model=schemas.ApplicationOut, status_code=201)
def create_application(
    app_in: schemas.ApplicationCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    app = models.Application(**app_in.model_dump(), user_id=current_user.id)
    db.add(app)
    db.commit()
    db.refresh(app)
    return app

@router.get("/{app_id}", response_model=schemas.ApplicationOut)
def get_application(
    app_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    app = db.query(models.Application).filter(
        models.Application.id == app_id,
        models.Application.user_id == current_user.id,
    ).first()
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    return app

@router.patch("/{app_id}", response_model=schemas.ApplicationOut)
def update_application(
    app_id: int,
    updates: schemas.ApplicationUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    app = db.query(models.Application).filter(
        models.Application.id == app_id,
        models.Application.user_id == current_user.id,
    ).first()
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")

    for field, value in updates.model_dump(exclude_unset=True).items():
        setattr(app, field, value)
    db.commit()
    db.refresh(app)
    return app

@router.delete("/{app_id}", status_code=204)
def delete_application(
    app_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    app = db.query(models.Application).filter(
        models.Application.id == app_id,
        models.Application.user_id == current_user.id,
    ).first()
    if not app:
        raise HTTPException(status_code=404, detail="Application not found")
    db.delete(app)
    db.commit()

@router.get("/stats/summary")
def stats(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    apps = db.query(models.Application).filter(models.Application.user_id == current_user.id).all()
    by_status = {}
    for app in apps:
        by_status[app.status.value] = by_status.get(app.status.value, 0) + 1
    return {
        "total": len(apps),
        "by_status": by_status,
        "response_rate": round(
            sum(1 for a in apps if a.status not in [StatusEnum.APPLIED, StatusEnum.WISHLIST]) / len(apps) * 100
            if apps else 0, 1
        ),
    }