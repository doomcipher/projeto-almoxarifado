from pathlib import Path

PROJETO = Path.home() / "Documents" / "projeto-almoxarifado"
PASTA_TELAS = PROJETO / "telas"

PASTA_TELAS.mkdir(parents=True, exist_ok=True)

pesquisa_ui = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>TelaPesquisa</class>

 <widget class="QDialog" name="TelaPesquisa">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>1050</width>
    <height>720</height>
   </rect>
  </property>

  <property name="minimumSize">
   <size>
    <width>900</width>
    <height>620</height>
   </size>
  </property>

  <property name="windowTitle">
   <string>Pesquisa de Produtos</string>
  </property>

  <property name="styleSheet">
   <string notr="true">
QDialog {
    background-color: #F1F5F9;
}

QFrame#headerFrame {
    background-color: #0F172A;
    border-radius: 18px;
}

QFrame#searchFrame,
QFrame#tableFrame {
    background-color: white;
    border: 1px solid #E2E8F0;
    border-radius: 18px;
}

QLabel#labelTitulo {
    color: white;
    font-size: 27px;
    font-weight: 700;
}

QLabel#labelSubtitulo {
    color: #CBD5E1;
    font-size: 14px;
}

QLabel {
    color: #334155;
    font-size: 14px;
    font-weight: 600;
}

QLabel#labelResultados {
    color: #0F172A;
    font-size: 17px;
    font-weight: 700;
}

QLabel#labelQuantidadeResultados {
    color: #64748B;
    font-size: 13px;
    font-weight: normal;
}

QLineEdit,
QComboBox {
    background-color: #F8FAFC;
    color: #0F172A;
    border: 1px solid #CBD5E1;
    border-radius: 9px;
    padding: 9px;
    font-size: 14px;
    min-height: 24px;
}

QLineEdit:focus,
QComboBox:focus {
    background-color: white;
    border: 2px solid #059669;
}

QPushButton {
    min-height: 45px;
    border-radius: 10px;
    padding-left: 18px;
    padding-right: 18px;
    font-size: 14px;
    font-weight: 700;
}

QPushButton#btnPesquisar {
    background-color: #059669;
    color: white;
    border: none;
}

QPushButton#btnPesquisar:hover {
    background-color: #047857;
}

QPushButton#btnPesquisar:pressed {
    background-color: #065F46;
}

QPushButton#btnLimparPesquisa {
    background-color: #E2E8F0;
    color: #334155;
    border: none;
}

QPushButton#btnLimparPesquisa:hover {
    background-color: #CBD5E1;
}

QPushButton#btnFechar {
    background-color: #FEE2E2;
    color: #B91C1C;
    border: 1px solid #FECACA;
}

QPushButton#btnFechar:hover {
    background-color: #FECACA;
}

QTableWidget {
    background-color: white;
    alternate-background-color: #F8FAFC;
    color: #0F172A;
    border: 1px solid #CBD5E1;
    border-radius: 10px;
    gridline-color: #E2E8F0;
    font-size: 13px;
    selection-background-color: #D1FAE5;
    selection-color: #065F46;
}

QTableWidget::item {
    padding: 7px;
}

QHeaderView::section {
    background-color: #0F172A;
    color: white;
    border: none;
    border-right: 1px solid #334155;
    padding: 9px;
    font-size: 13px;
    font-weight: 700;
}

QTableCornerButton::section {
    background-color: #0F172A;
    border: none;
}
   </string>
  </property>

  <layout class="QVBoxLayout" name="layoutPrincipal">
   <property name="leftMargin">
    <number>32</number>
   </property>
   <property name="topMargin">
    <number>28</number>
   </property>
   <property name="rightMargin">
    <number>32</number>
   </property>
   <property name="bottomMargin">
    <number>28</number>
   </property>
   <property name="spacing">
    <number>20</number>
   </property>

   <item>
    <widget class="QFrame" name="headerFrame">
     <property name="minimumSize">
      <size>
       <width>0</width>
       <height>115</height>
      </size>
     </property>

     <layout class="QVBoxLayout" name="layoutCabecalho">
      <property name="leftMargin">
       <number>24</number>
      </property>
      <property name="topMargin">
       <number>18</number>
      </property>
      <property name="rightMargin">
       <number>24</number>
      </property>
      <property name="bottomMargin">
       <number>18</number>
      </property>

      <item>
       <widget class="QLabel" name="labelTitulo">
        <property name="text">
         <string>PESQUISA DE PRODUTOS</string>
        </property>
        <property name="alignment">
         <set>Qt::AlignCenter</set>
        </property>
       </widget>
      </item>

      <item>
       <widget class="QLabel" name="labelSubtitulo">
        <property name="text">
         <string>Localize produtos armazenados no almoxarifado</string>
        </property>
        <property name="alignment">
         <set>Qt::AlignCenter</set>
        </property>
       </widget>
      </item>
     </layout>
    </widget>
   </item>

   <item>
    <widget class="QFrame" name="searchFrame">
     <layout class="QVBoxLayout" name="layoutPesquisa">
      <property name="leftMargin">
       <number>24</number>
      </property>
      <property name="topMargin">
       <number>20</number>
      </property>
      <property name="rightMargin">
       <number>24</number>
      </property>
      <property name="bottomMargin">
       <number>20</number>
      </property>
      <property name="spacing">
       <number>12</number>
      </property>

      <item>
       <widget class="QLabel" name="labelOrientacao">
        <property name="text">
         <string>Digite a informação que deseja pesquisar</string>
        </property>
       </widget>
      </item>

      <item>
       <layout class="QHBoxLayout" name="layoutCamposPesquisa">
        <property name="spacing">
         <number>12</number>
        </property>

        <item>
         <widget class="QComboBox" name="comboFiltro">
          <property name="minimumSize">
           <size>
            <width>170</width>
            <height>0</height>
           </size>
          </property>

          <item>
           <property name="text">
            <string>Todos os campos</string>
           </property>
          </item>

          <item>
           <property name="text">
            <string>Nome</string>
           </property>
          </item>

          <item>
           <property name="text">
            <string>Código</string>
           </property>
          </item>

          <item>
           <property name="text">
            <string>Categoria</string>
           </property>
          </item>

          <item>
           <property name="text">
            <string>Localização</string>
           </property>
          </item>
         </widget>
        </item>

        <item>
         <widget class="QLineEdit" name="linePesquisa">
          <property name="placeholderText">
           <string>Ex.: mouse, P001, informática ou prateleira A</string>
          </property>

          <property name="clearButtonEnabled">
           <bool>true</bool>
          </property>
         </widget>
        </item>

        <item>
         <widget class="QPushButton" name="btnPesquisar">
          <property name="cursor">
           <cursorShape>PointingHandCursor</cursorShape>
          </property>

          <property name="text">
           <string>Pesquisar</string>
          </property>
         </widget>
        </item>

        <item>
         <widget class="QPushButton" name="btnLimparPesquisa">
          <property name="cursor">
           <cursorShape>PointingHandCursor</cursorShape>
          </property>

          <property name="text">
           <string>Limpar</string>
          </property>
         </widget>
        </item>
       </layout>
      </item>
     </layout>
    </widget>
   </item>

   <item>
    <widget class="QFrame" name="tableFrame">
     <layout class="QVBoxLayout" name="layoutTabela">
      <property name="leftMargin">
       <number>24</number>
      </property>
      <property name="topMargin">
       <number>20</number>
      </property>
      <property name="rightMargin">
       <number>24</number>
      </property>
      <property name="bottomMargin">
       <number>20</number>
      </property>
      <property name="spacing">
       <number>12</number>
      </property>

      <item>
       <layout class="QHBoxLayout" name="layoutCabecalhoResultados">
        <item>
         <widget class="QLabel" name="labelResultados">
          <property name="text">
           <string>Resultados encontrados</string>
          </property>
         </widget>
        </item>

        <item>
         <spacer name="spacerResultados">
          <property name="orientation">
           <enum>Qt::Horizontal</enum>
          </property>

          <property name="sizeHint" stdset="0">
           <size>
            <width>40</width>
            <height>20</height>
           </size>
          </property>
         </spacer>
        </item>

        <item>
         <widget class="QLabel" name="labelQuantidadeResultados">
          <property name="text">
           <string>0 produto(s)</string>
          </property>
         </widget>
        </item>
       </layout>
      </item>

      <item>
       <widget class="QTableWidget" name="tableResultados">
        <property name="minimumSize">
         <size>
          <width>0</width>
          <height>300</height>
         </size>
        </property>

        <property name="alternatingRowColors">
         <bool>true</bool>
        </property>

        <property name="selectionMode">
         <enum>QAbstractItemView::SingleSelection</enum>
        </property>

        <property name="selectionBehavior">
         <enum>QAbstractItemView::SelectRows</enum>
        </property>

        <property name="editTriggers">
         <set>QAbstractItemView::NoEditTriggers</set>
        </property>

        <property name="showGrid">
         <bool>true</bool>
        </property>

        <property name="sortingEnabled">
         <bool>true</bool>
        </property>

        <property name="columnCount">
         <number>9</number>
        </property>

        <property name="rowCount">
         <number>0</number>
        </property>

        <column>
         <property name="text">
          <string>ID</string>
         </property>
        </column>

        <column>
         <property name="text">
          <string>Código</string>
         </property>
        </column>

        <column>
         <property name="text">
          <string>Nome</string>
         </property>
        </column>

        <column>
         <property name="text">
          <string>Descrição</string>
         </property>
        </column>

        <column>
         <property name="text">
          <string>Categoria</string>
         </property>
        </column>

        <column>
         <property name="text">
          <string>Quantidade</string>
         </property>
        </column>

        <column>
         <property name="text">
          <string>Localização</string>
         </property>
        </column>

        <column>
         <property name="text">
          <string>Estado</string>
         </property>
        </column>

        <column>
         <property name="text">
          <string>Ativo</string>
         </property>
        </column>
       </widget>
      </item>

      <item>
       <layout class="QHBoxLayout" name="layoutRodape">
        <item>
         <widget class="QLabel" name="labelDica">
          <property name="text">
           <string>Dica: deixe a pesquisa vazia para exibir todos os produtos.</string>
          </property>

          <property name="styleSheet">
           <string notr="true">
color: #64748B;
font-size: 12px;
font-weight: normal;
           </string>
          </property>
         </widget>
        </item>

        <item>
         <spacer name="spacerRodape">
          <property name="orientation">
           <enum>Qt::Horizontal</enum>
          </property>

          <property name="sizeHint" stdset="0">
           <size>
            <width>40</width>
            <height>20</height>
           </size>
          </property>
         </spacer>
        </item>

        <item>
         <widget class="QPushButton" name="btnFechar">
          <property name="cursor">
           <cursorShape>PointingHandCursor</cursorShape>
          </property>

          <property name="text">
           <string>Fechar</string>
          </property>
         </widget>
        </item>
       </layout>
      </item>
     </layout>
    </widget>
   </item>

  </layout>
 </widget>

 <resources/>
 <connections/>
</ui>
"""

arquivo = PASTA_TELAS / "pesquisa.ui"
arquivo.write_text(pesquisa_ui, encoding="utf-8")

print("Tela de pesquisa criada com sucesso!")
print(f"Arquivo: {arquivo}")
