import FreeSimpleGUI as sg


class TelaTipoAtendimento:

    def __init__(self):
        self.__window = None

    def open(self):
        button, values = self.__window.read()
        return button, values

    def close(self):
        self.__window.close()

    def mostra_tela_opcoes(self):
        layout = [
            [sg.Text("Tipo de Atendimento", font=("Helvetica", 16))],
            [sg.Button("Incluir", key=1, size=(25, 1))],
            [sg.Button("Alterar", key=2, size=(25, 1))],
            [sg.Button("Excluir", key=3, size=(25, 1))],
            [sg.Button("Listar", key=4, size=(25, 1))],
            [sg.Button("Retornar", key=0, size=(25, 1))]
        ]
        self.__window = sg.Window("Tipo de Atendimento", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED:
            return 0
        return button

    def pega_dados_tipo_atendimento(self):
        layout = [
            [sg.Text("Código:", size=(10, 1)), sg.InputText(key="codigo")],
            [sg.Text("Nome:", size=(10, 1)), sg.InputText(key="nome")],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Dados do Tipo de Atendimento", layout)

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
            nome = values["nome"].strip()
            if nome == "":
                sg.popup("O nome não pode ficar vazio")
                continue
            self.close()
            return {"codigo": codigo, "nome": nome}

    def mostra_tipos_atendimento(self, dados_tipos):
        texto = ""
        for dados in dados_tipos:
            texto += f"Código: {dados['codigo']} - Nome: {dados['nome']}\n"
        sg.popup_scrolled(texto, title="Tipos de Atendimento", size=(50, 15))

    def mostra_mensagem(self, mensagem):
        sg.popup(mensagem, title="Tipo de Atendimento")

    def seleciona_tipo_atendimento(self):
        layout = [
            [sg.Text("Código do tipo de atendimento:"), sg.InputText(key="codigo")],
            [sg.Button("Confirmar"), sg.Button("Cancelar")]
        ]
        self.__window = sg.Window("Selecionar Tipo de Atendimento", layout)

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