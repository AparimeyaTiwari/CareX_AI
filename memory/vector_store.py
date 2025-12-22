# memory/vector_store.py
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer
from backend.config.settings import settings
import logging
import uuid

logger = logging.getLogger(__name__)

class PatientVectorStore:
    def __init__(self):
        self.enabled = False
        self.collection = settings.QDRANT_COLLECTION or "patient_memory"
        try:
            # check_compatibility=False avoids client/server minor-version warnings
            self.client = QdrantClient(url=settings.QDRANT_URL, check_compatibility=False)
            self.model = SentenceTransformer("all-MiniLM-L6-v2")
            # Ensure collection exists (safe)
            try:
                cols = [c.name for c in self.client.get_collections().collections]
            except Exception:
                cols = []
            if self.collection not in cols:
                # vector size for all-MiniLM-L6-v2 is 384
                self.client.create_collection(
                    collection_name=self.collection,
                    vectors_config={"size": 384, "distance": "Cosine"}
                )
            self.enabled = True
            logger.info("PatientVectorStore enabled")
        except Exception as e:
            logger.error("PatientVectorStore init failed: %s", e)
            self.enabled = False
            self.client = None
            self.model = None

    def embed_and_store(self, patient_id: str, text: str, metadata: dict):
        if not self.enabled:
            logger.debug("Vector store disabled, skipping embed_and_store")
            return None
        try:
            embedding = self.model.encode(text).tolist()
            point_id = str(uuid.uuid4())
            self.client.upsert(
                collection_name=self.collection,
                points=[{
                    "id": point_id,
                    "vector": embedding,
                    "payload": {
                        "patient_id": patient_id,
                        **metadata
                    }
                }]
            )
            return point_id
        except Exception as e:
            logger.error("embed_and_store failed: %s", e)
            return None

    def search_patient_memory(self, patient_id: str, query: str, limit: int = 5):
        if not self.enabled:
            return []
        try:
            query_embedding = self.model.encode(query).tolist()
            results = self.client.search(
                collection_name=self.collection,
                query_vector=query_embedding,
                limit=limit,
                with_payload=True
            )
            return [r.payload for r in results]
        except Exception as e:
            logger.error("vector search failed: %s", e)
            return []
