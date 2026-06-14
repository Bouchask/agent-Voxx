from sentence_transformers import SentenceTransformer

embedder = SentenceTransformer(
    "BAAI/bge-m3",
    cache_folder="../../model_store/bge"
)