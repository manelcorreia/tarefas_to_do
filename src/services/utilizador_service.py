from sqlalchemy.orm import Session

from src.core.exceptions import EmailJaEmUso, NomeUtilizadorJaEmUso, UtilizadorNaoEncontrado
from src.core.security import hash_password, verify_password
from src.repositories.utilizador_repositorio import UtilizadorRepositorio
from src.schemas.utilizador_schema import UtilizadorResponse, UtilizadorUpdate, UtilizadorDetalhe


class UtilizadorService:
    def __init__(self, session: Session, repositorio: UtilizadorRepositorio):
        self.session = session
        self.repositorio = repositorio

    def atualizar_dados_do_utilizador(self, dados: UtilizadorUpdate, utilizador_id: int) -> UtilizadorResponse:
        utilizador = self.repositorio.obter_utilizador_por_id(utilizador_id)
        if not utilizador:
            raise UtilizadorNaoEncontrado("Utilizador não encontrado")

        if dados.email is not None and str(dados.email) != utilizador.email:
            if self.repositorio.obter_por_email(str(dados.email)):
                raise EmailJaEmUso("Já existe esse email registado noutra conta")

        if dados.nome_utilizador is not None and dados.nome_utilizador != utilizador.nome_utilizador:
            if self.repositorio.obter_por_nome_utilizador(dados.nome_utilizador):
                raise NomeUtilizadorJaEmUso("Já existe uma conta com esse nome de utilizador")

        campos = dados.model_dump(exclude_unset=True)
        if "password" in campos:
            campos["password_hash"] = hash_password(campos.pop("password"))

        try:
            utilizador_atualizado = self.repositorio.atualizar_dados_utilizador(campos, utilizador)
            self.session.commit()
            self.session.refresh(utilizador_atualizado)
            return UtilizadorResponse.model_validate(utilizador_atualizado)
        except Exception:
            self.session.rollback()
            raise

    def confirmar_alteracoes(self, utilizador_id: int, password: str) -> bool:
        utilizador = self.repositorio.obter_utilizador_por_id(utilizador_id)
        if utilizador and verify_password(password, utilizador.password_hash):
            return True
        return False

    def apagar_conta(self, utilizador_id: int):
        utilizador = self.repositorio.obter_utilizador_por_id(utilizador_id)
        if not utilizador:
            raise UtilizadorNaoEncontrado("Utilizador não encontrado")

        try:
            utilizador_a_apagar = self.repositorio.apagar_utilizador(utilizador)
            if utilizador_a_apagar:
                self.session.commit()
        except Exception:
            self.session.rollback()
            raise

    def obter_perfil_com_detalhe(self, utilizador_id: int) -> UtilizadorDetalhe:
        utilizador = self.repositorio.obter_utilizador_por_id(utilizador_id)
        if not utilizador:
            raise UtilizadorNaoEncontrado("Utilizador não encontrado")
        return UtilizadorDetalhe.model_validate(utilizador)
