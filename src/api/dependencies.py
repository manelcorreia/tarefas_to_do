from collections.abc import Generator
from typing import Annotated
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from src.core.engine import SessionLocal
from src.core.exceptions import PermissaoError
from src.core.rate_limit import LimitadorTentativas
from src.repositories.tarefa_repositorio import TarefaRepositorio
from src.repositories.utilizador_repositorio import UtilizadorRepositorio
from src.schemas.utilizador_schema import UtilizadorResponse
from src.services.auth_service import AuthService
from src.services.tarefa_service import TarefaService
from src.services.utilizador_service import UtilizadorService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
limitador = LimitadorTentativas(5, 15 * 60)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

DbSession = Annotated[Session, Depends(get_db)]
TokenDep = Annotated[str, Depends(oauth2_scheme)]

def get_tarefa_service(db: DbSession) -> TarefaService:
    repo = TarefaRepositorio(db)
    return TarefaService(db, repo)

TarefaServiceDep = Annotated[TarefaService, Depends(get_tarefa_service)]

def get_utilizador_service(db: DbSession) -> UtilizadorService:
    repo = UtilizadorRepositorio(db)
    return UtilizadorService(db, repo)

UtilizadorServiceDep = Annotated[UtilizadorService, Depends(get_utilizador_service)]

def get_auth_service(db: DbSession) -> AuthService:
    repo = UtilizadorRepositorio(db)
    return AuthService(db, repo, limitador)

AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]

def get_current_user(token: TokenDep, service: AuthServiceDep) -> UtilizadorResponse:
    return service.utilizador_do_token(token)

CurrentUser = Annotated[UtilizadorResponse, Depends(get_current_user)]

def require_role(*roles: str):
    def verificar(utilizador: CurrentUser) -> UtilizadorResponse:
        if utilizador.cargo not in roles:
            raise PermissaoError("Não tem permissão para fazer isso")
        return utilizador
    return verificar

AdminDep = Annotated[UtilizadorResponse, Depends(require_role("admin"))]