from datetime import datetime

import FreeSimpleGUI as sg


class TelaPagamento:

    def __init__(self):
        self.__window = None

    def open(self):
        button, values = self.__window.read()
        return button, values

    def close(self):
        self.__window.close()

    def mostra_tela_opcoes(self):
        layout = [
            [sg.Text("Pagamentos", font=("Helvetica", 16))],
            [sg.Button("Incluir pagamento", key=1, size=(36, 1))],
            [sg.Button("Alterar pagamento", key=2, size=(36, 1))],
            [sg.Button("Excluir pagamento", key=3, size=(36, 1))],
            [sg.Button("Listar pagamentos de um atendimento", key=4, size=(36, 1))],
            [sg.Button("Retornar", key=0, size=(36, 1))]
        ]
        self.__window = sg.Window("Pagamentos", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED:
            return 0
        return button

    def seleciona_modalidade(self):
        layout = [
            [sg.Text("Modalidade do pagamento:", font=("Helvetica", 14))],
            [sg.Button("Dinheiro", key=1, size=(12, 1)),
             sg.Button("Cartão", key=2, size=(12, 1)),
             sg.Button("Pix", key=3, size=(12, 1))],
            [sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Modalidade", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED or button == "Cancelar":
            return None
        return button

    def pega_dados_pagamento(self, dados=None):
        modalidade = self.seleciona_modalidade()
        if modalidade is None:
            return None

        layout = [
            [sg.Text("Dados do Pagamento", font=("Helvetica", 16))],
            [sg.Text("Código do pagamento:", size=(28, 1)), sg.InputText(key="codigo")],
            [sg.Text("Data do pagamento (dd/mm/aaaa):", size=(28, 1)), sg.InputText(key="data")]
        ]
        if modalidade == 2:
            layout.append([sg.Text("Número do cartão:", size=(28, 1)), sg.InputText(key="numero_cartao")])
            layout.append([sg.Text("Bandeira:", size=(28, 1)), sg.InputText(key="bandeira")])
        if modalidade == 3:
            layout.append([sg.Text("CPF do pagador:", size=(28, 1)), sg.InputText(key="cpf_pagador")])
        layout.append([sg.Button("Confirmar"), sg.Button("Cancelar")])
        self.__window = sg.Window("Pagamento", layout)

        while True:
            button, values = self.open()
            if button == sg.WIN_CLOSED or button == "Cancelar":
                self.close()
                return None

            try:
                codigo = int(values["codigo"])
            except ValueError:
                self.mostra_mensagem("Código inválido: digite um número inteiro.")
                continue

            try:
                data = datetime.strptime(values["data"].strip(), "%d/%m/%Y").date()
            except ValueError:
                self.mostra_mensagem("Data inválida. Use o formato dd/mm/aaaa.")
                continue

            self.close()
            resultado = {"modalidade": modalidade, "codigo": codigo, "data": data}
            if modalidade == 2:
                resultado["numero_cartao"] = values["numero_cartao"]
                resultado["bandeira"] = values["bandeira"]
            if modalidade == 3:
                resultado["cpf_pagador"] = values["cpf_pagador"].replace(".", "").replace("-", "").strip()
            return resultado

    def mostra_pagamento(self, dados_pagamentos):
        texto = ""
        for dados in dados_pagamentos:
            texto += "Código: " + str(dados["codigo"]) + "\n"
            texto += "Modalidade: " + dados["modalidade"] + "\n"
            texto += "Data: " + dados["data"] + "\n"
            texto += f"Valor pago: R$ {dados['valor_pago']:.2f}\n"
            texto += "-" * 40 + "\n"
        if texto == "":
            texto = "Nenhum pagamento registrado."
        sg.popup_scrolled(texto, title="Pagamentos", size=(60, 20))

    def seleciona_pagamento(self):
        layout = [
            [sg.Text("Código do pagamento:"), sg.InputText(key="codigo", size=(10, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Selecionar Pagamento", layout)

        while True:
            button, values = self.open()
            if button == sg.WIN_CLOSED or button == "Cancelar":
                self.close()
                return None

            try:
                codigo = int(values["codigo"])
            except ValueError:
                self.mostra_mensagem("Código inválido: digite um número inteiro.")
                continue

            self.close()
            return codigo

    def seleciona_atendimento(self):
        layout = [
            [sg.Text("Código do atendimento:"), sg.InputText(key="codigo", size=(10, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Selecionar Atendimento", layout)

        while True:
            button, values = self.open()
            if button == sg.WIN_CLOSED or button == "Cancelar":
                self.close()
                return None

            try:
                codigo = int(values["codigo"])
            except ValueError:
                self.mostra_mensagem("Código inválido: digite um número inteiro.")
                continue

            self.close()
            return codigo

    def mostra_mensagem(self, mensagem):
        sg.popup(mensagem, title="Pagamentos")
