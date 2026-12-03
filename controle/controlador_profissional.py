from entidade.profissional import Profissional
from limite.tela_profissional import TelaProfissional
from persistencia.profissional_dao import ProfissionalDAO


class ControladorProfissional:

    def __init__(self, controlador_sistema):
        self.__controlador_sistema = controlador_sistema
        self.__tela_profissional = TelaProfissional()
        self.__profissional_dao = ProfissionalDAO()

    @property
    def profissionais(self) -> list:
        return list(self.__profissional_dao.get_all())

    def pega_profissional_por_cpf(self, cpf: str):
        return self.__profissional_dao.get(cpf)

    def retornar(self):
        pass

    def abre_tela(self):
        opcoes = {1: self.incluir_profissional,
                  2: self.alterar_profissional,
                  3: self.excluir_profissional,
                  4: self.listar_profissionais}

        while True:
            opcao = self.__tela_profissional.mostra_tela_opcoes()
            if opcao == 0:
                self.retornar()
                return
            opcoes[opcao]()

    def incluir_profissional(self):
        dados = self.__tela_profissional.pega_dados_profissional()
        if dados is None:
            return

        if self.pega_profissional_por_cpf(dados["cpf"]) is not None:
            self.__tela_profissional.mostra_mensagem("Já existe um profissional com esse CPF.")
            return

        try:
            profissional = Profissional(nome=dados["nome"],
                                        celular=dados["celular"],
                                        cpf=dados["cpf"],
                                        especialidade=dados["especialidade"],
                                        registro_profissional=dados["registro_profissional"])
        except (ValueError, TypeError) as erro:
            self.__tela_profissional.mostra_mensagem(str(erro))
            return

        self.__profissional_dao.add(profissional)
        self.__tela_profissional.mostra_mensagem("Profissional incluído.")

    def alterar_profissional(self):
        if len(self.profissionais) == 0:
            self.__tela_profissional.mostra_mensagem("Nenhum profissional cadastrado.")
            return

        self.listar_profissionais()
        cpf = self.__tela_profissional.seleciona_profissional()
        if cpf is None:
            return

        profissional = self.pega_profissional_por_cpf(cpf)
        if profissional is None:
            self.__tela_profissional.mostra_mensagem("Profissional não encontrado.")
            return

        dados_atuais = {"nome": profissional.nome,
                        "celular": profissional.celular,
                        "cpf": profissional.cpf,
                        "especialidade": profissional.especialidade,
                        "registro_profissional": profissional.registro_profissional}
        novos_dados = self.__tela_profissional.pega_dados_profissional(dados_atuais)
        if novos_dados is None:
            return

        if novos_dados["cpf"] != cpf and self.pega_profissional_por_cpf(novos_dados["cpf"]) is not None:
            self.__tela_profissional.mostra_mensagem("Já existe um profissional com esse CPF.")
            return

        try:

            Profissional(nome=novos_dados["nome"],
                         celular=novos_dados["celular"],
                         cpf=novos_dados["cpf"],
                         especialidade=novos_dados["especialidade"],
                         registro_profissional=novos_dados["registro_profissional"])
        except (ValueError, TypeError) as erro:
            self.__tela_profissional.mostra_mensagem(str(erro))
            return

        profissional.nome = novos_dados["nome"]
        profissional.celular = novos_dados["celular"]
        profissional.cpf = novos_dados["cpf"]
        profissional.especialidade = novos_dados["especialidade"]
        profissional.registro_profissional = novos_dados["registro_profissional"]

        self.__profissional_dao.remove(cpf)
        self.__profissional_dao.add(profissional)

        self.__controlador_sistema.controlador_clinica.atualiza_clinicas()
        self.__controlador_sistema.controlador_atendimento.atualiza_atendimentos()

        self.__tela_profissional.mostra_mensagem("Profissional alterado.")

    def excluir_profissional(self):
        if len(self.profissionais) == 0:
            self.__tela_profissional.mostra_mensagem("Nenhum profissional cadastrado.")
            return

        self.listar_profissionais()
        cpf = self.__tela_profissional.seleciona_profissional()
        if cpf is None:
            return

        profissional = self.pega_profissional_por_cpf(cpf)
        if profissional is None:
            self.__tela_profissional.mostra_mensagem("Profissional não encontrado.")
            return

        tem_atendimento = False
        for atendimento in self.__controlador_sistema.controlador_atendimento.atendimentos:
            if atendimento.profissional.cpf == cpf:
                tem_atendimento = True
            for procedimento in atendimento.procedimentos:
                if procedimento.profissional.cpf == cpf:
                    tem_atendimento = True

        if tem_atendimento:
            self.__tela_profissional.mostra_mensagem(
                "Não é possível excluir um profissional que possui atendimentos.")
            return

        for clinica in self.__controlador_sistema.controlador_clinica.clinicas:
            for profissional_da_clinica in clinica.profissionais:
                if profissional_da_clinica.cpf == cpf:
                    clinica.excluir_profissional(profissional_da_clinica)
                    break
        self.__controlador_sistema.controlador_clinica.atualiza_clinicas()

        self.__profissional_dao.remove(cpf)
        self.__tela_profissional.mostra_mensagem("Profissional excluído.")

    def listar_profissionais(self):
        if len(self.profissionais) == 0:
            self.__tela_profissional.mostra_mensagem("Nenhum profissional cadastrado.")
            return

        lista = []
        for profissional in self.profissionais:
            lista.append({"nome": profissional.nome,
                          "cpf": profissional.cpf,
                          "celular": profissional.celular,
                          "especialidade": profissional.especialidade,
                          "registro_profissional": profissional.registro_profissional})

        self.__tela_profissional.mostra_profissional(lista)