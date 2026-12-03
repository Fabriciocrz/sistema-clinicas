from datetime import datetime

import FreeSimpleGUI as sg


class TelaClinica:

    def __init__(self):
        self.__window = None

    def open(self):
        button, values = self.__window.read()
        return button, values

    def close(self):
        self.__window.close()

    def mostra_tela_opcoes(self):
        layout = [
            [sg.Text("Clínicas", font=("Helvetica", 16))],
            [sg.Button("Incluir clínica", key=1, size=(30, 1))],
            [sg.Button("Alterar clínica", key=2, size=(30, 1))],
            [sg.Button("Excluir clínica", key=3, size=(30, 1))],
            [sg.Button("Listar clínicas", key=4, size=(30, 1))],
            [sg.Button("Vincular profissional", key=5, size=(30, 1))],
            [sg.Button("Desvincular profissional", key=6, size=(30, 1))],
            [sg.Button("Retornar", key=0, size=(30, 1))]
        ]
        self.__window = sg.Window("Clínicas", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED:
            return 0
        return button

    def pega_dados_clinica(self, dados=None):
        # sem dados: inclusão (campos vazios); com dados: alteração (campos preenchidos)
        if dados is None:
            dados = {"codigo": "", "nome": "", "cidade": "", "descricao": "",
                     "horario_abertura": None, "horario_fechamento": None}

        abertura = ""
        if dados["horario_abertura"] is not None:
            abertura = dados["horario_abertura"].strftime("%H:%M")
        fechamento = ""
        if dados["horario_fechamento"] is not None:
            fechamento = dados["horario_fechamento"].strftime("%H:%M")

        layout = [
            [sg.Text("Dados da Clínica", font=("Helvetica", 16))],
            [sg.Text("Código:", size=(26, 1)), sg.InputText(dados["codigo"], key="codigo")],
            [sg.Text("Nome:", size=(26, 1)), sg.InputText(dados["nome"], key="nome")],
            [sg.Text("Cidade:", size=(26, 1)), sg.InputText(dados["cidade"], key="cidade")],
            [sg.Text("Descrição:", size=(26, 1)), sg.InputText(dados["descricao"], key="descricao")],
            [sg.Text("Horário de abertura (HH:MM):", size=(26, 1)),
             sg.InputText(abertura, key="horario_abertura")],
            [sg.Text("Horário de fechamento (HH:MM):", size=(26, 1)),
             sg.InputText(fechamento, key="horario_fechamento")],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Clínica", layout)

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
                horario_abertura = datetime.strptime(values["horario_abertura"].strip(), "%H:%M").time()
                horario_fechamento = datetime.strptime(values["horario_fechamento"].strip(), "%H:%M").time()
            except ValueError:
                self.mostra_mensagem("Horário inválido. Use o formato HH:MM.")
                continue

            self.close()
            return {"nome": values["nome"],
                    "cidade": values["cidade"],
                    "descricao": values["descricao"],
                    "horario_abertura": horario_abertura,
                    "horario_fechamento": horario_fechamento,
                    "codigo": codigo}

    def mostra_clinica(self, dados_clinicas):
        texto = ""
        for dados in dados_clinicas:
            texto += "Código: " + str(dados["codigo"]) + "\n"
            texto += "Nome: " + dados["nome"] + "\n"
            texto += "Cidade: " + dados["cidade"] + "\n"
            texto += "Descrição: " + dados["descricao"] + "\n"
            texto += ("Funcionamento: " + dados["horario_abertura"].strftime("%H:%M")
                      + " às " + dados["horario_fechamento"].strftime("%H:%M") + "\n")

            profissionais = ""
            for profissional in dados["profissionais"]:
                if profissionais != "":
                    profissionais += ", "
                profissionais += profissional["nome"] + " (CPF " + profissional["cpf"] + ")"
            if profissionais == "":
                profissionais = "-"
            texto += "Profissionais: " + profissionais + "\n"
            texto += "-" * 40 + "\n"
        sg.popup_scrolled(texto, title="Clínicas", size=(70, 20))

    def seleciona_clinica(self):
        layout = [
            [sg.Text("Código da clínica:"), sg.InputText(key="codigo", size=(10, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Selecionar Clínica", layout)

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

    def seleciona_profissional(self):
        layout = [
            [sg.Text("CPF do profissional:"), sg.InputText(key="cpf", size=(15, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Selecionar Profissional", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED or button == "Cancelar":
            return None
        return values["cpf"].replace(".", "").replace("-", "").strip()

    def mostra_mensagem(self, mensagem):
        sg.popup(mensagem, title="Clínicas")
