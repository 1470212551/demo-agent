from langchain_openai import ChatOpenAI
from app.core.config import settings

def init_llm(cfg: dict) -> ChatOpenAI:
    return ChatOpenAI(
        model=cfg["model_name"],
        api_key=cfg["api_key"],
        base_url=settings.LLM_BASE_URL,
        streaming=True,
        temperature=0.1,
    )

def init_think_llm(cfg: dict) -> ChatOpenAI:
    return ChatOpenAI(
        model=cfg.get("model_name_thinking") or cfg["model_name"],
        api_key=cfg["api_key"],
        base_url=settings.LLM_BASE_URL,
        streaming=True,
        temperature=0.1,
    )
