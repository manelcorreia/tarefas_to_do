from typing import Annotated
from fastapi import APIRouter, Query, status
from src.api.dependencies import TarefaServiceDep, CurrentUser
from src.schemas.tarefa_schema import TarefaResponse, TarefaCreate, TarefaUpdate

router = APIRouter(prefix="/tarefas", tags=["tarefas"])

@router.post("/nova_tarefa", response_model=TarefaResponse, status_code=status.HTTP_201_CREATED)
def create_tarefas(utilizador_atual: CurrentUser, tarefa: TarefaCreate, service: TarefaServiceDep):
    return service.adicionar_nova_tarefa(utilizador_atual.id, tarefa)

@router.get("/lista", response_model=list[TarefaResponse], status_code=status.HTTP_200_OK)
def lista_tarefas(
        utilizador_atual: CurrentUser,
        service: TarefaServiceDep,
        skip: Annotated[int, Query(ge=0)] = 0,
        limit: Annotated[int, Query(ge=0, le=20)] = 5,
):
    return service.listar_todas_tarefas(utilizador_atual.id, skip, limit)

@router.get("/concluidas", response_model=list[TarefaResponse], status_code=status.HTTP_200_OK)
def listar_tarefas_concluidas(
        utilizador_atual: CurrentUser,
        service: TarefaServiceDep,
        skip: Annotated[int, Query(ge=0)] = 0,
        limit: Annotated[int, Query(ge=0, le=20)] = 5,
):
    return service.listar_todas_tarefas_concluidas(utilizador_atual.id, skip, limit)

@router.get("/prioridade/{prioridade}", response_model=list[TarefaResponse], status_code=status.HTTP_200_OK)
def listar_tarefas_x_prioridades(
        utilizador_atual: CurrentUser,
        service: TarefaServiceDep,
        prioridade: int,
        skip: Annotated[int, Query(ge=0)] = 0,
        limit: Annotated[int, Query(ge=0, le=20)] = 5,
):
    return service.listar_tarefas_x_prioridade(utilizador_atual.id, prioridade, skip, limit)

@router.get("/prioridade/{prioridade}/max", response_model=list[TarefaResponse], status_code=status.HTTP_200_OK)
def listar_tarefas_menor_que_prioridade(
        utilizador_atual: CurrentUser,
        service: TarefaServiceDep,
        prioridade: int,
        skip: Annotated[int, Query(ge=0)] = 0,
        limit: Annotated[int, Query(ge=0, le=20)] = 5,
):
    return service.listar_tarefas_max_prioridade(utilizador_atual.id, prioridade, skip, limit)

@router.get("/prioridade/{prioridade}/min", response_model=list[TarefaResponse], status_code=status.HTTP_200_OK)
def listar_tarefas_maior_que_prioridade(
        utilizador_atual: CurrentUser,
        service: TarefaServiceDep,
        prioridade: int,
        skip: Annotated[int, Query(ge=0)] = 0,
        limit: Annotated[int, Query(ge=0, le=20)] = 5,
):
    return service.listar_tarefas_min_prioridade(utilizador_atual.id, prioridade, skip, limit)

@router.get("/tarefa/{tarefa_id}", response_model=TarefaResponse, status_code=status.HTTP_200_OK)
def obter_tarefa(tarefa_id: int, utilizador_atual: CurrentUser, service: TarefaServiceDep):
    return service.obter_tarefa_por_id(utilizador_atual.id, tarefa_id)

@router.delete("/apagar_tarefa/{tarefa_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_tarefa(utilizador_atual: CurrentUser, tarefa_id: int, service: TarefaServiceDep):
    return service.remover_tarefa(utilizador_atual.id, tarefa_id)

@router.patch("/atualizar_tarefa/{tarefa_id}", response_model=TarefaResponse, status_code=status.HTTP_200_OK)
def atualizar_tarefa(utilizador_atual: CurrentUser, tarefa_id: int, tarefa: TarefaUpdate, service: TarefaServiceDep):
    return service.atualizar_tarefa(utilizador_atual.id, tarefa_id, tarefa)

@router.get("/pendentes/prioridade/{prioridade}", response_model=int, status_code=status.HTTP_200_OK)
def numero_tarefas_pendentes(
        utilizador_atual: CurrentUser,
        prioridade: int,
        service: TarefaServiceDep,
) -> int:
    return service.numero_tarefas_pendentes_por_prioridade(utilizador_atual.id, prioridade)