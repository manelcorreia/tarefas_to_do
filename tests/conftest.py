import pytest
import os

os.environ.setdefault("SECRET_KEY", "chave-so-para-testes")
os.environ.setdefault("DATABASE_URL", "sqlite://")

from sqlalchemy import create_engine, event
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker

from src.core.security import hash_password
from src.models.utilizador_model import UtilizadorModel
from src.models.tarefa_model import TarefaModel
from src.models.tarefa_model import Base
from src.repositories.tarefa_repositorio import TarefaRepositorio
from src.repositories.utilizador_repositorio import UtilizadorRepositorio

@pytest.fixture
def session():
    """Sessão ligada a uma BD SQLite em memória, nova para cada teste."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={'check_same_thread': False},
        poolclass=StaticPool,
    )


    @event.listens_for(engine, "connect")
    def _ativar_fks(dbapi_conn, _):
        dbapi_conn.execute("PRAGMA foreign_keys=ON")

    Base.metadata.create_all(engine)
    with sessionmaker(bind=engine)() as session:
        yield session
    engine.dispose()

@pytest.fixture
def session_factory():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    yield sessionmaker(bind=engine)
    engine.dispose()

@pytest.fixture
def client(session_factory):
    from fastapi.testclient import TestClient

    from src.api.dependencies import get_db
    from src.api.main import app

    def sessao_de_teste():
        with session_factory() as session:
            yield session

    app.dependency_overrides[get_db] = sessao_de_teste
    yield TestClient(app)
    app.dependency_overrides.clear()

@pytest.fixture
def repo_tarefa(session):
    """Repositório já ligado à sessão de teste."""
    return TarefaRepositorio(session)

@pytest.fixture
def repo_utilizador(session):
    return UtilizadorRepositorio(session)

@pytest.fixture
def token_de(client, session_factory):
    """Cria um utilizador na BD, faz login e devolve o cabeçalho de autorização"""
    def _token(email:str, password: str = "Segredo123", cargo: str | None = None):
        with session_factory() as s:
            nome_utilizador = email.split("@")[0]
            s.add(UtilizadorModel(nome="Teste", nome_utilizador=nome_utilizador, email=email, password_hash=hash_password(password), cargo=cargo))

            s.commit()

        login = {"username": nome_utilizador, "password": password}
        resposta = client.post("/auth/login", data=login)
        return {"Authorization": f"Bearer {resposta.json() ['access_token']}"}
    return _token

@pytest.fixture
def utilizador(session):
    with session as s:
        u = UtilizadorModel(nome="manuel", nome_utilizador="manu", email="manu@gmail.com", password_hash=hash_password("Segredo123#"))
        s.add(u)
        s.commit()
        return u.id