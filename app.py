from flask_openapi3 import OpenAPI, Info, Tag
from flask_cors import CORS
from sqlalchemy.exc import IntegrityError
from sqlalchemy import extract as db_extract
from datetime import datetime
from model import Session
from model.categoria import Categoria
from model.gastos import Gastos
from model.entrada import Entrada
from model.orcamento import Orcamento
from schemas import *

info = Info(title="Koya API", version="2.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

categoria_tag = Tag(name="Categorias", description="Gerenciamento de categorias")
gasto_tag = Tag(name="Gastos", description="Gerenciamento de gastos")
entrada_tag = Tag(name="Entradas", description="Gerenciamento de entradas")
orcamento_tag = Tag(name="Orçamentos", description="Gerenciamento de orçamentos")

@app.post("/categorias", tags=[categoria_tag], responses={"200": MensagemSchema, "400": ErrorSchema})
def adiciona_categoria(body: CategoriaSchema):
    """Adiciona uma nova categoria"""
    categoria = Categoria(nome_categoria=body.nome_categoria)
    
    try:
        session = Session()
        session.add(categoria)
        session.commit()
        return {"message": "Categoria adicionada com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao adicionar categoria: {str(e)}"}, 400


@app.get("/categorias", tags=[categoria_tag], responses={"200": ListaCategoriasSchema, "400": ErrorSchema})
def listar_categorias():
    """Lista todas as categorias"""
    try:
        session = Session()
        categorias = session.query(Categoria).all()
        
        lista_categorias = []
        for categoria in categorias:
            lista_categorias.append({
                'id_categoria': categoria.id_categoria,
                'nome_categoria': categoria.nome_categoria
            })
        
        return {'categorias': lista_categorias}
    
    except Exception as e:
        return {"error": f"Erro ao listar categorias: {str(e)}"}, 400


@app.put("/categorias", tags=[categoria_tag], responses={"200": MensagemSchema, "400": ErrorSchema, "404": ErrorSchema})
def atualizar_categoria(body: CategoriaUpdateSchema):
    """Atualiza uma categoria existente"""
    try:
        session = Session()
        categoria = session.query(Categoria).filter(Categoria.id_categoria == body.id_categoria).first()
        
        if not categoria:
            return {"error": "Categoria não encontrada"}, 404
        
        if body.nome_categoria:
            categoria.nome_categoria = body.nome_categoria
        
        session.commit()
        return {"message": "Categoria atualizada com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao atualizar categoria: {str(e)}"}, 400


@app.delete("/categorias", tags=[categoria_tag], responses={"200": MensagemSchema, "400": ErrorSchema, "404": ErrorSchema})
def deletar_categoria(body: CategoriaDeleteSchema):
    """Deleta uma categoria existente"""
    try:
        session = Session()
        categoria = session.query(Categoria).filter(Categoria.id_categoria == body.id_categoria).first()
        
        if not categoria:
            return {"error": "Categoria não encontrada"}, 404
        
        session.delete(categoria)
        session.commit()
        return {"message": "Categoria deletada com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao deletar categoria: {str(e)}"}, 400


@app.post("/gastos", tags=[gasto_tag], responses={"200": MensagemSchema, "400": ErrorSchema})
def adicionar_gasto(body: GastoSchema):
    """Adiciona um novo gasto"""
    # Converter string de data para objeto date
    data_gasto = datetime.strptime(body.data_gasto, '%d-%m-%Y').date()
    
    gasto = Gastos(
        descricao=body.descricao,
        valor=body.valor,
        data_gasto=data_gasto,
        categoria_id=body.categoria_id
    )
    
    try:
        session = Session()
        session.add(gasto)
        session.commit()
        return {"message": "Gasto adicionado com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao adicionar gasto: {str(e)}"}, 400


@app.get("/gastos", tags=[gasto_tag], responses={"200": ListaGastosSchema, "400": ErrorSchema})
def listar_gastos(query: GastoQuerySchema):
    """Lista gastos com filtros opcionais (dia, mes, ano)"""
    try:
        session = Session()
        
        query_db = session.query(Gastos)
        
        if query.dia and query.mes and query.ano:
            query_db = query_db.filter(
                db_extract('day', Gastos.data_gasto) == query.dia,
                db_extract('month', Gastos.data_gasto) == query.mes,
                db_extract('year', Gastos.data_gasto) == query.ano
            )
        elif query.mes and query.ano:
            query_db = query_db.filter(
                db_extract('month', Gastos.data_gasto) == query.mes,
                db_extract('year', Gastos.data_gasto) == query.ano
            )
        elif query.ano:
            query_db = query_db.filter(db_extract('year', Gastos.data_gasto) == query.ano)
        
        gastos = query_db.all()
        
        lista_gastos = []
        for gasto in gastos:
            lista_gastos.append({
                'id_gastos': gasto.id_gastos,
                'descricao': gasto.descricao,
                'valor': gasto.valor,
                'data_gasto': gasto.data_gasto.strftime('%d-%m-%Y'),
                'categoria_id': gasto.categoria_id,
                'categoria_nome': gasto.categoria.nome_categoria if gasto.categoria else None
            })
        
        return {'gastos': lista_gastos}
    
    except Exception as e:
        return {"error": f"Erro ao listar gastos: {str(e)}"}, 400


@app.put("/gastos", tags=[gasto_tag], responses={"200": MensagemSchema, "400": ErrorSchema, "404": ErrorSchema})
def atualizar_gasto(body: GastoUpdateSchema):
    """Atualiza um gasto existente"""
    try:
        session = Session()
        gasto = session.query(Gastos).filter(Gastos.id_gastos == body.id_gastos).first()
        
        if not gasto:
            return {"error": "Gasto não encontrado"}, 404
        
        if body.descricao:
            gasto.descricao = body.descricao
        if body.valor:
            gasto.valor = body.valor
        if body.data_gasto:
            gasto.data_gasto = datetime.strptime(body.data_gasto, '%d-%m-%Y').date()
        if body.categoria_id is not None:
            gasto.categoria_id = body.categoria_id
        
        session.commit()
        return {"message": "Gasto atualizado com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao atualizar gasto: {str(e)}"}, 400


@app.delete("/gastos", tags=[gasto_tag], responses={"200": MensagemSchema, "400": ErrorSchema, "404": ErrorSchema})
def deletar_gasto(body: GastoDeleteSchema):
    """Deleta um gasto existente"""
    try:
        session = Session()
        gasto = session.query(Gastos).filter(Gastos.id_gastos == body.id_gastos).first()
        
        if not gasto:
            return {"error": "Gasto não encontrado"}, 404
        
        session.delete(gasto)
        session.commit()
        return {"message": "Gasto deletado com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao deletar gasto: {str(e)}"}, 400


@app.post("/entradas", tags=[entrada_tag], responses={"200": MensagemSchema, "400": ErrorSchema})
def adicionar_entrada(body: EntradaSchema):
    """Adiciona uma nova entrada"""
    data_recebimento = datetime.strptime(body.data_recebimento, '%d-%m-%Y').date()
    
    entrada = Entrada(
        descricao=body.descricao,
        valor=body.valor,
        data_recebimento=data_recebimento
    )
    
    try:
        session = Session()
        session.add(entrada)
        session.commit()
        return {"message": "Entrada adicionada com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao adicionar entrada: {str(e)}"}, 400


@app.get("/entradas", tags=[entrada_tag], responses={"200": ListaEntradasSchema, "400": ErrorSchema})
def listar_entradas():
    """Lista todas as entradas"""
    try:
        session = Session()
        entradas = session.query(Entrada).all()
        
        lista_entradas = []
        for entrada in entradas:
            lista_entradas.append({
                'id_entrada': entrada.id_entrada,
                'descricao': entrada.descricao,
                'valor': entrada.valor,
                'data_recebimento': entrada.data_recebimento.strftime('%d-%m-%Y')
            })
        
        return {'entradas': lista_entradas}
    
    except Exception as e:
        return {"error": f"Erro ao listar entradas: {str(e)}"}, 400


@app.put("/entradas", tags=[entrada_tag], responses={"200": MensagemSchema, "400": ErrorSchema, "404": ErrorSchema})
def atualizar_entrada(body: EntradaUpdateSchema):
    """Atualiza uma entrada existente"""
    try:
        session = Session()
        entrada = session.query(Entrada).filter(Entrada.id_entrada == body.id_entrada).first()
        
        if not entrada:
            return {"error": "Entrada não encontrada"}, 404
        
        if body.descricao:
            entrada.descricao = body.descricao
        if body.valor:
            entrada.valor = body.valor
        if body.data_recebimento:
            entrada.data_recebimento = datetime.strptime(body.data_recebimento, '%d-%m-%Y').date()
        
        session.commit()
        return {"message": "Entrada atualizada com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao atualizar entrada: {str(e)}"}, 400


@app.delete("/entradas", tags=[entrada_tag], responses={"200": MensagemSchema, "400": ErrorSchema, "404": ErrorSchema})
def deletar_entrada(body: EntradaDeleteSchema):
    """Deleta uma entrada existente"""
    try:
        session = Session()
        entrada = session.query(Entrada).filter(Entrada.id_entrada == body.id_entrada).first()
        
        if not entrada:
            return {"error": "Entrada não encontrada"}, 404
        
        session.delete(entrada)
        session.commit()
        return {"message": "Entrada deletada com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao deletar entrada: {str(e)}"}, 400


@app.post("/orcamentos", tags=[orcamento_tag], responses={"200": MensagemSchema, "400": ErrorSchema})
def adicionar_orcamento(body: OrcamentoSchema):
    """Adiciona um novo orçamento"""
    
    orcamento = Orcamento(
        descricao=body.descricao,
        valor_total=body.valor_total,
        mes=body.mes,
        ano=body.ano,
        categoria_id=body.categoria_id
    )
    
    try:
        session = Session()
        session.add(orcamento)
        session.commit()
        return {"message": "Orçamento adicionado com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao adicionar orçamento: {str(e)}"}, 400


@app.get("/orcamentos", tags=[orcamento_tag], responses={"200": ListaOrcamentoSchema, "400": ErrorSchema})
def listar_orcamentos():
    """Lista todas as entradas"""
    try:
        session = Session()
        orcamentos = session.query(Orcamento).all()
        
        listar_orcamentos = []
        for orcamento in orcamentos:
            listar_orcamentos.append({
                'id_orcamento': orcamento.id_orcamento,
                'descricao': orcamento.descricao,
                'valor_total': orcamento.valor_total,
                'mes': orcamento.mes,
                'ano': orcamento.ano,
                'categoria_id': orcamento.categoria_id
            })
        
        return {'orcamentos': listar_orcamentos}
    
    except Exception as e:
        return {"error": f"Erro ao listar orcamentos: {str(e)}"}, 400


@app.put("/orcamentos", tags=[orcamento_tag], responses={"200": MensagemSchema, "400": ErrorSchema, "404": ErrorSchema})
def atualizar_orcamento(body: OrcamentoUpdateSchema):
    """Atualiza um orçamento existente"""
    try:
        session = Session()
        orcamento = session.query(Orcamento).filter(Orcamento.id_orcamento == body.id_orcamento).first()
        
        if not orcamento:
            return {"error": "Orçamento não encontrado"}, 404
        
        if body.nome_orcamento:
            orcamento.nome_orcamento = body.nome_orcamento
        if body.valor_total:
            orcamento.valor_total = body.valor_total
        if body.mes:
            orcamento.mes = body.mes
        if body.ano:
            orcamento.ano = body.ano
        if body.categoria_id is not None:
            orcamento.categoria_id = body.categoria_id
        
        session.commit()
        return {"message": "Orçamento atualizado com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao atualizar orçamento: {str(e)}"}, 400


@app.delete("/orcamentos", tags=[orcamento_tag], responses={"200": MensagemSchema, "400": ErrorSchema, "404": ErrorSchema})
def deletar_orcamento(body: OrcamentoDeleteSchema):
    """Deleta um orçamento existente"""
    try:
        session = Session()
        orcamento = session.query(Orcamento).filter(Orcamento.id_orcamento == body.id_orcamento).first()
        
        if not orcamento:
            return {"error": "Orçamento não encontrado"}, 404
        
        session.delete(orcamento)
        session.commit()
        return {"message": "Orçamento deletado com sucesso!"}
    
    except IntegrityError as e:
        session.rollback()
        return {"error": f"Erro de integridade: {str(e)}"}, 400
    
    except Exception as e:
        session.rollback()
        return {"error": f"Erro ao deletar orçamento: {str(e)}"}, 400


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)