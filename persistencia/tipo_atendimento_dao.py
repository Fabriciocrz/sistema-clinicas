from persistencia.dao import DAO
from entidade.tipo_atendimento import TipoAtendimento

class TipoAtendimentoDAO(DAO):
    def __init__(self):
        super().__init__('tipo_atendimento.pkl')

    def add(self, tipo_atendimento: TipoAtendimento):
        if isinstance(tipo_atendimento, TipoAtendimento) and isinstance(tipo_atendimento.codigo, int):
            super().add(tipo_atendimento.codigo, tipo_atendimento)

    def get(self, key: int):
        if isinstance(key, int):
            return super().get(key)

    def remove(self, key: int):
        if isinstance(key, int):
            return super().remove(key)
