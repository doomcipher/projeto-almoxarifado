from pathlib import Path

PROJETO = Path.home() / "Documents" / "projeto-almoxarifado"
PASTA_TELAS = PROJETO / "telas"

PASTA_TELAS.mkdir(parents=True, exist_ok=True)

cadastro_ui = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>TelaCadastro</class>

 <widget class="QDialog" name="TelaCadastro">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>820</width>
    <height>700</height>
   </rect>
  </property>

  <property name="minimumSize">
   <size>
    <width>760</width>
    <height>650</height>
   </size>
  </property>

  <property name="windowTitle">
   <string>Cadastro de Produto</string>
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

QFrame#formFrame {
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

QLineEdit,
QTextEdit,
QComboBox,
QSpinBox {
    background-color: #F8FAFC;
    color: #0F172A;
    border: 1px solid #CBD5E1;
    border-radius: 9px;
    padding: 9px;
    font-size: 14px;
}

QLineEdit:focus,
QTextEdit:focus,
QComboBox:focus,
QSpinBox:focus {
    background-color: white;
    border: 2px solid #2563EB;
}

QComboBox {
    min-height: 23px;
}

QSpinBox {
    min-height: 23px;
}

QRadioButton,
QCheckBox {
    color: #334155;
    font-size: 14px;
    spacing: 8px;
}

QPushButton {
    min-height: 45px;
    border-radius: 10px;
    padding-left: 20px;
    padding-right: 20px;
    font-size: 14px;
    font-weight: 700;
}

QPushButton#btnSalvar {
    background-color: #2563EB;
    color: white;
    border: none;
}

QPushButton#btnSalvar:hover {
    background-color: #1D4ED8;
}

QPushButton#btnSalvar:pressed {
    background-color: #1E40AF;
}

QPushButton#btnLimpar {
    background-color: #E2E8F0;
    color: #334155;
    border: none;
}

QPushButton#btnLimpar:hover {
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
         <string>CADASTRO DE PRODUTO</string>
        </property>
        <property name="alignment">
         <set>Qt::AlignCenter</set>
        </property>
       </widget>
      </item>

      <item>
       <widget class="QLabel" name="labelSubtitulo">
        <property name="text">
         <string>Preencha as informações do material armazenado</string>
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
    <widget class="QFrame" name="formFrame">
     <layout class="QVBoxLayout" name="layoutFormulario">
      <property name="leftMargin">
       <number>28</number>
      </property>
      <property name="topMargin">
       <number>24</number>
      </property>
      <property name="rightMargin">
       <number>28</number>
      </property>
      <property name="bottomMargin">
       <number>24</number>
      </property>
      <property name="spacing">
       <number>16</number>
      </property>

      <item>
       <layout class="QGridLayout" name="gridCampos">
        <property name="horizontalSpacing">
         <number>18</number>
        </property>
        <property name="verticalSpacing">
         <number>14</number>
        </property>

        <item row="0" column="0">
         <widget class="QLabel" name="labelCodigo">
          <property name="text">
           <string>Código *</string>
          </property>
         </widget>
        </item>

        <item row="0" column="1">
         <widget class="QLineEdit" name="lineCodigo">
          <property name="placeholderText">
           <string>Ex.: P001</string>
          </property>
          <property name="clearButtonEnabled">
           <bool>true</bool>
          </property>
         </widget>
        </item>

        <item row="0" column="2">
         <widget class="QLabel" name="labelQuantidade">
          <property name="text">
           <string>Quantidade *</string>
          </property>
         </widget>
        </item>

        <item row="0" column="3">
         <widget class="QSpinBox" name="spinQuantidade">
          <property name="minimum">
           <number>0</number>
          </property>
          <property name="maximum">
           <number>999999</number>
          </property>
         </widget>
        </item>

        <item row="1" column="0">
         <widget class="QLabel" name="labelNome">
          <property name="text">
           <string>Nome *</string>
          </property>
         </widget>
        </item>

        <item row="1" column="1" colspan="3">
         <widget class="QLineEdit" name="lineNome">
          <property name="placeholderText">
           <string>Nome do produto ou material</string>
          </property>
          <property name="clearButtonEnabled">
           <bool>true</bool>
          </property>
         </widget>
        </item>

        <item row="2" column="0">
         <widget class="QLabel" name="labelCategoria">
          <property name="text">
           <string>Categoria</string>
          </property>
         </widget>
        </item>

        <item row="2" column="1">
         <widget class="QComboBox" name="comboCategoria">
          <item>
           <property name="text">
            <string>Selecione uma categoria</string>
           </property>
          </item>
          <item>
           <property name="text">
            <string>Informática</string>
           </property>
          </item>
          <item>
           <property name="text">
            <string>Material de escritório</string>
           </property>
          </item>
          <item>
           <property name="text">
            <string>Material de limpeza</string>
           </property>
          </item>
          <item>
           <property name="text">
            <string>Ferramentas</string>
           </property>
          </item>
          <item>
           <property name="text">
            <string>Eletrônicos</string>
           </property>
          </item>
          <item>
           <property name="text">
            <string>Outros</string>
           </property>
          </item>
         </widget>
        </item>

        <item row="2" column="2">
         <widget class="QLabel" name="labelLocalizacao">
          <property name="text">
           <string>Localização</string>
          </property>
         </widget>
        </item>

        <item row="2" column="3">
         <widget class="QLineEdit" name="lineLocalizacao">
          <property name="placeholderText">
           <string>Ex.: Prateleira A</string>
          </property>
          <property name="clearButtonEnabled">
           <bool>true</bool>
          </property>
         </widget>
        </item>

        <item row="3" column="0">
         <widget class="QLabel" name="labelDescricao">
          <property name="text">
           <string>Descrição</string>
          </property>
         </widget>
        </item>

        <item row="3" column="1" colspan="3">
         <widget class="QTextEdit" name="textDescricao">
          <property name="minimumSize">
           <size>
            <width>0</width>
            <height>105</height>
           </size>
          </property>
          <property name="placeholderText">
           <string>Digite informações adicionais sobre o produto...</string>
          </property>
         </widget>
        </item>

        <item row="4" column="0">
         <widget class="QLabel" name="labelEstado">
          <property name="text">
           <string>Estado</string>
          </property>
         </widget>
        </item>

        <item row="4" column="1" colspan="3">
         <layout class="QHBoxLayout" name="layoutEstado">
          <property name="spacing">
           <number>24</number>
          </property>

          <item>
           <widget class="QRadioButton" name="radioNovo">
            <property name="text">
             <string>Novo</string>
            </property>
            <property name="checked">
             <bool>true</bool>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QRadioButton" name="radioUsado">
            <property name="text">
             <string>Usado</string>
            </property>
           </widget>
          </item>

          <item>
           <spacer name="spacerEstado">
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
         </layout>
        </item>

        <item row="5" column="0">
         <widget class="QLabel" name="labelSituacao">
          <property name="text">
           <string>Situação</string>
          </property>
         </widget>
        </item>

        <item row="5" column="1" colspan="3">
         <widget class="QCheckBox" name="checkAtivo">
          <property name="text">
           <string>Produto ativo no almoxarifado</string>
          </property>
          <property name="checked">
           <bool>true</bool>
          </property>
         </widget>
        </item>
       </layout>
      </item>

      <item>
       <widget class="QLabel" name="labelObrigatorio">
        <property name="text">
         <string>* Campos obrigatórios</string>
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
       <layout class="QHBoxLayout" name="layoutBotoes">
        <property name="spacing">
         <number>12</number>
        </property>

        <item>
         <spacer name="spacerBotoes">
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

        <item>
         <widget class="QPushButton" name="btnLimpar">
          <property name="cursor">
           <cursorShape>PointingHandCursor</cursorShape>
          </property>
          <property name="text">
           <string>Limpar campos</string>
          </property>
         </widget>
        </item>

        <item>
         <widget class="QPushButton" name="btnSalvar">
          <property name="cursor">
           <cursorShape>PointingHandCursor</cursorShape>
          </property>
          <property name="text">
           <string>Salvar produto</string>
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

arquivo = PASTA_TELAS / "cadastro.ui"
arquivo.write_text(cadastro_ui, encoding="utf-8")

print("Tela de cadastro criada com sucesso!")
print(f"Arquivo: {arquivo}")
