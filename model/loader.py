import os
from dotenv import load_dotenv
from transformers import pipeline, GenerationConfig
from sentence_transformers import SentenceTransformer
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv()

hf_token = os.getenv("HF_TOKEN")

embedder = SentenceTransformer('all-MiniLM-L6-v2')

generator = pipeline(
    "text2text-generation",
    model="google/flan-t5-small",
    token=hf_token   # ✅ PASS TOKEN HERE
)