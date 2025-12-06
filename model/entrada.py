from sqlalchemy import Column, String, Integer, Date, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from model.base import Base

class Entrada(Base):
    __tablename__ = 'entrada'

    id_entrada = Column(Integer, primary_key=True, autoincrement=True)
    descricao = Column(String(255), nullable=True)
    valor = Column(Float, nullable=False)
    data_recebimento = Column(Date, nullable=False)

    def __init__(self, descricao, valor, data_recebimento):
        self.descricao = descricao
        self.valor = valor
        self.data_recebimento = data_recebimento