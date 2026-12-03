from persistencia.dao import DAO
from entidade.profissional import Profissional


class ProfissionalDAO(DAO):

    def __init__(self):
        super().__init__('profissionais.pkl')

    def add(self, profissional: Profissional) -> None:
        if (
            profissional is not None
            and isinstance(profissional, Profissional)
            and isinstance(profissional.cpf, str)
        ):
            super().add(profissional.cpf, profissional)

    def get(self, key: str) -> Profissional:
        if isinstance(key, str):
            return super().get(key)

    def remove(self, key: str) -> None:
        if isinstance(key, str):
            return super().remove(key)
