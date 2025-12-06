from pydantic import BaseModel, Field

# Schema de mensagem de sucesso/erro
class MensagemSchema(BaseModel):
    message: str = Field(..., description="Mensagem de resposta")


# Schema de erro
class ErrorSchema(BaseModel):
    error: str = Field(..., description="Mensagem de erro")
