from datetime import timedelta

from sqlalchemy.orm import Session

from src.core.config import ACCESS_TOKEN_MINUTES, REFRESH_TOKEN_DAYS
from src.core.exceptions import EmailJaEmUso, NomeUtilizadorJaEmUso, TokenInvalidoError, CredenciaisInvalidasError, \
    DemasiadasTentativas
from src.core.rate_limit import LimitadorTentativas
from src.core.security import verify_password, hash_password, ler_token, criar_token
from src.repositories.utilizador_repositorio import UtilizadorRepositorio
from src.schemas.auth_schema import TokenResponse
from src.schemas.utilizador_schema import UtilizadorResponse, UtilizadorCreate


class AuthService:
    def __init__(self, session: Session, repositorio: UtilizadorRepositorio, limitador: LimitadorTentativas):
        self.session = session
        self.repositorio = repositorio
        self.limitador = limitador

    def fazer_registo(self, dados: UtilizadorCreate) -> UtilizadorResponse:
        if self.repositorio.obter_por_email(str(dados.email)):
            raise EmailJaEmUso("Já existe um utilizador registado com esse email")

        if self.repositorio.obter_por_nome_utilizador(dados.nome_utilizador):
            raise NomeUtilizadorJaEmUso("Já existe um utilizador registado com esse nome de utilizador")

        try:
            utilizador = self.repositorio.registar_utilizador(dados.nome, dados.nome_utilizador, str(dados.email), hash_password(dados.password), "user")

            self.session.commit()
            self.session.refresh(utilizador)
            return UtilizadorResponse.model_validate(utilizador)
        except Exception:
            self.session.rollback()
            raise

    def fazer_login(self, nome_utilizador: str, password: str) -> TokenResponse:
        if self.limitador.bloqueado(nome_utilizador):
            raise DemasiadasTentativas("Login bloqueado por demasiadas tentativas. tente mais tarde")

        utilizador = self.repositorio.obter_por_nome_utilizador(nome_utilizador)
        if utilizador is None:
            raise CredenciaisInvalidasError("Credenciais Inválidas")

        if verify_password(password, utilizador.password_hash):
            self.limitador.limpar(nome_utilizador)
            return self._tokens(utilizador.id)
        self.limitador.registar_falhas(nome_utilizador)
        raise CredenciaisInvalidasError("Credenciais Inválidas")

    def refresh(self, refresh_token: str) -> TokenResponse:
        utilizador_id = ler_token(refresh_token, "refresh")
        if self.repositorio.obter_utilizador_por_id(utilizador_id) is None:
            raise TokenInvalidoError("Utilizador já não existe")
        return self._tokens(utilizador_id)

    def utilizador_do_token(self, access_token: str) -> UtilizadorResponse:
        utilizador_id = ler_token(access_token, "access")
        utilizador = self.repositorio.obter_utilizador_por_id(utilizador_id)
        if utilizador is None:
            raise TokenInvalidoError("Utilizador já não existe")
        return UtilizadorResponse.model_validate(utilizador)

    def _tokens(self, utilizador_id: int) -> TokenResponse:
        return TokenResponse(
            access_token=criar_token(utilizador_id, "access", timedelta(minutes=ACCESS_TOKEN_MINUTES)),
            refresh_token=criar_token(utilizador_id, "refresh", timedelta(days=REFRESH_TOKEN_DAYS)),
        )