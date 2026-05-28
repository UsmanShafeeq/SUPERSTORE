import json
import sqlite3
import numpy as np
import requests
import faiss

from django.conf import settings
from sentence_transformers import SentenceTransformer


class EnhancedLLMService:

    # =========================================================
    # MODEL CONFIG
    # =========================================================
    MODEL = "qwen2.5:3b"
    LLM_URL = "http://127.0.0.1:11434/api/generate"

    # =========================================================
    # VECTOR DB
    # =========================================================
    dimension = 384

    try:
        embed_model = SentenceTransformer("all-MiniLM-L6-v2")
        index = faiss.IndexFlatL2(dimension)
        documents = []
    except Exception as e:
        print("FAISS INIT ERROR:", e)
        embed_model = None
        index = None
        documents = []

    # =========================================================
    # DATABASE
    # =========================================================
    DB_PATH = str(settings.BASE_DIR / "db.sqlite3")

    # =========================================================
    # SYSTEM PROMPT
    # =========================================================
    SYSTEM_PROMPT = """
You are a professional AI assistant.

RULES:
- Be smart and natural
- Keep answers concise
- Use context if available
- Behave like ChatGPT
"""

    # =========================================================
    # ADD DOCUMENTS
    # =========================================================
    @classmethod
    def add_documents(cls, texts):

        try:
            if not texts:
                return False

            if not cls.embed_model:
                return False

            embeddings = cls.embed_model.encode(texts)

            embeddings = np.array(embeddings).astype("float32")

            cls.index.add(embeddings)

            cls.documents.extend(texts)

            return True

        except Exception as e:
            print("ADD DOC ERROR:", e)
            return False

    # =========================================================
    # SEARCH DOCUMENTS
    # =========================================================
    @classmethod
    def search_documents(cls, query, top_k=3):

        try:
            if not query:
                return []

            if not cls.documents:
                return []

            q_emb = cls.embed_model.encode([query])

            q_emb = np.array(q_emb).astype("float32")

            distances, indexes = cls.index.search(q_emb, top_k)

            results = []

            for idx in indexes[0]:

                if 0 <= idx < len(cls.documents):
                    results.append(cls.documents[idx])

            return results

        except Exception as e:
            print("SEARCH ERROR:", e)
            return []

    # =========================================================
    # SQLITE BUSINESS CONTEXT
    # =========================================================
    @staticmethod
    def get_sales_context():

        try:
            conn = sqlite3.connect(EnhancedLLMService.DB_PATH)

            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    COUNT(*),
                    COALESCE(SUM(sales),0),
                    COALESCE(AVG(sales),0),
                    COALESCE(MAX(sales),0)
                FROM sales_sale
            """)

            row = cursor.fetchone()

            conn.close()

            if not row:
                return "No sales data available"

            return f"""
BUSINESS DATA:
- Total Orders: {row[0]}
- Total Sales: ₹{float(row[1]):,.2f}
- Average Sale: ₹{float(row[2]):,.2f}
- Max Sale: ₹{float(row[3]):,.2f}
"""

        except Exception as e:
            print("DB ERROR:", e)
            return "Business database unavailable"

    # =========================================================
    # BUILD PROMPT
    # =========================================================
    @classmethod
    def build_prompt(cls, message, conversation_history=None):

        try:

            history = ""

            if conversation_history:

                for item in conversation_history[-5:]:

                    user_msg = item.get("user", "")
                    ai_msg = item.get("ai", "")

                    history += f"""
User: {user_msg}
AI: {ai_msg}
"""

            db_context = cls.get_sales_context()

            rag_docs = cls.search_documents(message)

            rag_context = "\n".join(rag_docs)

            prompt = f"""
{cls.SYSTEM_PROMPT}

================ BUSINESS =================
{db_context}

================ KNOWLEDGE =================
{rag_context}

================ HISTORY =================
{history}

================ USER =================
{message}

================ AI =================
"""

            return prompt

        except Exception as e:
            print("PROMPT ERROR:", e)
            return message

    # =========================================================
    # NORMAL CHAT
    # =========================================================
    @classmethod
    def ask_llm(cls, message, conversation_history=None):

        try:

            prompt = cls.build_prompt(message, conversation_history)

            response = requests.post(
                cls.LLM_URL,
                json={
                    "model": cls.MODEL,
                    "prompt": prompt,
                    "stream": False,
                    "temperature": 0.7,
                },
                timeout=(10, 180),
            )

            response.raise_for_status()

            data = response.json()

            return data.get("response", "No response generated")

        except requests.exceptions.ConnectionError:
            return "Ollama server is offline"

        except requests.exceptions.Timeout:
            return "LLM request timeout"

        except Exception as e:
            print("LLM ERROR:", e)
            return f"Error: {str(e)}"

    # =========================================================
    # STREAMING CHAT
    # =========================================================
    @classmethod
    def ask_llm_streaming(cls, message, conversation_history=None):

        try:

            prompt = cls.build_prompt(message, conversation_history)

            response = requests.post(
                cls.LLM_URL,
                json={
                    "model": cls.MODEL,
                    "prompt": prompt,
                    "stream": True,
                    "temperature": 0.7,
                },
                stream=True,
                timeout=(10, 180),
            )

            response.raise_for_status()

            buffer = ""

            for line in response.iter_lines():

                if not line:
                    continue

                try:

                    decoded = line.decode("utf-8").strip()

                    if not decoded:
                        continue

                    data = json.loads(decoded)

                    token = data.get("response", "")

                    if token:
                        buffer += token

                    if len(buffer) >= 15 or token in [".", "!", "?"]:
                        yield buffer
                        buffer = ""

                except json.JSONDecodeError:
                    continue

                except Exception as e:
                    print("STREAM PARSE ERROR:", e)
                    continue

            if buffer:
                yield buffer

        except Exception as e:
            yield f"Streaming Error: {str(e)}"

    # =========================================================
    # QUERY ROUTER
    # =========================================================
    @staticmethod
    def analyze_query(query):

        try:

            q = query.lower()

            if any(x in q for x in ["sales", "revenue", "profit"]):
                return "sales_agent"

            elif any(x in q for x in ["pdf", "document", "file"]):
                return "rag_agent"

            elif any(x in q for x in ["dashboard", "report"]):
                return "report_agent"

            return "chat_agent"

        except:
            return "chat_agent"

    # =========================================================
    # HEALTH CHECK
    # =========================================================
    @staticmethod
    def get_health_check():

        try:

            r = requests.get("http://127.0.0.1:11434/api/tags", timeout=5)

            r.raise_for_status()

            return {
                "status": "healthy",
                "llm": "online",
                "model": EnhancedLLMService.MODEL,
                "vector_db": "ready",
                "database": "connected",
            }

        except Exception as e:

            return {
                "status": "down",
                "llm": "offline",
                "error": str(e),
            }


# =========================================================
# BACKWARD COMPATIBILITY
# =========================================================
LLMService = EnhancedLLMService
