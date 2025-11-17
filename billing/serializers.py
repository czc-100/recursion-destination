from typing import Any, Dict, List
from pydantic import BaseModel, Field, validator

class InvoiceLineItem(BaseModel):
    id: int
    description: str = Field(..., min_length=1)
    quantity: int = Field(..., gt=0)
    price: float = Field(..., gt=0)

    @validator('description')
    def validate_description(cls, value: str) -> str:
        if not value:
            raise ValueError('Description is required')
        return value

class Invoice(BaseModel):
    id: int
    customer_name: str = Field(..., min_length=1)
    line_items: List[InvoiceLineItem]

    @validator('customer_name')
    def validate_customer_name(cls, value: str) -> str:
        if not value:
            raise ValueError('Customer name is required')
        return value

    @validator('line_items')
    def validate_line_items(cls, value: List[InvoiceLineItem]) -> List[InvoiceLineItem]:
        if not value:
            raise ValueError('At least one line item is required')
        return value