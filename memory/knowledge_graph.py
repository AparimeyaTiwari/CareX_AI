# memory/knowledge_graph.py
from neo4j import GraphDatabase
from backend.config.settings import settings
import logging

logger = logging.getLogger(__name__)

class KnowledgeGraph:
    """
    Safe Neo4j wrapper. If NEO4J_URI is not set or auth fails,
    the instance will disable writes instead of raising.
    """

    def __init__(self):
        self.enabled = False
        self.driver = None
        uri = settings.NEO4J_URI
        user = settings.NEO4J_USER
        password = settings.NEO4J_PASSWORD

        if not uri:
            logger.info("KnowledgeGraph disabled: NEO4J_URI not set")
            return

        try:
            self.driver = GraphDatabase.driver(uri, auth=(user, password))
            # quick sanity check
            with self.driver.session() as session:
                session.run("RETURN 1")
            self.enabled = True
            logger.info("KnowledgeGraph enabled")
        except Exception as e:
            logger.error("KnowledgeGraph init failed: %s", e)
            self.enabled = False
            self.driver = None

    def close(self):
        if self.driver:
            self.driver.close()

    def add_daily_status(self, patient_id: str, day: int, pain: int):
        if not self.enabled:
            return
        try:
            query = """
            MERGE (p:Patient {id: $patient_id})
            MERGE (d:Day {day: $day})
            MERGE (p)-[:HAS_DAY]->(d)
            SET d.pain = $pain
            """
            with self.driver.session() as session:
                session.run(query, patient_id=patient_id, day=day, pain=pain)
        except Exception as e:
            logger.error("KnowledgeGraph write failed: %s", e)
