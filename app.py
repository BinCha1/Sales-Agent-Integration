import sys
import os


import uvicorn
from fastapi import FastAPI

from shopify.webhook import shopify
from woocommerce.webhook import woocommerce
from woocommerce.loggers import setup_logging
from config import APP_HOST, APP_PORT

# Initialize logging
setup_logging()

# Add the project root to sys.path using an absolute path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

app = FastAPI(title="Ecommerce Webhook Handler")

app.include_router(shopify.router)
app.include_router(woocommerce.router)


@app.get("/", include_in_schema=False)
async def root():
    return {"status": "Ecommerce Webhook Handler Running"}


if __name__ == "__main__":
    uvicorn.run(app, host=APP_HOST, port=APP_PORT)
