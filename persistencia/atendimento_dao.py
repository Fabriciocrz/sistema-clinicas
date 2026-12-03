from persistencia.dao import DAO
from entidade.atendimento import Atendimento

class AtendimentoDAO(DAO):
    def __init__(self):
        super().__init__('atendimento.pkl')

    def add(self, atendimento: Atendimento):
        if isinstance(atendimento, Atendimento) and isinstance(atendimento.codigo, int):
            super().add(atendimento.codigo, atendimento)

    def get(self, key: int):
        if isinstance(key, int):
            return super().get(key)

    def remove(self, key: int):
        if isinstance(key, int):
            return super().remove(key)
