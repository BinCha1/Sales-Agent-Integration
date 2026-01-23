import requests
from requests.auth import HTTPBasicAuth
from woocommerce.config import (
    WOOCOMMERCE_CONSUMER_KEY,
    WOOCOMMERCE_CONSUMER_SECRET,
    get_product_url,
    list_products_url,
)


def _get_auth():
    """Get HTTPBasicAuth object for WooCommerce API"""
    if not WOOCOMMERCE_CONSUMER_KEY or not WOOCOMMERCE_CONSUMER_SECRET:
        return None
    return HTTPBasicAuth(
        WOOCOMMERCE_CONSUMER_KEY,
        WOOCOMMERCE_CONSUMER_SECRET
    )


def list_products(limit: int = None):
    """Fetch list of products from WooCommerce"""
    products_url = list_products_url()
    auth = _get_auth()
    
    if not auth:
        raise ValueError("Missing WooCommerce credentials")
    
    params = {}
    if limit:
        params["per_page"] = limit
    
    response = requests.get(products_url, auth=auth, params=params)
    
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error fetching products: {response.status_code} - {response.text}")
        return None


def get_product(product_id: int):
    """Fetch a single product from WooCommerce"""
    product_url = get_product_url(product_id)
    auth = _get_auth()
    
    if not auth:
        raise ValueError("Missing WooCommerce credentials")
    
    response = requests.get(product_url, auth=auth)
    
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error fetching product: {response.status_code} - {response.text}")
        return None