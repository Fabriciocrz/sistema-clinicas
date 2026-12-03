from persistencia.dao import DAO
from entidade.paciente import Paciente


class PacienteDAO(DAO):

    def __init__(self):
        super().__init__('pacientes.pkl')

    def add(self, paciente: Paciente) -> None:
        if (
            paciente is not None
            and isinstance(paciente, Paciente)
            and isinstance(paciente.cpf, str)
        ):
            super().add(paciente.cpf, paciente)

    def get(self, key: str) -> Paciente:
        if isinstance(key, str):
            return super().get(key)

    def remove(self, key: str) -> None:
        if isinstance(key, str):
            return super().remove(key)
