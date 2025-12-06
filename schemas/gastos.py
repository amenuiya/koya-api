from pydantic import BaseModel, Field
from typing import Optional

# Schema para query parameters (filtros)
class GastoQuerySchema(BaseModel):
    dia: Optional[int] = Field(None, description="Dia do gasto (1-31)")
    mes: Optional[int] = Field(None, description="Mês do gasto (1-12)")
    ano: Optional[int] = Field(None, description="Ano do gasto (ex: 2025)")


# Schemas para Gastos
class GastoSchema(BaseModel):
    descricao: str = Field(..., description="Descrição do gasto")
    valor: float = Field(..., description="Valor do gasto")
    data_gasto: str = Field(..., description="Data do gasto no formato DD-MM-YYYY")
    categoria_id: Optional[int] = Field(None, description="ID da categoria")


class GastoUpdateSchema(BaseModel):
    id_gastos: int = Field(..., description="ID do gasto")
    descricao: Optional[str] = Field(None, description="Descrição do gasto")
    valor: Optional[float] = Field(None, description="Valor do gasto")
    data_gasto: Optional[str] = Field(None, description="Data do gasto no formato DD-MM-YYYY")
    categoria_id: Optional[int] = Field(None, description="ID da categoria")


class GastoViewSchema(BaseModel):
    descricao: str = Field(..., description="Descrição do gasto")
    valor: float = Field(..., description="Valor do gasto")
    data_gasto: str = Field(..., description="Data do gasto")
    categoria_id: Optional[int] = Field(None, description="ID da categoria")


class ListaGastosSchema(BaseModel):
    gastos: list[GastoViewSchema]


class GastoDeleteSchema(BaseModel):
    id_gastos: int = Field(..., description="ID do gasto")