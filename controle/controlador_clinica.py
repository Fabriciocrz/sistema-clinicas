from limite.tela_clinica import TelaClinica
from entidade.clinica import Clinica
from persistencia.clinica_dao import ClinicaDAO


class ControladorClinica:

    def __init__(self, controlador_sistema):
        self.__clinica_dao = ClinicaDAO()
        self.__tela_clinica = TelaClinica()
        self.__controlador_sistema = controlador_sistema

    @property
    def clinicas(self) -> list[Clinica]:
        return self.__clinica_dao.get_all()

    def atualiza_clinicas(self) -> None:
        for clinica in self.__clinica_dao.get_all():
            self.__clinica_dao.add(clinica)

    def retornar(self) -> None:
        pass

    def abre_tela(self) -> None:
        opcoes = {
            1: self.incluir_clinica,
            2: self.alterar_clinica,
            3: self.excluir_clinica,
            4: self.listar_clinicas,
            5: self.vincular_profissional,
            6: self.desvincular_profissional,
        }
        while True:
            opcao = self.__tela_clinica.tela_opcoes()
            if opcao == 0:
                self.retornar()
                return
            opcoes[opcao]()

    def incluir_clinica(self) -> None:
        dados = self.__tela_clinica.pega_dados_clinica()
        if dados is None:
            return

        if self.pega_clinica_por_codigo(dados["codigo"]) is not None:
            self.__tela_clinica.mostra_mensagem(
                "ATENÇÃO: já existe clínica com esse código!"
            )
            return

        if dados["horario_abertura"] >= dados["horario_fechamento"]:
            self.__tela_clinica.mostra_mensagem(
                "ATENÇÃO: o horário de abertura deve ser antes do horário de "
                "fechamento!"
            )
            return

        try:
            clinica = Clinica(
                dados["nome"],
                dados["cidade"],
                dados["descricao"],
                dados["horario_abertura"],
                dados["horario_fechamento"],
                dados["codigo"],
            )
        except (ValueError, TypeError) as erro:
            self.__tela_clinica.mostra_mensagem(f"ATENÇÃO: {erro}")
            return
        self.__clinica_dao.add(clinica)
        self.__tela_clinica.mostra_mensagem("Clínica incluída com sucesso!")

    def alterar_clinica(self) -> None:
        clinica = self.__seleciona_clinica()
        if clinica is None:
            return

        novos_dados = self.__tela_clinica.pega_dados_clinica(
            {
                "codigo": clinica.codigo,
                "nome": clinica.nome,
                "cidade": clinica.cidade,
                "descricao": clinica.descricao,
                "horario_abertura": clinica.horario_abertura,
                "horario_fechamento": clinica.horario_fechamento,
            }
        )
        if novos_dados is None:
            return

        outra = self.pega_clinica_por_codigo(novos_dados["codigo"])
        if outra is not None and outra is not clinica:
            self.__tela_clinica.mostra_mensagem(
                "ATENÇÃO: já existe outra clínica com esse código!"
            )
            return

        if (
            novos_dados["horario_abertura"]
            >= novos_dados["horario_fechamento"]
        ):
            self.__tela_clinica.mostra_mensagem(
                "ATENÇÃO: o horário de abertura deve ser antes do horário de "
                "fechamento!"
            )
            return

        try:
            Clinica(
                novos_dados["nome"],
                novos_dados["cidade"],
                novos_dados["descricao"],
                novos_dados["horario_abertura"],
                novos_dados["horario_fechamento"],
                novos_dados["codigo"],
            )
        except (ValueError, TypeError) as erro:
            self.__tela_clinica.mostra_mensagem(f"ATENÇÃO: {erro}")
            return

        codigo_antigo = clinica.codigo
        atendimentos = (
            self.__controlador_sistema.controlador_atendimento.atendimentos
        )
        for atendimento in atendimentos:
            if atendimento.clinica.codigo == codigo_antigo:
                if (
                    atendimento.horario_inicio < novos_dados["horario_abertura"]
                    or atendimento.horario_fim
                    > novos_dados["horario_fechamento"]
                ):
                    self.__tela_clinica.mostra_mensagem(
                        "ATENÇÃO: o novo horário deixa o atendimento "
                        f"{atendimento.codigo} fora do funcionamento da "
                        "clínica!"
                    )
                    return

        clinica.nome = novos_dados["nome"]
        clinica.cidade = novos_dados["cidade"]
        clinica.descricao = novos_dados["descricao"]
        clinica.horario_abertura = novos_dados["horario_abertura"]
        clinica.horario_fechamento = novos_dados["horario_fechamento"]
        clinica.codigo = novos_dados["codigo"]

        self.__clinica_dao.remove(codigo_antigo)
        self.__clinica_dao.add(clinica)
        controlador_atendimento = (
            self.__controlador_sistema.controlador_atendimento
        )
        controlador_atendimento.atualiza_atendimentos()
        self.__tela_clinica.mostra_mensagem("Clínica alterada com sucesso!")

    def excluir_clinica(self) -> None:
        clinica = self.__seleciona_clinica()
        if clinica is None:
            return

        for atendimento in self.__controlador_sistema.controlador_atendimento.atendimentos:
            if atendimento.clinica.codigo == clinica.codigo:
                self.__tela_clinica.mostra_mensagem(
                    "ATENÇÃO: não é possível excluir uma clínica que possui atendimentos.")
                return

        self.__clinica_dao.remove(clinica.codigo)
        self.__tela_clinica.mostra_mensagem("Clínica excluída com sucesso!")

    def listar_clinicas(self) -> None:
        if not self.clinicas:
            self.__tela_clinica.mostra_mensagem("Nenhuma clínica cadastrada.")
            return

        self.__tela_clinica.mostra_clinica(
            [
                {
                    "codigo": clinica.codigo,
                    "nome": clinica.nome,
                    "cidade": clinica.cidade,
                    "descricao": clinica.descricao,
                    "horario_abertura": clinica.horario_abertura,
                    "horario_fechamento": clinica.horario_fechamento,
                    "profissionais": [
                        {"nome": p.nome, "cpf": p.cpf}
                        for p in clinica.profissionais
                    ],
                }
                for clinica in self.clinicas
            ]
        )

    def pega_clinica_por_codigo(self, codigo: int) -> Clinica | None:
        return self.__clinica_dao.get(codigo)

    def vincular_profissional(self) -> None:
        clinica = self.__seleciona_clinica()
        if clinica is None:
            return

        controlador_profissional = (
            self.__controlador_sistema.controlador_profissional
        )
        controlador_profissional.listar_profissionais()
        cpf = self.__tela_clinica.seleciona_profissional()
        if cpf is None:
            return
        profissional = controlador_profissional.pega_profissional_por_cpf(cpf)
        if profissional is None:
            self.__tela_clinica.mostra_mensagem(
                "ATENÇÃO: profissional não encontrado!"
            )
            return

        try:
            clinica.incluir_profissional(profissional)
        except ValueError as erro:
            self.__tela_clinica.mostra_mensagem(f"ATENÇÃO: {erro}")
            return
        self.__clinica_dao.add(clinica)
        self.__tela_clinica.mostra_mensagem(
            "Profissional vinculado com sucesso!"
        )

    def desvincular_profissional(self) -> None:
        clinica = self.__seleciona_clinica()
        if clinica is None:
            return

        cpf = self.__tela_clinica.seleciona_profissional()
        if cpf is None:
            return

        for profissional in clinica.profissionais:
            if profissional.cpf == cpf:
                tem_atendimento = False
                for atendimento in self.__controlador_sistema.controlador_atendimento.atendimentos:
                    if (atendimento.clinica.codigo == clinica.codigo
                            and atendimento.profissional.cpf == cpf):
                        tem_atendimento = True

                if tem_atendimento:
                    self.__tela_clinica.mostra_mensagem(
                        "ATENÇÃO: o profissional possui atendimentos nesta clínica.")
                    return

                clinica.excluir_profissional(profissional)
                self.__clinica_dao.add(clinica)
                self.__tela_clinica.mostra_mensagem("Profissional desvinculado com sucesso!")
                return

        self.__tela_clinica.mostra_mensagem(
            "ATENÇÃO: profissional não vinculado a esta clínica!")
        
    # --------------------------------------------------- métodos auxiliares
    def __seleciona_clinica(self) -> Clinica | None:
        if not self.clinicas:
            self.__tela_clinica.mostra_mensagem("Nenhuma clínica cadastrada.")
            return None
        self.listar_clinicas()
        codigo = self.__tela_clinica.seleciona_clinica()
        if codigo is None:
            return None
        clinica = self.pega_clinica_por_codigo(codigo)
        if clinica is None:
            self.__tela_clinica.mostra_mensagem(
                "ATENÇÃO: clínica não encontrada!"
            )
        return clinica
