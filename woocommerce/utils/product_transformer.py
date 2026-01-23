# ==========================================================
# PRODUCT TRANSFORMER
# Converts merged WooCommerce product into Elasticsearch-ready document
# ============================================================

from woocommerce.loggers import get_logger
import re

logger = get_logger("product_transformer")


def strip_html(text):
    """Remove HTML tags from string."""
    if text:
        clean = re.compile("<.*?>")
        return re.sub(clean, "", text).strip()
    return ""


def transform_product_for_es(product):
    """Convert merged WooCommerce product into Elasticsearch-ready document."""
    if not product:
        logger.warning("transform_product_for_es called with empty product")
        return {}

    product_id = product.get("id", "unknown")
    logger.debug(f"Transforming product for ES: ID={product_id}")

    # Flatten attributes for easier search
    flat_attributes = {
        k: list(v) if isinstance(v, (list, tuple)) else [v]
        for k, v in product.get("attributes", {}).items()
    }

    # Transform variants
    variants = []
    for v in product.get("variants", []):
        variants.append(
            {
                "variant_id": str(v.get("id")),
                "attributes": v.get("attributes", {}),
                "price": float(v.get("price") or 0),
                "regular_price": float(v.get("regular_price") or 0),
                "sale_price": float(v.get("sale_price") or 0),
                "stock_quantity": int(v.get("stock_quantity") or 0),
                "stock_status": v.get("stock_status"),
            }
        )

    
    doc = {
        "product_id": str(product.get("id")),
        "name": product.get("name"),
        "description": strip_html(product.get("description")),
        "short_description": strip_html(product.get("short_description")),
        "categories": product.get("categories", []),
        "tags": product.get("tags", []),
        "brands": product.get("brands", []),
        "images": product.get("images", []),
        "attributes": flat_attributes,
        "variants": variants,
    }
    logger.debug(f"Transformation complete for product {product.get('id', 'unknown')}")
    return doc
    
