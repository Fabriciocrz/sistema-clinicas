import FreeSimpleGUI as sg
from datetime import datetime, time


class TelaAtendimento:

    def __init__(self):
        self.__window = None

    def open(self):
        button, values = self.__window.read()
        return button, values

    def close(self):
        self.__window.close()

    def mostra_tela_opcoes(self):
        layout = [
            [sg.Text("Atendimentos", font=("Helvetica", 16))],
            [sg.Button("Incluir atendimento", key=1, size=(35, 1))],
            [sg.Button("Alterar atendimento", key=2, size=(35, 1))],
            [sg.Button("Excluir atendimento", key=3, size=(35, 1))],
            [sg.Button("Listar atendimentos", key=4, size=(35, 1))],
            [sg.Button("Incluir procedimento em um atendimento", key=5, size=(35, 1))],
            [sg.Button("Alterar procedimento de um atendimento", key=6, size=(35, 1))],
            [sg.Button("Excluir procedimento de um atendimento", key=7, size=(35, 1))],
            [sg.Button("Listar procedimentos de um atendimento", key=8, size=(35, 1))],
            [sg.Button("Retornar", key=0, size=(35, 1))]
        ]
        self.__window = sg.Window("Atendimentos", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED:
            return 0
        return button

    def pega_dados_atendimento(self):
        layout = [
            [sg.Text("Código do atendimento:", size=(28, 1)), sg.InputText(key="codigo")],
            [sg.Text("CPF do paciente:", size=(28, 1)), sg.InputText(key="cpf_paciente")],
            [sg.Text("CPF do profissional:", size=(28, 1)), sg.InputText(key="cpf_profissional")],
            [sg.Text("Código da clínica:", size=(28, 1)), sg.InputText(key="codigo_clinica")],
            [sg.Text("Código do tipo de atendimento:", size=(28, 1)), sg.InputText(key="codigo_tipo")],
            [sg.Text("Data (dd/mm/aaaa):", size=(28, 1)), sg.InputText(key="data")],
            [sg.Text("Horário de início (HH:MM):", size=(28, 1)), sg.InputText(key="horario_inicio")],
            [sg.Text("Horário de fim (HH:MM):", size=(28, 1)), sg.InputText(key="horario_fim")],
            [sg.Text("Valor base (R$):", size=(28, 1)), sg.InputText(key="valor_base")],
            [sg.Text("Número de parcelas (1 até 12):", size=(28, 1)), sg.InputText(key="numero_parcelas")],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Dados do Atendimento", layout)

        while True:
            button, values = self.open()
            if button == sg.WIN_CLOSED or button == "Cancelar":
                self.close()
                return None
            try:
                codigo = int(values["codigo"])
                codigo_clinica = int(values["codigo_clinica"])
                codigo_tipo = int(values["codigo_tipo"])
                numero_parcelas = int(values["numero_parcelas"])
            except ValueError:
                sg.popup("Códigos e número de parcelas precisam ser números inteiros")
                continue
            try:
                data = self.__converte_data(values["data"])
            except ValueError:
                sg.popup("Data inválida. Use o formato dd/mm/aaaa.")
                continue
            try:
                horario_inicio = self.__converte_horario(values["horario_inicio"])
                horario_fim = self.__converte_horario(values["horario_fim"])
            except ValueError:
                sg.popup("Horário inválido. Use o formato HH:MM.")
                continue
            try:
                valor_base = self.__converte_valor(values["valor_base"])
            except ValueError:
                sg.popup("Valor inválido. Digite um número, ex.: 150,00")
                continue
            if valor_base < 0:
                sg.popup("O valor base não pode ser negativo")
                continue
            if numero_parcelas < 1 or numero_parcelas > 12:
                sg.popup("O número de parcelas deve ser de 1 até 12")
                continue

            self.close()
            return {"codigo": codigo,
                    "cpf_paciente": self.__limpa_cpf(values["cpf_paciente"]),
                    "cpf_profissional": self.__limpa_cpf(values["cpf_profissional"]),
                    "codigo_clinica": codigo_clinica,
                    "codigo_tipo": codigo_tipo,
                    "data": data,
                    "horario_inicio": horario_inicio,
                    "horario_fim": horario_fim,
                    "valor_base": valor_base,
                    "numero_parcelas": numero_parcelas}

    def mostra_atendimentos(self, dados_atendimentos):
        texto = ""
        for dados in dados_atendimentos:
            texto += f"Código: {dados['codigo']}\n"
            texto += f"Data: {dados['data']} das {dados['horario_inicio']} às {dados['horario_fim']}\n"
            texto += f"Clínica: {dados['clinica']}\n"
            texto += f"Paciente: {dados['paciente']}\n"
            texto += f"Profissional: {dados['profissional']}\n"
            texto += f"Tipo: {dados['tipo_atendimento']}\n"
            texto += f"Valor total: R$ {dados['valor_total']:.2f}\n"
            texto += f"Pago: R$ {dados['total_pago']:.2f} - Restante: R$ {dados['valor_restante']:.2f}\n"
            texto += f"Parcelas: {dados['parcelas_pagas']} de {dados['numero_parcelas']}\n"
            texto += "----------------------------------------\n"
        sg.popup_scrolled(texto, title="Atendimentos", size=(60, 20))

    def mostra_mensagem(self, mensagem):
        sg.popup(mensagem, title="Atendimentos")

    def seleciona_atendimento(self):
        return self.__le_codigo("Selecionar Atendimento", "Código do atendimento:")

    def pega_dados_procedimento(self):
        layout = [
            [sg.Text("Código do procedimento:", size=(28, 1)), sg.InputText(key="codigo")],
            [sg.Text("Descrição:", size=(28, 1)), sg.InputText(key="descricao")],
            [sg.Text("Custo (R$):", size=(28, 1)), sg.InputText(key="custo")],
            [sg.Text("CPF do profissional responsável:", size=(28, 1)), sg.InputText(key="cpf_profissional")],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Dados do Procedimento", layout)

        while True:
            button, values = self.open()
            if button == sg.WIN_CLOSED or button == "Cancelar":
                self.close()
                return None
            try:
                codigo = int(values["codigo"])
            except ValueError:
                sg.popup("O código precisa ser um número inteiro")
                continue
            descricao = values["descricao"].strip()
            if descricao == "":
                sg.popup("A descrição não pode ficar vazia")
                continue
            try:
                custo = self.__converte_valor(values["custo"])
            except ValueError:
                sg.popup("Custo inválido. Digite um número, ex.: 150,00")
                continue
            if custo < 0:
                sg.popup("O custo não pode ser negativo")
                continue

            self.close()
            return {"codigo": codigo,
                    "descricao": descricao,
                    "custo": custo,
                    "cpf_profissional": self.__limpa_cpf(values["cpf_profissional"])}

    def mostra_procedimentos(self, dados_procedimentos):
        texto = ""
        for dados in dados_procedimentos:
            texto += f"Código: {dados['codigo']}\n"
            texto += f"Descrição: {dados['descricao']}\n"
            texto += f"Custo: R$ {dados['custo']:.2f}\n"
            texto += f"Profissional: {dados['profissional']}\n"
            texto += "----------------------------------------\n"
        sg.popup_scrolled(texto, title="Procedimentos", size=(60, 15))

    def seleciona_procedimento(self):
        return self.__le_codigo("Selecionar Procedimento", "Código do procedimento:")

    def __le_codigo(self, titulo, mensagem):
        layout = [
            [sg.Text(mensagem), sg.InputText(key="codigo")],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window(titulo, layout)

        while True:
            button, values = self.open()
            if button == sg.WIN_CLOSED or button == "Cancelar":
                self.close()
                return None
            try:
                codigo = int(values["codigo"])
            except ValueError:
                sg.popup("Digite um número inteiro")
                continue
            self.close()
            return codigo

    def __converte_data(self, texto):
        return datetime.strptime(texto.strip(), "%d/%m/%Y").date()

    def __converte_horario(self, texto):
        return time.fromisoformat(texto.strip())

    def __converte_valor(self, texto):
        return float(texto.strip().replace(",", "."))

    def __limpa_cpf(self, texto):
        return texto.strip().replace(".", "").replace("-", "")