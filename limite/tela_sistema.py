import FreeSimpleGUI as sg

class TelaSistema:

    def __init__(self):
        self.__window = None

    def open(self):
        button, values = self.__window.read()
        return button, values

    def close(self):
        self.__window.close()

    def mostra_tela_opcoes(self):
        layout = [
            [sg.Text("Sistema de Clínicas", font=("Helvetica", 18))],
            [sg.Text("Escolha uma opção:")],
            [sg.Button("Pacientes", key=1, size=(30, 1))],
            [sg.Button("Profissionais", key=2, size=(30, 1))],
            [sg.Button("Clínicas", key=3, size=(30, 1))],
            [sg.Button("Tipos de Atendimento", key=4, size=(30, 1))],
            [sg.Button("Atendimentos", key=5, size=(30, 1))],
            [sg.Button("Pagamentos", key=6, size=(30, 1))],
            [sg.Button("Relatórios", key=7, size=(30, 1))],
            [sg.Button("Finalizar sistema", key=0, size=(30, 1))]
        ]
        self.__window = sg.Window("Sistema de Clínicas", layout)
        button, values = self.open()
        self.close()
        if button == sg.WIN_CLOSED:
            return 0
        return button