from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from model.base import Base

class Categoria(Base):
    __tablename__ = 'categoria'

    id_categoria = Column(Integer, primary_key=True, autoincrement=True)
    nome_categoria = Column(String(100), nullable=False)

    def __init__(self, nome_categoria):
        self.nome_categoria = nome_categoria