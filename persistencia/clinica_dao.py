from persistencia.dao import DAO
from entidade.clinica import Clinica


class ClinicaDAO(DAO):
    """DAO concreto da entidade Clinica (chave = código)."""

    def __init__(self):
        super().__init__('clinicas.pkl')

    def add(self, clinica: Clinica) -> None:
        if (
            clinica is not None
            and isinstance(clinica, Clinica)
            and isinstance(clinica.codigo, int)
        ):
            super().add(clinica.codigo, clinica)

    def get(self, key: int) -> Clinica:
        if isinstance(key, int):
            return super().get(key)

    def remove(self, key: int) -> None:
        if isinstance(key, int):
            return super().remove(key)
