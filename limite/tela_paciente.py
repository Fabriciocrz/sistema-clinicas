from datetime import datetime

import FreeSimpleGUI as sg


class TelaPaciente:

    def __init__(self):
        self.__window = None

    def open(self):
        button, values = self.__window.read()
        return button, values

    def close(self):
        self.__window.close()

    def mostra_tela_opcoes(self):
        layout = [
            [sg.Text("Pacientes", font=("Helvetica", 16))],
            [sg.Button("Incluir paciente", key=1, size=(30, 1))],
            [sg.Button("Alterar paciente", key=2, size=(30, 1))],
            [sg.Button("Excluir paciente", key=3, size=(30, 1))],
            [sg.Button("Listar pacientes", key=4, size=(30, 1))],
            [sg.Button("Retornar", key=0, size=(30, 1))]
        ]
        self.__window = sg.Window("Pacientes", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED:
            return 0
        return button

    def pega_dados_paciente(self, dados=None):
        # sem dados: inclusão (campos vazios); com dados: alteração (campos preenchidos)
        if dados is None:
            dados = {"nome": "", "celular": "", "cpf": "",
                     "data_nascimento": None, "tem_responsavel": False}

        nascimento = ""
        if dados["data_nascimento"] is not None:
            nascimento = dados["data_nascimento"].strftime("%d/%m/%Y")

        layout = [
            [sg.Text("Dados do Paciente", font=("Helvetica", 16))],
            [sg.Text("Nome:", size=(28, 1)), sg.InputText(dados["nome"], key="nome")],
            [sg.Text("Celular:", size=(28, 1)), sg.InputText(dados["celular"], key="celular")],
            [sg.Text("CPF (11 dígitos):", size=(28, 1)), sg.InputText(dados["cpf"], key="cpf")],
            [sg.Text("Data de nascimento (dd/mm/aaaa):", size=(28, 1)),
             sg.InputText(nascimento, key="data_nascimento")],
            [sg.Checkbox("Tem responsável", default=dados["tem_responsavel"], key="tem_responsavel")],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Paciente", layout)

        while True:
            button, values = self.open()
            if button == sg.WIN_CLOSED or button == "Cancelar":
                self.close()
                return None

            try:
                data_nascimento = datetime.strptime(values["data_nascimento"].strip(), "%d/%m/%Y").date()
            except ValueError:
                self.mostra_mensagem("Data inválida. Use o formato dd/mm/aaaa.")
                continue

            self.close()
            return {"nome": values["nome"],
                    "celular": values["celular"],
                    "cpf": values["cpf"].replace(".", "").replace("-", "").strip(),
                    "data_nascimento": data_nascimento,
                    "tem_responsavel": values["tem_responsavel"]}

    def mostra_paciente(self, dados_pacientes):
        texto = ""
        for dados in dados_pacientes:
            texto += "Nome: " + dados["nome"] + "\n"
            texto += "Celular: " + dados["celular"] + "\n"
            texto += "CPF: " + dados["cpf"] + "\n"
            texto += "Data de nascimento: " + dados["data_nascimento"].strftime("%d/%m/%Y") + "\n"
            if dados["tem_responsavel"]:
                texto += "Tem responsável: Sim\n"
            else:
                texto += "Tem responsável: Não\n"
            texto += "-" * 40 + "\n"
        sg.popup_scrolled(texto, title="Pacientes", size=(60, 20))

    def seleciona_paciente(self):
        layout = [
            [sg.Text("CPF do paciente:"), sg.InputText(key="cpf", size=(15, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Selecionar Paciente", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED or button == "Cancelar":
            return None
        return values["cpf"].replace(".", "").replace("-", "").strip()

    def mostra_mensagem(self, mensagem):
        sg.popup(mensagem, title="Pacientes")
