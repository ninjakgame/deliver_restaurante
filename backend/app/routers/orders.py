import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User, Product, Order
from ..schemas import OrderIn
from ..security import current_user, require_roles

router = APIRouter(prefix="/api/v1", tags=["Pedidos e pagamentos"])

@router.post("/pedidos", status_code=201)
def create_order(data: OrderIn, db: Session = Depends(get_db), user: User = Depends(require_roles("cliente"))):
    restaurant = db.get(User, data.restaurant_id)
    if not restaurant or restaurant.role != "restaurante": raise HTTPException(404, "Restaurante não encontrado")
    if not data.items: raise HTTPException(422, "O pedido precisa ter itens")
    snapshot=[]; total=0.0
    for item in data.items:
        p=db.get(Product,item.product_id)
        if not p or not p.active or p.restaurant_id != restaurant.id: raise HTTPException(422, f"Produto {item.product_id} indisponível")
        snapshot.append({"product_id":p.id,"name":p.name,"unit_price":p.price,"quantity":item.quantity})
        total += p.price*item.quantity
    order=Order(customer_id=user.id,restaurant_id=restaurant.id,items_json=json.dumps(snapshot,ensure_ascii=False),total=round(total,2))
    db.add(order); db.commit(); db.refresh(order)
    return order_out(order)

def order_out(o):
    return {"id":o.id,"customer_id":o.customer_id,"restaurant_id":o.restaurant_id,"items":json.loads(o.items_json),"total":o.total,"status":o.status,"payment_status":o.payment_status,"courier_id":o.courier_id,"created_at":o.created_at.isoformat()}

@router.get("/pedidos")
def list_orders(db: Session=Depends(get_db), user: User=Depends(current_user)):
    q=db.query(Order)
    if user.role=="cliente": q=q.filter_by(customer_id=user.id)
    elif user.role=="restaurante": q=q.filter_by(restaurant_id=user.id)
    elif user.role=="entregador": q=q.filter_by(courier_id=user.id)
    return [order_out(o) for o in q.order_by(Order.id.desc()).all()]

@router.get("/pedidos/{order_id}")
def get_order(order_id:int, db:Session=Depends(get_db), user:User=Depends(current_user)):
    o=db.get(Order,order_id)
    if not o: raise HTTPException(404,"Pedido não encontrado")
    if user.role=="cliente" and o.customer_id!=user.id or user.role=="restaurante" and o.restaurant_id!=user.id or user.role=="entregador" and o.courier_id!=user.id: raise HTTPException(403,"Acesso negado")
    return order_out(o)

@router.post("/pedidos/{order_id}/pagamentos")
def simulate_payment(order_id:int, db:Session=Depends(get_db), user:User=Depends(require_roles("cliente"))):
    o=db.get(Order,order_id)
    if not o or o.customer_id!=user.id: raise HTTPException(404,"Pedido não encontrado")
    if o.payment_status=="aprovado": return {"message":"Pagamento já aprovado","order":order_out(o)}
    # Protótipo acadêmico: pagamento simulado. Nenhum dado financeiro real é coletado.
    o.payment_status="aprovado"; o.status="recebido"; db.commit()
    return {"message":"Pagamento de demonstração aprovado","order":order_out(o)}

@router.patch("/pedidos/{order_id}/status")
def restaurant_status(order_id:int, status:str, db:Session=Depends(get_db), user:User=Depends(require_roles("restaurante"))):
    allowed={"recebido","em_preparacao","pronto"}
    o=db.get(Order,order_id)
    if not o or o.restaurant_id!=user.id: raise HTTPException(404,"Pedido não encontrado")
    if status not in allowed: raise HTTPException(422,"Status inválido")
    if o.payment_status!="aprovado": raise HTTPException(409,"Pedido ainda não foi pago")
    o.status=status; db.commit(); return order_out(o)
