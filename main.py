import sqlite3
import sys
from pathlib import Path

from PyQt5 import QtCore, QtWidgets, uic
from PyQt5.QtWidgets import QHeaderView, QMessageBox, QTableWidgetItem

from banco import cadastrar_produto, criar_tabela, pesquisar_produtos


# ---------------------------------------------------------
# Caminhos do projeto
# ---------------------------------------------------------

PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_TELAS = PASTA_PROJETO / "telas"

ARQUIVO_MENU = PASTA_TELAS / "menu.ui"
ARQUIVO_CADASTRO = PASTA_TELAS / "cadastro.ui"
ARQUIVO_PESQUISA = PASTA_TELAS / "pesquisa.ui"
ARQUIVO_SOBRE = PASTA_TELAS / "sobre.ui"


def verificar_arquivos():
    """
    Verifica se todas as telas necessárias existem.
    """

    arquivos = [
        ARQUIVO_MENU,
        ARQUIVO_CADASTRO,
        ARQUIVO_PESQUISA,
        ARQUIVO_SOBRE,
    ]

    arquivos_ausentes = [
        arquivo for arquivo in arquivos if not arquivo.exists()
    ]

    if arquivos_ausentes:
        nomes = "\n".join(str(arquivo) for arquivo in arquivos_ausentes)

        raise FileNotFoundError(
            "Os seguintes arquivos não foram encontrados:\n"
            f"{nomes}"
        )


# ---------------------------------------------------------
# Tela de Cadastro
# ---------------------------------------------------------

class TelaCadastro(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        uic.loadUi(str(ARQUIVO_CADASTRO), self)

        self.btnSalvar.clicked.connect(self.salvar)
        self.btnLimpar.clicked.connect(self.limpar_campos)
        self.btnFechar.clicked.connect(self.close)

        self.lineCodigo.setFocus()

    def salvar(self):
        """
        Captura os dados da tela e grava no banco.
        """

        codigo = self.lineCodigo.text().strip()
        nome = self.lineNome.text().strip()
        descricao = self.textDescricao.toPlainText().strip()
        quantidade = self.spinQuantidade.value()
        localizacao = self.lineLocalizacao.text().strip()

        if self.comboCategoria.currentIndex() == 0:
            categoria = ""
        else:
            categoria = self.comboCategoria.currentText()

        if self.radioNovo.isChecked():
            estado = "Novo"
        else:
            estado = "Usado"

        ativo = self.checkAtivo.isChecked()

        # Validação dos campos obrigatórios
        if not codigo:
            QMessageBox.warning(
                self,
                "Campo obrigatório",
                "Informe o código do produto.",
            )

            self.lineCodigo.setFocus()
            return

        if not nome:
            QMessageBox.warning(
                self,
                "Campo obrigatório",
                "Informe o nome do produto.",
            )

            self.lineNome.setFocus()
            return

        try:
            produto_id = cadastrar_produto(
                codigo=codigo,
                nome=nome,
                descricao=descricao,
                categoria=categoria,
                quantidade=quantidade,
                localizacao=localizacao,
                estado=estado,
                ativo=ativo,
            )

        except sqlite3.IntegrityError:
            QMessageBox.warning(
                self,
                "Código já cadastrado",
                (
                    f"Já existe um produto com o código {codigo}.\n\n"
                    "Informe um código diferente."
                ),
            )

            self.lineCodigo.selectAll()
            self.lineCodigo.setFocus()
            return

        except Exception as erro:
            QMessageBox.critical(
                self,
                "Erro no cadastro",
                (
                    "Não foi possível cadastrar o produto.\n\n"
                    f"Detalhes: {erro}"
                ),
            )
            return

        QMessageBox.information(
            self,
            "Cadastro concluído",
            (
                "Produto cadastrado com sucesso!\n\n"
                f"Identificador do produto: {produto_id}"
            ),
        )

        self.limpar_campos()

    def limpar_campos(self):
        """
        Retorna todos os campos ao estado inicial.
        """

        self.lineCodigo.clear()
        self.lineNome.clear()
        self.textDescricao.clear()
        self.comboCategoria.setCurrentIndex(0)
        self.spinQuantidade.setValue(0)
        self.lineLocalizacao.clear()
        self.radioNovo.setChecked(True)
        self.checkAtivo.setChecked(True)

        self.lineCodigo.setFocus()


# ---------------------------------------------------------
# Tela de Pesquisa
# ---------------------------------------------------------

class TelaPesquisa(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        uic.loadUi(str(ARQUIVO_PESQUISA), self)

        self.btnPesquisar.clicked.connect(self.pesquisar)
        self.btnLimparPesquisa.clicked.connect(self.limpar_pesquisa)
        self.btnFechar.clicked.connect(self.close)

        # Permite pesquisar pressionando Enter
        self.linePesquisa.returnPressed.connect(self.pesquisar)

        self.configurar_tabela()

        # Exibe os produtos assim que a janela for aberta
        self.pesquisar()

    def configurar_tabela(self):
        """
        Configura o tamanho e o comportamento das colunas.
        """

        tabela = self.tableResultados
        cabecalho = tabela.horizontalHeader()

        tabela.verticalHeader().setVisible(False)

        cabecalho.setSectionResizeMode(
            QHeaderView.Interactive
        )

        larguras = {
            0: 55,   # ID
            1: 90,   # Código
            2: 170,  # Nome
            3: 230,  # Descrição
            4: 150,  # Categoria
            5: 95,   # Quantidade
            6: 135,  # Localização
            7: 85,   # Estado
            8: 70,   # Ativo
        }

        for coluna, largura in larguras.items():
            tabela.setColumnWidth(coluna, largura)

        cabecalho.setStretchLastSection(True)

    def pesquisar(self):
        """
        Pesquisa produtos no banco e mostra na tabela.
        """

        termo = self.linePesquisa.text().strip()
        filtro = self.comboFiltro.currentText()

        try:
            produtos = pesquisar_produtos(
                termo=termo,
                filtro=filtro,
            )

        except Exception as erro:
            QMessageBox.critical(
                self,
                "Erro na pesquisa",
                (
                    "Não foi possível executar a pesquisa.\n\n"
                    f"Detalhes: {erro}"
                ),
            )
            return

        self.exibir_resultados(produtos)

    def exibir_resultados(self, produtos):
        """
        Insere os produtos encontrados na QTableWidget.
        """

        tabela = self.tableResultados

        # Evita que a ordenação desorganize as linhas
        # enquanto os valores estão sendo inseridos.
        tabela.setSortingEnabled(False)
        tabela.clearContents()
        tabela.setRowCount(len(produtos))

        for linha, produto in enumerate(produtos):
            valores = [
                produto["id"],
                produto["codigo"],
                produto["nome"],
                produto["descricao"],
                produto["categoria"],
                produto["quantidade"],
                produto["localizacao"],
                produto["estado"],
                "Sim" if produto["ativo"] else "Não",
            ]

            for coluna, valor in enumerate(valores):
                if valor is None:
                    valor = ""

                item = QTableWidgetItem(str(valor))

                # Centraliza ID, quantidade e situação.
                if coluna in (0, 5, 8):
                    item.setTextAlignment(
                        QtCore.Qt.AlignCenter
                    )

                tabela.setItem(linha, coluna, item)

        tabela.setSortingEnabled(True)

        quantidade = len(produtos)

        if quantidade == 1:
            texto = "1 produto"
        else:
            texto = f"{quantidade} produtos"

        self.labelQuantidadeResultados.setText(texto)

    def limpar_pesquisa(self):
        """
        Limpa os filtros e volta a exibir todos os produtos.
        """

        self.linePesquisa.clear()
        self.comboFiltro.setCurrentIndex(0)
        self.pesquisar()
        self.linePesquisa.setFocus()


# ---------------------------------------------------------
# Tela Sobre
# ---------------------------------------------------------

class TelaSobre(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        uic.loadUi(str(ARQUIVO_SOBRE), self)

        self.btnFechar.clicked.connect(self.close)


# ---------------------------------------------------------
# Tela de Menu
# ---------------------------------------------------------

class TelaMenu(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi(str(ARQUIVO_MENU), self)

        self.btnCadastro.clicked.connect(
            self.abrir_cadastro
        )

        self.btnPesquisa.clicked.connect(
            self.abrir_pesquisa
        )

        self.btnSobre.clicked.connect(
            self.abrir_sobre
        )

        self.btnSair.clicked.connect(
            self.fechar_programa
        )

    def abrir_cadastro(self):
        janela = TelaCadastro(self)
        janela.exec_()

    def abrir_pesquisa(self):
        janela = TelaPesquisa(self)
        janela.exec_()

    def abrir_sobre(self):
        janela = TelaSobre(self)
        janela.exec_()

    def fechar_programa(self):
        resposta = QMessageBox.question(
            self,
            "Fechar programa",
            "Deseja realmente fechar o sistema?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )

        if resposta == QMessageBox.Yes:
            QtWidgets.QApplication.instance().quit()


# ---------------------------------------------------------
# Inicialização
# ---------------------------------------------------------

def executar():
    verificar_arquivos()
    criar_tabela()

    aplicativo = QtWidgets.QApplication(sys.argv)

    aplicativo.setApplicationName(
        "Sistema de Almoxarifado"
    )

    janela = TelaMenu()
    janela.show()

    sys.exit(aplicativo.exec_())


if __name__ == "__main__":
    executar()

