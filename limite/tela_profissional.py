import FreeSimpleGUI as sg


class TelaProfissional:

    def __init__(self):
        self.__window = None

    def open(self):
        button, values = self.__window.read()
        return button, values

    def close(self):
        self.__window.close()

    def mostra_tela_opcoes(self):
        layout = [
            [sg.Text("Profissionais", font=("Helvetica", 16))],
            [sg.Button("Incluir profissional", key=1, size=(30, 1))],
            [sg.Button("Alterar profissional", key=2, size=(30, 1))],
            [sg.Button("Excluir profissional", key=3, size=(30, 1))],
            [sg.Button("Listar profissionais", key=4, size=(30, 1))],
            [sg.Button("Retornar", key=0, size=(30, 1))]
        ]
        self.__window = sg.Window("Profissionais", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED:
            return 0
        return button

    def pega_dados_profissional(self, dados=None):
        if dados is None:
            dados = {"nome": "", "celular": "", "cpf": "",
                     "especialidade": "", "registro_profissional": ""}

        layout = [
            [sg.Text("Dados do Profissional", font=("Helvetica", 16))],
            [sg.Text("Nome:", size=(22, 1)), sg.InputText(dados["nome"], key="nome")],
            [sg.Text("Celular:", size=(22, 1)), sg.InputText(dados["celular"], key="celular")],
            [sg.Text("CPF (11 dígitos):", size=(22, 1)), sg.InputText(dados["cpf"], key="cpf")],
            [sg.Text("Especialidade:", size=(22, 1)),
             sg.InputText(dados["especialidade"], key="especialidade")],
            [sg.Text("Registro profissional:", size=(22, 1)),
             sg.InputText(dados["registro_profissional"], key="registro_profissional")],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Profissional", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED or button == "Cancelar":
            return None
        return {"nome": values["nome"],
                "celular": values["celular"],
                "cpf": values["cpf"].replace(".", "").replace("-", "").strip(),
                "especialidade": values["especialidade"],
                "registro_profissional": values["registro_profissional"]}

    def mostra_profissional(self, dados_profissionais):
        texto = ""
        for dados in dados_profissionais:
            texto += "Nome: " + dados["nome"] + "\n"
            texto += "CPF: " + dados["cpf"] + "\n"
            texto += "Celular: " + dados["celular"] + "\n"
            texto += "Especialidade: " + dados["especialidade"] + "\n"
            texto += "Registro profissional: " + dados["registro_profissional"] + "\n"
            texto += "-" * 40 + "\n"
        sg.popup_scrolled(texto, title="Profissionais", size=(60, 20))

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
        sg.popup(mensagem, title="Profissionais")
