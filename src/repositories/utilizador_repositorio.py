from sqlalchemy import select
from sqlalchemy.orm import Session
from src.models.utilizador_model import UtilizadorModel


class UtilizadorRepositorio:
    def __init__(self, session: Session):
        self.session = session

    def registar_utilizador(self, nome: str, nome_utilizador: str, email: str, password_hash: str, cargo: str | None = "user") -> UtilizadorModel:
        """registar novo utilizador"""
        cargo_definitivo = cargo or "user"
        novo_utilizador = UtilizadorModel(nome=nome, nome_utilizador=nome_utilizador, email=email, password_hash=password_hash, cargo=cargo_definitivo)
        self.session.add(novo_utilizador)
        return novo_utilizador

    def obter_por_nome_utilizador(self, nome_utilizador: str) -> UtilizadorModel | None:
        """obter utilizador por nome utilizador"""
        comando = select(UtilizadorModel).where(UtilizadorModel.nome_utilizador == nome_utilizador)
        utilizador = self.session.scalars(comando).one_or_none()
        return utilizador

    def obter_por_email(self, email_utilizador: str) -> UtilizadorModel | None:
        """obter utilizador por email"""
        comando = select(UtilizadorModel).where(UtilizadorModel.email == email_utilizador)
        utilizador = self.session.scalars(comando).one_or_none()
        return utilizador

    def atualizar_dados_utilizador(self, campos: dict, utilizador: UtilizadorModel) -> UtilizadorModel:
        """atualizar dados utilizador"""
        for campo, valor in campos.items():
            setattr(utilizador, campo, valor)
        return utilizador

    def apagar_utilizador(self, utilizador: UtilizadorModel) -> bool:
        """apagar utilizador"""
        if not utilizador:
            return False
        self.session.delete(utilizador)
        return True

    def obter_utilizador_por_id(self, utilizador_id: int) -> UtilizadorModel | None:
        """obter utilizador por id"""
        utilizador = self.session.get(UtilizadorModel, utilizador_id)
        return utilizador