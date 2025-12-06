from sqlalchemy import Column, String, Integer, Date, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from model.base import Base

class Gastos(Base):
    __tablename__ = 'gastos'

    id_gastos = Column(Integer, primary_key=True, autoincrement=True)
    descricao = Column(String(255), nullable=False)
    valor = Column(Float, nullable=False)
    data_gasto = Column(Date)
    categoria_id = Column(Integer, ForeignKey('categoria.id_categoria'), nullable=True)

    categoria = relationship("Categoria")

def __init__(self, descricao, valor, data_gasto, categoria_id=None):
        self.descricao = descricao
        self.valor = valor
        self.data_gasto = data_gasto
        self.categoria_id = categoria_id