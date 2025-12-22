from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer
from backend.config.settings import settings
import uuid, logging

logger = logging.getLogger(__name__)

class PatientVectorStore:
    def __init__(self):
        try:
            self.client = QdrantClient(url=settings.QDRANT_URL, check_compatibility=False)
            self.model = SentenceTransformer("all-MiniLM-L6-v2")
            # ensure collection
            try:
                existing = [c.name for c in self.client.get_collections().collections]
            except Exception:
                existing = []
            if settings.QDRANT_COLLECTION not in existing:
                self.client.create_collection(
                    collection_name=settings.QDRANT_COLLECTION,
                    vectors_config={"size": 384, "distance": "Cosine"}
                )
            self.enabled = True
        except Exception as e:
            logger.error("Qdrant init failed: %s", e)
            self.enabled = False

    def embed_and_store(self, patient_id, text, metadata):
        if not self.enabled:
            return None
        emb = self.model.encode(text).tolist()
        pid = str(uuid.uuid4())
        self.client.upsert(
            collection_name=settings.QDRANT_COLLECTION,
            points=[{"id": pid, "vector": emb, "payload": {"patient_id": patient_id, **metadata}}]
        )
        return pid
