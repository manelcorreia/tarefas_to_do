from typing import Annotated
from fastapi import APIRouter, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from api.dependencies import AuthServiceDep, AdminDep, CurrentUser
from schemas.auth_schema import TokenResponse, RefreshRequest
from schemas.utilizador_schema import UtilizadorResponse, UtilizadorCreateComCargo

router = APIRouter(prefix="/auth", tags=["auth"])

OAuthFormDep = Annotated[OAuth2PasswordRequestForm, Depends()]

@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def login(form: OAuthFormDep, service: AuthServiceDep) -> TokenResponse:
    return service.fazer_login(form.username, form.password)

@router.post("/registo", response_model=UtilizadorResponse, status_code=status.HTTP_201_CREATED)
def registo(_: AdminDep, utilizador: UtilizadorCreateComCargo, service: AuthServiceDep) -> UtilizadorResponse:
    return service.fazer_registo(utilizador)

@router.post("/refresh", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def refresh(dados: RefreshRequest, service: AuthServiceDep) -> TokenResponse:
    return service.refresh(dados.refresh_token)

@router.get("/eu", response_model=UtilizadorResponse, status_code=status.HTTP_200_OK)
def eu(utilizador: CurrentUser) -> UtilizadorResponse:
    return utilizador