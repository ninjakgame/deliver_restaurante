from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User, Product
from ..schemas import ProductIn
from ..security import current_user, require_roles

router = APIRouter(prefix="/api/v1", tags=["Catálogo"])

@router.get("/restaurantes")
def restaurants(db: Session = Depends(get_db)):
    return [{"id": u.id, "name": u.name} for u in db.query(User).filter_by(role="restaurante").all()]

@router.get("/restaurantes/{restaurant_id}/cardapio")
def menu(restaurant_id: int, db: Session = Depends(get_db)):
    return [{"id":p.id,"restaurant_id":p.restaurant_id,"name":p.name,"description":p.description,"price":p.price,"category":p.category,"active":p.active} for p in db.query(Product).filter_by(restaurant_id=restaurant_id, active=True).all()]

@router.post("/produtos", status_code=201)
def add_product(data: ProductIn, db: Session = Depends(get_db), user: User = Depends(require_roles("restaurante"))):
    p = Product(restaurant_id=user.id, **data.model_dump())
    db.add(p); db.commit(); db.refresh(p)
    return {"id": p.id, "name": p.name, "price": p.price, "active": p.active}

@router.patch("/produtos/{product_id}/ativacao")
def toggle_product(product_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles("restaurante"))):
    p = db.get(Product, product_id)
    if not p: raise HTTPException(404, "Produto não encontrado")
    if p.restaurant_id != user.id: raise HTTPException(403, "Produto pertence a outro restaurante")
    p.active = not p.active; db.commit()
    return {"id": p.id, "active": p.active}
