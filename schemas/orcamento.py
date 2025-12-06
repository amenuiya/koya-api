from pydantic import BaseModel, Field
from typing import Optional

# Schema para query parameters (filtros)
class OrcamentoQuerySchema(BaseModel):
    mes: Optional[int] = Field(None, description="Mês do gasto (1-12)")
    ano: Optional[int] = Field(None, description="Ano do gasto (ex: 2025)")


# Schemas para Orcamento
class OrcamentoSchema(BaseModel):
    nome_orcamento: str = Field(..., description="Descrição do orcamento")
    valor_total: float = Field(..., description="Valor total do orçamento")
    mes: int = Field(..., description="Mês do orçamento (1-12)")
    ano: int = Field(..., description="Ano do orçamento (ex: 2025)")
    categoria_id: Optional[int] = Field(None, description="ID da categoria")


class OrcamentoUpdateSchema(BaseModel):
    id_orcamento: int = Field(..., description="ID do orçamento")
    nome_orcamento: Optional[str] = Field(None, description="Descrição do orcamento")
    valor_total: Optional[float] = Field(None, description="Valor total do orçamento")
    mes: Optional[int] = Field(None, description="Mês do orçamento (1-12)")
    ano: Optional[int] = Field(None, description="Ano do orçamento (ex: 2025)")
    categoria_id: Optional[int] = Field(None, description="ID da categoria")


class OrcamentoViewSchema(BaseModel):
    nome_orcamento: str = Field(..., description="Descrição do orcamento")
    valor_total: float = Field(..., description="Valor do orçamento")
    mes: int = Field(..., description="Mês do orçamento (1-12)")
    ano: int = Field(..., description="Ano do orçamento (ex: 2025)")
    categoria_id: Optional[int] = Field(None, description="ID da categoria")

class ListaOrcamentoSchema(BaseModel):
    orcamentos: list[OrcamentoViewSchema]


class OrcamentoDeleteSchema(BaseModel):
    id_orcamento: int = Field(..., description="ID do orçamento")