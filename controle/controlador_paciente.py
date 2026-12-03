from entidade.paciente import Paciente
from exceptions.paciente_menor_de_idade_exception import PacienteMenorDeIdadeException
from limite.tela_paciente import TelaPaciente
from persistencia.paciente_dao import PacienteDAO


class ControladorPaciente:

    def __init__(self, controlador_sistema):
        self.__controlador_sistema = controlador_sistema
        self.__tela_paciente = TelaPaciente()
        self.__paciente_dao = PacienteDAO()

    @property
    def pacientes(self) -> list:
        return list(self.__paciente_dao.get_all())

    def pega_paciente_por_cpf(self, cpf: str):
        return self.__paciente_dao.get(cpf)

    def retornar(self):
        pass

    def abre_tela(self):
        opcoes = {1: self.incluir_paciente,
                  2: self.alterar_paciente,
                  3: self.excluir_paciente,
                  4: self.listar_pacientes}

        while True:
            opcao = self.__tela_paciente.mostra_tela_opcoes()
            if opcao == 0:
                self.retornar()
                return
            opcoes[opcao]()

    def incluir_paciente(self):
        dados = self.__tela_paciente.pega_dados_paciente()
        if dados is None:
            return

        if self.pega_paciente_por_cpf(dados["cpf"]) is not None:
            self.__tela_paciente.mostra_mensagem("Já existe um paciente com esse CPF.")
            return

        try:
            paciente = Paciente(nome=dados["nome"],
                                celular=dados["celular"],
                                cpf=dados["cpf"],
                                data_nascimento=dados["data_nascimento"],
                                tem_responsavel=dados["tem_responsavel"])
        except (ValueError, TypeError) as erro:
            self.__tela_paciente.mostra_mensagem(str(erro))
            return

        self.__paciente_dao.add(paciente)
        self.__tela_paciente.mostra_mensagem("Paciente incluído.")

    def alterar_paciente(self):
        if len(self.pacientes) == 0:
            self.__tela_paciente.mostra_mensagem("Nenhum paciente cadastrado.")
            return

        self.listar_pacientes()
        cpf = self.__tela_paciente.seleciona_paciente()
        if cpf is None:
            return

        paciente = self.pega_paciente_por_cpf(cpf)
        if paciente is None:
            self.__tela_paciente.mostra_mensagem("Paciente não encontrado.")
            return

        dados_atuais = {"nome": paciente.nome,
                        "celular": paciente.celular,
                        "cpf": paciente.cpf,
                        "data_nascimento": paciente.data_nascimento,
                        "tem_responsavel": paciente.tem_responsavel}
        novos_dados = self.__tela_paciente.pega_dados_paciente(dados_atuais)
        if novos_dados is None:
            return

        if novos_dados["cpf"] != cpf and self.pega_paciente_por_cpf(novos_dados["cpf"]) is not None:
            self.__tela_paciente.mostra_mensagem("Já existe um paciente com esse CPF.")
            return

        try:

            Paciente(nome=novos_dados["nome"],
                     celular=novos_dados["celular"],
                     cpf=novos_dados["cpf"],
                     data_nascimento=novos_dados["data_nascimento"],
                     tem_responsavel=novos_dados["tem_responsavel"])
        except (ValueError, TypeError) as erro:
            self.__tela_paciente.mostra_mensagem(str(erro))
            return

        nascimento = novos_dados["data_nascimento"]
        atendimentos = self.__controlador_sistema.controlador_atendimento.atendimentos
        for atendimento in atendimentos:
            if atendimento.paciente.cpf == cpf:
                data = atendimento.data
                idade = data.year - nascimento.year
                if (data.month, data.day) < (nascimento.month, nascimento.day):
                    idade = idade - 1
                if idade < 18 and not novos_dados["tem_responsavel"]:
                    self.__tela_paciente.mostra_mensagem(str(PacienteMenorDeIdadeException()))
                    return

        paciente.nome = novos_dados["nome"]
        paciente.celular = novos_dados["celular"]
        paciente.cpf = novos_dados["cpf"]
        paciente.data_nascimento = novos_dados["data_nascimento"]
        paciente.tem_responsavel = novos_dados["tem_responsavel"]

        for atendimento in atendimentos:
            if atendimento.paciente.cpf == cpf:
                atendimento.paciente = paciente

        self.__paciente_dao.remove(cpf)
        self.__paciente_dao.add(paciente)

        self.__controlador_sistema.controlador_atendimento.atualiza_atendimentos()

        self.__tela_paciente.mostra_mensagem("Paciente alterado.")

    def excluir_paciente(self):
        if len(self.pacientes) == 0:
            self.__tela_paciente.mostra_mensagem("Nenhum paciente cadastrado.")
            return

        self.listar_pacientes()
        cpf = self.__tela_paciente.seleciona_paciente()
        if cpf is None:
            return

        paciente = self.pega_paciente_por_cpf(cpf)
        if paciente is None:
            self.__tela_paciente.mostra_mensagem("Paciente não encontrado.")
            return

        tem_atendimento = False
        for atendimento in self.__controlador_sistema.controlador_atendimento.atendimentos:
            if atendimento.paciente.cpf == cpf:
                tem_atendimento = True

        if tem_atendimento:
            self.__tela_paciente.mostra_mensagem(
                "Não é possível excluir um paciente que possui atendimentos.")
            return

        self.__paciente_dao.remove(cpf)
        self.__tela_paciente.mostra_mensagem("Paciente excluído.")

    def listar_pacientes(self):
        if len(self.pacientes) == 0:
            self.__tela_paciente.mostra_mensagem("Nenhum paciente cadastrado.")
            return

        lista = []
        for paciente in self.pacientes:
            lista.append({"nome": paciente.nome,
                          "celular": paciente.celular,
                          "cpf": paciente.cpf,
                          "data_nascimento": paciente.data_nascimento,
                          "tem_responsavel": paciente.tem_responsavel})

        self.__tela_paciente.mostra_paciente(lista)
