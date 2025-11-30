# config.py
import yaml
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Dict, List, Optional
from pathlib import Path


class ColumnSchema(BaseModel):
    name: str
    type: str
    description: Optional[str] = None


class TableSchema(BaseModel):
    description: Optional[str]
    path: str
    columns: List[ColumnSchema]


class Schema(BaseModel):
    tables: Dict[str, TableSchema]


def load_schema(path="schema.yaml") -> Schema:
    with open(path) as f:
        raw = yaml.safe_load(f)
    return Schema(**raw)


class Settings(BaseSettings):
    OPENAI_API_KEY: str
    OPENAI_MODEL_NAME: str = "gpt-3.5-turbo"
    OPENAI_BASE_URL: Optional[str] = None
    PANDASAI_VERBOSE: bool = False
    PANDASAI_CONVERSATIONAL: bool = False

    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8"
    )


# instantiate
settings = Settings()
schema = load_schema()
