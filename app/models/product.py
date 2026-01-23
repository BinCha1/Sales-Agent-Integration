from typing import List, Optional, Dict
from pydantic import BaseModel


class Variant(BaseModel):
    size: Optional[str]
    color: Optional[str]
    price: float
    stock: int
    attributes: Dict[str, str] = {}


class ProductDocument(BaseModel):
    # Identity
    product_id: int
    name: str
    vendor: str
    status: str

    # Semantics
    category: Optional[str]
    description: Optional[str]

    # Pricing
    price_min: float
    price_max: float
    currency: str = "NPR"

    # Inventory
    total_inventory: int
    variants: List[Variant]

    # Media
    image: Optional[str]

    # Discovery
    tags: List[str]

    # Freshness
    updated_at: str
