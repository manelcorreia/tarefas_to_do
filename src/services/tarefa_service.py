from sqlalchemy.orm import Session

from src.core.exceptions import JaExisteTarefaComNome, NaoExisteTarefaComID, TarefaJaTemEssaPrioridade, TarefaJaConcluida, \
    TarefaNaoConcluida
from src.repositories.tarefa_repositorio import TarefaRepositorio
from src.repositories.utilizador_repositorio import UtilizadorRepositorio
from src.schemas.tarefa_schema import TarefaCreate, TarefaResponse, TarefaUpdate


class TarefaService:
    def __init__(self, session: Session, repositorio: TarefaRepositorio, repo_utilizadores: UtilizadorRepositorio):
        self.session = session
        self.repositorio = repositorio
        self.repo_utilizadores = repo_utilizadores

    def adicionar_nova_tarefa(self, utilizador_id: int, dados: TarefaCreate) -> TarefaResponse:
        if self.repositorio.obter_por_nome(utilizador_id, dados.nome):
            raise JaExisteTarefaComNome("Já existe uma tarefa registada com esse nome")

        try:
            nova_tarefa = self.repositorio.nova_tarefa(dados.nome, dados.prioridade, utilizador_id)
            self.session.commit()
            self.session.refresh(nova_tarefa)
            schema = TarefaResponse.model_validate(nova_tarefa)
            return schema

        except Exception:
            self.session.rollback()
            raise

    def remover_tarefa(self, utilizador_id: int, tarefa_id: int):
        try:
            utilizador = self.repo_utilizadores.obter_utilizador_por_id(utilizador_id)
            if utilizador.cargo == "admin":
                tarefa = self.repositorio.obter_por_id_de_qualquer_dono(tarefa_id)
            else:
                tarefa = self.repositorio.obter_por_id(utilizador_id, tarefa_id)

            if not tarefa:
                raise NaoExisteTarefaComID("Não tem nenhum tarefa com esse id")

            self.repositorio.remover(tarefa)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

    def atualizar_tarefa(self, utilizador_id: int, tarefa_id: int, dados: TarefaUpdate) -> TarefaResponse | None:
        try:
            tarefa = self.repositorio.obter_por_id(utilizador_id, tarefa_id)
            if not tarefa:
                raise NaoExisteTarefaComID("Não existe tarefa com esse id")

            if dados.nome is not None and dados.nome != tarefa.nome:
                if self.repositorio.obter_por_nome(utilizador_id, dados.nome):
                    raise JaExisteTarefaComNome("Já tens outra tarefa com esse nome")

            if dados.prioridade is not None and dados.prioridade == tarefa.prioridade:
                raise TarefaJaTemEssaPrioridade("A tarefa já tem essa prioridade")

            if dados.concluida is not None and dados.concluida == tarefa.concluida:
                if dados.concluida:
                    raise TarefaJaConcluida("A tarefa já está concluída")
                raise TarefaNaoConcluida("A tarefa ainda não está concluída")

            campos = dados.model_dump(exclude_unset=True)
            schema = self.repositorio.atualizar(tarefa, campos)
            self.session.commit()
            self.session.refresh(schema)
            atualizada = TarefaResponse.model_validate(schema)
            return atualizada

        except Exception:
            self.session.rollback()
            raise

    def obter_tarefa_por_id(self, utilizador_id: int, tarefa_id: int) -> TarefaResponse:
        tarefa = self.repositorio.obter_por_id(utilizador_id, tarefa_id)
        if not tarefa:
            raise NaoExisteTarefaComID("Não existe tarefa com esse id")
        return TarefaResponse.model_validate(tarefa)

    def listar_todas_tarefas(self, utilizador_id: int, skip: int, limit: int) -> list[TarefaResponse]:
        tarefas = self.repositorio.ver_todas_tarefas(utilizador_id, skip, limit)
        return [TarefaResponse.model_validate(t) for t in tarefas]

    def listar_todas_tarefas_concluidas(self, utilizador_id: int, skip: int, limit: int) -> list[TarefaResponse]:
        tarefas = self.repositorio.ver_tarefas_concluidas(utilizador_id, skip, limit)
        return [TarefaResponse.model_validate(t) for t in tarefas]

    def listar_tarefas_x_prioridade(self, utilizador_id: int, prioridade: int, skip: int, limit: int) -> list[TarefaResponse]:
        tarefas = self.repositorio.ver_tarefas_de_x_prioridade(utilizador_id, prioridade, skip, limit)
        return [TarefaResponse.model_validate(t) for t in tarefas]

    def listar_tarefas_min_prioridade(self, utilizador_id: int, prioridade: int, skip: int, limit: int) -> list[TarefaResponse]:
        tarefas = self.repositorio.ver_tarefas_min_prioridade(utilizador_id, prioridade, skip, limit)
        return [TarefaResponse.model_validate(t) for t in tarefas]

    def listar_tarefas_max_prioridade(self, utilizador_id: int, prioridade: int, skip: int, limit: int) -> list[TarefaResponse]:
        tarefas = self.repositorio.ver_tarefas_max_prioridade(utilizador_id, prioridade, skip, limit)
        return [TarefaResponse.model_validate(t) for t in tarefas]

    def numero_tarefas_pendentes_por_prioridade(self, utilizador_id: int, prioridade: int) -> int:
        return self.repositorio.contar_tarefas_ativas_por_prioridade(utilizador_id, prioridade)