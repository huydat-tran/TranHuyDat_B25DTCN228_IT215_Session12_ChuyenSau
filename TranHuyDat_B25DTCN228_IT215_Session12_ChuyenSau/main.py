from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session
from database import get_db, engine, Base
from schemas import ShipmentUpdate
from typing import Any
from datetime import datetime
import services

Base.metadata.create_all(bind=engine)

app = FastAPI()


def build_response(
    status_code: int, message: str, error: str | None, data: Any, path: str
):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }


@app.put("/shipments/{shipment_id}")
def update_shipment(
    shipment_id: int,
    payload: ShipmentUpdate,
    request: Request,
    db: Session = Depends(get_db),
):
    updated_shipment = services.update_shipment_service(db, shipment_id, payload)

    response_data = {
        "id": updated_shipment.id,
        "tracking_code": updated_shipment.tracking_code,
        "receiver_name": updated_shipment.receiver_name,
        "delivery_address": updated_shipment.delivery_address,
    }

    return build_response(
        status_code=200,
        message="Cập nhật đơn giao hàng thành công",
        error=None,
        data=response_data,
        path=request.url.path,
    )
