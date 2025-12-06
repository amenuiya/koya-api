from pydantic import BaseModel, Field
from typing import Optional

class CategoriaSchema(BaseModel):
    nome_categoria: str = Field(..., description="Nome da categoria")


class CategoriaUpdateSchema(BaseModel):
    id_categoria: int = Field(..., description="ID da categoria")
    nome_categoria: Optional[str] = Field(None, description="Nome da categoria")


class CategoriaViewSchema(BaseModel):
    nome_categoria: str = Field(..., description="Nome da categoria")

class ListaCategoriasSchema(BaseModel):
    categorias: list[CategoriaViewSchema]


class CategoriaDeleteSchema(BaseModel):
    id_categoria: int = Field(..., description="ID da categoria")