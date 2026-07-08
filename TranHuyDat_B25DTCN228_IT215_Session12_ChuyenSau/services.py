from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import ShipmentModel
from schemas import ShipmentUpdate


def update_shipment_service(
    db: Session, shipment_id: int, shipment_update: ShipmentUpdate
):
    shipment = db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first()

    if not shipment:
        raise HTTPException(status_code=404, detail="Đơn giao hàng không tồn tại")

    update_data = shipment_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(shipment, key, value)

    try:
        db.commit()
        db.refresh(shipment)
    except Exception:
        db.rollback()
        raise Exception("Lỗi Database khi cập nhật đơn hàng")

    return shipment
