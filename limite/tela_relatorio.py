import FreeSimpleGUI as sg


class TelaRelatorio:

    def __init__(self):
        self.__window = None

    def open(self):
        button, values = self.__window.read()
        return button, values

    def close(self):
        self.__window.close()

    def mostra_tela_opcoes(self):
        layout = [
            [sg.Text("Relatórios", font=("Helvetica", 16))],
            [sg.Button("Clínicas com mais atendimentos", key=1, size=(38, 1))],
            [sg.Button("Atendimentos mais caros e mais baratos", key=2, size=(38, 1))],
            [sg.Button("Procedimentos mais realizados", key=3, size=(38, 1))],
            [sg.Button("Procedimentos mais caros e mais baratos", key=4, size=(38, 1))],
            [sg.Button("Retornar", key=0, size=(38, 1))]
        ]
        self.__window = sg.Window("Relatórios", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED:
            return 0
        return button

    def mostra_relatorio(self, titulo, linhas):
        texto = titulo + "\n\n"
        for linha in linhas:
            texto += linha + "\n"
        sg.popup_scrolled(texto, title=titulo, size=(60, 10))

    def mostra_mensagem(self, mensagem):
        sg.popup(mensagem, title="Relatórios")
