from sqlalchemy import Column, String, Integer, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from model.base import Base 

class Orcamento(Base):
    __tablename__ = 'orcamento'

    id_orcamento = Column(Integer, primary_key=True, autoincrement=True)
    nome_orcamento = Column(String(100), nullable=False)
    mes = Column(Integer, nullable=False)
    ano = Column(Integer, nullable=False)
    valor_total = Column(Float, nullable=False)
    categoria_id = Column(Integer, ForeignKey('categoria.id_categoria'), nullable=True)

    categoria = relationship("Categoria")

    def __init__(self, mes, ano, valor_total, categoria_id=None):
        self.mes = mes
        self.ano = ano
        self.valor_total = valor_total
        self.categoria_id = categoria_id