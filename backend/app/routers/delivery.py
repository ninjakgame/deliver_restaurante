from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User, Order
from ..security import require_roles
from .orders import order_out

router=APIRouter(prefix="/api/v1/entregas",tags=["Logística"])

@router.get("/disponiveis")
def available(db:Session=Depends(get_db), user:User=Depends(require_roles("entregador"))):
    return [order_out(o) for o in db.query(Order).filter(Order.status.in_(["pronto","em_entrega"]),Order.courier_id.is_(None)).all()]

@router.post("/{order_id}/aceite")
def accept(order_id:int,db:Session=Depends(get_db),user:User=Depends(require_roles("entregador"))):
    o=db.get(Order,order_id)
    if not o: raise HTTPException(404,"Entrega não encontrada")
    if o.status!="pronto" or o.courier_id is not None: raise HTTPException(409,"Entrega indisponível")
    o.courier_id=user.id; o.status="em_entrega"; db.commit(); return order_out(o)

@router.patch("/{order_id}/status")
def update_status(order_id:int,status:str,db:Session=Depends(get_db),user:User=Depends(require_roles("entregador"))):
    o=db.get(Order,order_id)
    if not o or o.courier_id!=user.id: raise HTTPException(404,"Entrega não encontrada")
    if status not in ("em_entrega","entregue"): raise HTTPException(422,"Status inválido")
    o.status=status; db.commit(); return order_out(o)
