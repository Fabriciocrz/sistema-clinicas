from entidade.tipo_atendimento import TipoAtendimento
from limite.tela_tipo_atendimento import TelaTipoAtendimento
from persistencia.tipo_atendimento_dao import TipoAtendimentoDAO

class ControladorTipoAtendimento:

    def __init__(self, controlador_sistema):
        self.__controlador_sistema = controlador_sistema
        self.__tipo_atendimento_dao = TipoAtendimentoDAO()
        self.__tela_tipo_atendimento = TelaTipoAtendimento()

    def retornar(self):
        pass

    def abre_tela(self):
        lista_opcoes = {1: self.incluir_tipo_atendimento, 2: self.alterar_tipo_atendimento, 3: self.excluir_tipo_atendimento,
                        4: self.listar_tipos_atendimento}

        while True:
            opcao_escolhida = self.__tela_tipo_atendimento.mostra_tela_opcoes()
            if opcao_escolhida == 0:
                self.retornar()
                return
            funcao_escolhida = lista_opcoes[opcao_escolhida]
            funcao_escolhida()

    def incluir_tipo_atendimento(self):
        dados = self.__tela_tipo_atendimento.pega_dados_tipo_atendimento()
        if dados == None:
         return

        if self.pega_tipo_atendimento_por_codigo(dados["codigo"]) != None:
            self.__tela_tipo_atendimento.mostra_mensagem("Atenção: ja tem um tipo de atendimento com esse código") 
            return
        
        tipo_atendimento = TipoAtendimento(dados["codigo"], dados["nome"])
        self.__tipo_atendimento_dao.add(tipo_atendimento)       
        self.__tela_tipo_atendimento.mostra_mensagem("Novo tipo de atendimento adicionado") 

    def alterar_tipo_atendimento(self):
        self.listar_tipos_atendimento()
        codigo = self.__tela_tipo_atendimento.seleciona_tipo_atendimento()
        tipo_atendimento = self.pega_tipo_atendimento_por_codigo(codigo)

        if tipo_atendimento == None:
            self.__tela_tipo_atendimento.mostra_mensagem("Tipo de atendimento não encontrado")
            return

        novos_dados = self.__tela_tipo_atendimento.pega_dados_tipo_atendimento()
        if novos_dados == None:
         return

        outro_codigo = self.pega_tipo_atendimento_por_codigo(novos_dados["codigo"])
        if outro_codigo != None and outro_codigo != tipo_atendimento:
            self.__tela_tipo_atendimento.mostra_mensagem("Atenção: ja tem um tipo de atendimento com esse código")

        else:
            codigo_antigo = tipo_atendimento.codigo
            tipo_atendimento.codigo = novos_dados["codigo"]
            tipo_atendimento.nome = novos_dados["nome"]
            self.__tipo_atendimento_dao.remove(codigo_antigo)
            self.__tipo_atendimento_dao.add(tipo_atendimento)
            self.__controlador_sistema.controlador_atendimento.atualiza_atendimentos()
            self.__tela_tipo_atendimento.mostra_mensagem("Tipo de atendimento alterado")


    def excluir_tipo_atendimento(self):
        self.listar_tipos_atendimento()
        codigo = self.__tela_tipo_atendimento.seleciona_tipo_atendimento()
        tipo_atendimento = self.pega_tipo_atendimento_por_codigo(codigo)

        if tipo_atendimento == None:
            self.__tela_tipo_atendimento.mostra_mensagem("Tipo de atendimento não encontrado")
            return
        else:
            for atendimento in self.__controlador_sistema.controlador_atendimento.atendimentos:
                if atendimento.tipo_atendimento.codigo == tipo_atendimento.codigo:
                    self.__tela_tipo_atendimento.mostra_mensagem("Tipo de atendimento em uso, não pode ser removido")
                    return
            self.__tipo_atendimento_dao.remove(tipo_atendimento.codigo)
            self.__tela_tipo_atendimento.mostra_mensagem("Tipo de atendimento removido")

    def listar_tipos_atendimento(self):

        tipos = self.__tipo_atendimento_dao.get_all()
        if len(tipos) == 0:
            self.__tela_tipo_atendimento.mostra_mensagem("Nenhum tipo de atendimento registrado")
            return

        else:
         dados_tipos = []
         for tipo_atendimento in tipos:
             dados_tipos.append({"codigo": tipo_atendimento.codigo, "nome": tipo_atendimento.nome})
         self.__tela_tipo_atendimento.mostra_tipos_atendimento(dados_tipos)

    def pega_tipo_atendimento_por_codigo(self, codigo: int) -> TipoAtendimento:
        return self.__tipo_atendimento_dao.get(codigo)