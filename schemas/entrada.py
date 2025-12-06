from pydantic import BaseModel, Field
from typing import Optional

class EntradaSchema(BaseModel):
    descricao: str = Field(..., description="Descrição da entrada")
    valor: float = Field(..., description="Valor da entrada")
    data_recebimento: str = Field(..., description="Data de recebimento no formato DD-MM-YYYY")


class EntradaUpdateSchema(BaseModel):
    id_entrada: int = Field(..., description="ID da entrada")
    descricao: Optional[str] = Field(None, description="Descrição da entrada")
    valor: Optional[float] = Field(None, description="Valor da entrada")
    data_recebimento: Optional[str] = Field(None, description="Data de recebimento no formato DD-MM-YYYY")


class EntradaViewSchema(BaseModel):
    descricao: str = Field(..., description="Descrição da entrada")
    valor: float = Field(..., description="Valor da entrada")
    data_recebimento: str = Field(..., description="Data de recebimento")

class ListaEntradasSchema(BaseModel):
    entradas: list[EntradaViewSchema]


class EntradaDeleteSchema(BaseModel):
    id_entrada: int = Field(..., description="ID da entrada")