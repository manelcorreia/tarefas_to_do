from fastapi import APIRouter, status
from src.schemas.utilizador_schema import UtilizadorResponse, UtilizadorDetalhe, UtilizadorUpdate, ConfirmarPasswordRequest
from src.api.dependencies import UtilizadorServiceDep, CurrentUser

router_utilizador = APIRouter(prefix="/utilizador", tags=["utilizador"])

@router_utilizador.post("/confirmacao", response_model=bool, status_code=status.HTTP_200_OK)
def confirmar_alteracoes(utilizador_atual: CurrentUser, dados: ConfirmarPasswordRequest, service: UtilizadorServiceDep) -> bool:
    return service.confirmar_alteracoes(utilizador_atual.id, dados.password)

@router_utilizador.get("/detalhes", response_model=UtilizadorDetalhe, status_code=status.HTTP_200_OK)
def ver_detalhes_utilizador(utilizador_atual: CurrentUser, service: UtilizadorServiceDep) -> UtilizadorDetalhe:
    return service.obter_perfil_com_detalhe(utilizador_atual.id)

@router_utilizador.delete("/apagar", status_code=status.HTTP_204_NO_CONTENT)
def apagar_conta(utilizador_atual: CurrentUser, service: UtilizadorServiceDep):
    return service.apagar_conta(utilizador_atual.id)

@router_utilizador.patch("/atualizar", response_model=UtilizadorResponse, status_code=status.HTTP_200_OK)
def atualizar_dados_conta(dados: UtilizadorUpdate, utilizador_atual: CurrentUser, service: UtilizadorServiceDep) -> UtilizadorResponse:
    return service.atualizar_dados_do_utilizador(dados, utilizador_atual.id)