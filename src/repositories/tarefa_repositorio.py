from sqlalchemy import select, func
from sqlalchemy.orm import Session
from src.models.tarefa_model import TarefaModel
from src.schemas.tarefa_schema import TarefaCreate, TarefaUpdate

class TarefaRepositorio:
    def __init__(self, session: Session):
        self.session = session

    def obter_por_nome(self, utilizador_id: int, nome_tarefa: str) -> TarefaModel | None:
        """obter tarefa pelo nome"""
        comando = (select(
            TarefaModel
        ).where(TarefaModel.utilizador_id == utilizador_id, TarefaModel.nome == nome_tarefa))

        tarefa = self.session.scalars(comando).one_or_none()
        return tarefa

    def nova_tarefa(self, nome: str, prioridade: int, utilizador_id: int) -> TarefaModel:
        """criar uma nova tarefa"""
        tarefa = TarefaModel(nome=nome, prioridade=prioridade, utilizador_id=utilizador_id)
        self.session.add(tarefa)
        return tarefa

    def obter_por_id(self, utilizador_id: int,tarefa_id: int) -> TarefaModel | None:
        """obter tarefa pelo id"""
        comando = select(TarefaModel).where(TarefaModel.utilizador_id == utilizador_id, TarefaModel.id == tarefa_id)
        return self.session.scalars(comando).one_or_none()

    def atualizar(self, tarefa: TarefaModel, campos: dict):
        """atualizar tarefa pelo id"""
        for campo, valor in campos.items():
            setattr(tarefa, campo, valor)
        return tarefa

    def remover(self, tarefa: TarefaModel) -> None:
        """remover tarefa pelo id"""
        self.session.delete(tarefa)

    def ver_todas_tarefas(self, utilizador_id: int, skip: int, limit: int) -> list[TarefaModel]:
        """ver todas as tarefas registadas na base de dados"""
        return list(self.session.scalars(select(TarefaModel).where(TarefaModel.utilizador_id == utilizador_id).offset(skip).limit(limit)).all())

    def ver_tarefas_concluidas(self, utilizador_id: int, skip: int, limit: int) -> list[TarefaModel]:
        """ver todas as tarefas concluídas registadas na base de dados"""
        comando = select(TarefaModel).where(TarefaModel.concluida, TarefaModel.utilizador_id == utilizador_id).order_by(TarefaModel.prioridade.desc()).offset(skip).limit(limit)
        tarefas = list(self.session.scalars(comando).all())
        return tarefas

    def ver_tarefas_nao_concluidas(self, utilizador_id: int, skip: int, limit: int) -> list[TarefaModel]:
        """Ver todas as tarefas por concluir"""
        comando = select(TarefaModel).where(TarefaModel.utilizador_id == utilizador_id, TarefaModel.concluida == False).offset(skip).limit(limit)
        return list(self.session.scalars(comando).all())

    def ver_tarefas_de_x_prioridade(self, utilizador_id: int, prioridade: int, skip: int, limit: int) -> list[TarefaModel]:
        """ver todas as tarefas com prioridade igual à pedida"""
        comando = select(TarefaModel).where(TarefaModel.prioridade == prioridade, TarefaModel.utilizador_id == utilizador_id).offset(skip).limit(limit)
        return list(self.session.scalars(comando).all())

    def ver_tarefas_min_prioridade(self, utilizador_id: int, prioridade: int, skip: int, limit: int) -> list[TarefaModel]:
        """ver todas as tarefas com prioridade mínima igual à pedida"""
        comando = select(TarefaModel).where(TarefaModel.prioridade >= prioridade, TarefaModel.utilizador_id == utilizador_id).offset(skip).limit(limit)
        return list(self.session.scalars(comando).all())

    def ver_tarefas_max_prioridade(self, utilizador_id: int, prioridade: int, skip: int, limit: int) -> list[TarefaModel]:
        """ver todas as tarefas com prioridade máxima igual à pedida"""
        comando = select(TarefaModel).where(TarefaModel.prioridade <= prioridade, TarefaModel.utilizador_id == utilizador_id).offset(skip).limit(limit)
        return list(self.session.scalars(comando).all())

    def contar_tarefas_ativas_por_prioridade(self, utilizador_id: int, prioridade: int) -> int:
        """Devolve a contagem de tarefas pendentes com a prioridade indicada"""
        comando = select(func.count(TarefaModel.id)).where(TarefaModel.utilizador_id == utilizador_id, TarefaModel.prioridade == prioridade, TarefaModel.concluida == False)
        return self.session.execute(comando).scalar() or 0

    def obter_por_id_de_qualquer_dono(self, tarefa_id: int) -> TarefaModel | None:
        return self.session.get(TarefaModel, tarefa_id)