"""
Application-level configuration.

Centralized settings for the entire application using Pydantic
for validation and environment variable loading.
"""

import os
from typing import Optional

from dotenv import load_dotenv

load_dotenv()


# Application Settings
APP_NAME: str = os.getenv("APP_NAME", "Shopify Sales Agent")
APP_HOST: str = os.getenv("APP_HOST", "127.0.0.1")
APP_PORT: int = int(os.getenv("APP_PORT", "8000"))
ENV: str = os.getenv("ENV", "development")
DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"



# Logging
LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")


# Elasticsearch
ELASTICSEARCH_URL: str = os.getenv("ELASTICSEARCH_URL", "http://localhost:9200")
ES_INDEX_NAME: str = os.getenv("ES_INDEX_NAME", "shopify_products")
ELASTIC_USER: str = os.getenv("ELASTIC_USER", "elastic")
ELASTIC_PASS: str = os.getenv("ELASTIC_PASS", "changeme")

# Kibana
KIBANA_ES_TOKEN: str = os.getenv("KIBANA_ES_TOKEN", "")

