# ============================================================
# ELASTICSEARCH SERVICE
# Handles indexing, deleting, and searching products in ES
# ============================================================

import logging
from elasticsearch import Elasticsearch, exceptions
from woocommerce.config import ELASTICSEARCH_URL, ELASTICSEARCH_INDEX_NAME
from woocommerce.utils.product_transformer import transform_product_for_es

logger = logging.getLogger(__name__)


class ElasticsearchService:
    def __init__(self):
        self.es = Elasticsearch(
            ELASTICSEARCH_URL,
            verify_certs=False,
            request_timeout=10,
            max_retries=1,
            retry_on_timeout=False,
        )
        self.index_name = ELASTICSEARCH_INDEX_NAME
        try:
            self.ensure_index_exists()
            logger.info("Elasticsearch connection established")
        except Exception as e:
            logger.warning(f"ES not reachable: {e}")

    def ensure_index_exists(self):
        """Create index with mapping if it doesn't exist."""
        mapping = {
            "mappings": {
                "properties": {
                    "product_id": {"type": "keyword"},
                    "name": {"type": "text", "fields": {"raw": {"type": "keyword"}}},
                    "description": {"type": "text"},
                    "short_description": {"type": "text"},
                    "categories": {"type": "keyword"},
                    "tags": {"type": "keyword"},
                    "brands": {"type": "keyword"},
                    "images": {"type": "keyword"},
                    "attributes": {"type": "object"},
                    "variants": {
                        "type": "nested",
                        "properties": {
                            "variant_id": {"type": "keyword"},
                            "attributes": {"type": "object"},
                            "price": {"type": "double"},
                            "regular_price": {"type": "double"},
                            "sale_price": {"type": "double"},
                            "stock_quantity": {"type": "integer"},
                            "stock_status": {"type": "keyword"},
                        },
                    },
                }
            }
        }

        if not self.es.indices.exists(index=self.index_name):
            try:
                self.es.indices.create(index=self.index_name, body=mapping)
                logger.info(f"Elasticsearch index '{self.index_name}' created")
            except Exception as e:
                logger.error(f"Failed to create ES index: {e}")
        else:
            logger.info(f"Elasticsearch index '{self.index_name}' already exists")

    def index_product(self, product):
        """Index (create or update) a product in Elasticsearch."""
        try:
            doc = transform_product_for_es(product)
            logger.debug(f"Indexing document: {doc.get('product_id')}")
            self.es.index(index=self.index_name, id=doc["product_id"], document=doc)
            logger.info(f"Product {doc['product_id']} successfully indexed in ES")
            return True
        except Exception as e:
            logger.error(f"ES indexing failed for product {product.get('id', 'unknown')}: {e}", exc_info=True)
            return False

    def delete_product(self, product_id):
        """Delete a product from Elasticsearch."""
        logger.info(
            f"delete_product called with product_id: {product_id} (type: {type(product_id)})"
        )
        try:
            response = self.es.delete(index=self.index_name, id=str(product_id))
            logger.info(
                f"Product {product_id} deleted from ES, ES response: {response}"
            )
            return True
        except exceptions.NotFoundError:
            logger.warning(f"Product {product_id} not found in ES to delete")
            return False
        except Exception as e:
            logger.error(f"ES delete failed: {e}")
            return False

    def search_products(self, query_string=None, filters=None):
        """Search products in Elasticsearch."""
        query = {"bool": {"must": [], "filter": []}}

        if query_string:
            query["bool"]["must"].append(
                {
                    "multi_match": {
                        "query": query_string,
                        "fields": ["name^2", "description", "attributes.*"],
                    }
                }
            )
        else:
            query["bool"]["must"].append({"match_all": {}})

        if filters:
            for key, value in filters.items():
                query["bool"]["filter"].append({"term": {key: value}})

        try:
            logger.debug(f"Executing ES search with query: {query}")
            response = self.es.search(index=self.index_name, query=query)
            logger.info(f"ES Search successful. Found {response['hits']['total']['value']} documents.")
            return response["hits"]["hits"]
        except Exception as e:
            logger.error(f"ES search failed: {e}", exc_info=True)
            return []


# Singleton instance
es_service = ElasticsearchService()
