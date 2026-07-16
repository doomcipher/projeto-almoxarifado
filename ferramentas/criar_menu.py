from pathlib import Path

PROJETO = Path.home() / "Documents" / "projeto-almoxarifado"
PASTA_TELAS = PROJETO / "telas"
PASTA_IMAGENS = PROJETO / "imagens"

PASTA_TELAS.mkdir(parents=True, exist_ok=True)
PASTA_IMAGENS.mkdir(parents=True, exist_ok=True)


icones = {
    "cadastro.svg": """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
    <circle cx="25" cy="20" r="10" fill="#2563EB"/>
    <path d="M8 52c1-12 7-18 17-18s16 6 17 18" fill="#93C5FD"/>
    <circle cx="47" cy="43" r="13" fill="#2563EB"/>
    <path d="M47 36v14M40 43h14" stroke="white" stroke-width="4"
          stroke-linecap="round"/>
</svg>
""",
    "pesquisa.svg": """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
    <circle cx="27" cy="27" r="17" fill="#D1FAE5"
            stroke="#059669" stroke-width="5"/>
    <path d="M40 40l15 15" stroke="#059669" stroke-width="7"
          stroke-linecap="round"/>
</svg>
""",
    "sobre.svg": """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
    <circle cx="32" cy="32" r="27" fill="#FEF3C7"
            stroke="#D97706" stroke-width="4"/>
    <circle cx="32" cy="20" r="4" fill="#D97706"/>
    <path d="M32 29v19" stroke="#D97706" stroke-width="6"
          stroke-linecap="round"/>
</svg>
""",
    "sair.svg": """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
    <path d="M10 8h27v48H10z" fill="#FEE2E2"
          stroke="#DC2626" stroke-width="4"/>
    <path d="M31 32h25M47 23l9 9-9 9" fill="none"
          stroke="#DC2626" stroke-width="5"
          stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="29" cy="32" r="2.5" fill="#DC2626"/>
</svg>
""",
}


for nome, conteudo in icones.items():
    caminho = PASTA_IMAGENS / nome
    caminho.write_text(conteudo.strip(), encoding="utf-8")


menu_ui = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>MainWindow</class>

 <widget class="QMainWindow" name="MainWindow">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>850</width>
    <height>620</height>
   </rect>
  </property>

  <property name="minimumSize">
   <size>
    <width>760</width>
    <height>560</height>
   </size>
  </property>

  <property name="windowTitle">
   <string>Sistema de Almoxarifado</string>
  </property>

  <property name="styleSheet">
   <string notr="true">
QMainWindow {
    background-color: #F1F5F9;
}

QFrame#headerFrame {
    background-color: #0F172A;
    border-radius: 18px;
}

QLabel#labelTitulo {
    color: white;
    font-size: 28px;
    font-weight: 700;
}

QLabel#labelSubtitulo {
    color: #CBD5E1;
    font-size: 14px;
}

QLabel#labelRodape {
    color: #64748B;
    font-size: 12px;
}

QToolButton {
    background-color: white;
    color: #0F172A;
    border: 2px solid #E2E8F0;
    border-radius: 18px;
    padding: 18px;
    font-size: 17px;
    font-weight: 600;
}

QToolButton:hover {
    background-color: #F8FAFC;
    border: 2px solid #2563EB;
}

QToolButton:pressed {
    background-color: #DBEAFE;
    border: 2px solid #1D4ED8;
}

QToolButton#btnCadastro {
    border-bottom: 5px solid #2563EB;
}

QToolButton#btnPesquisa {
    border-bottom: 5px solid #059669;
}

QToolButton#btnSobre {
    border-bottom: 5px solid #D97706;
}

QToolButton#btnSair {
    border-bottom: 5px solid #DC2626;
}

QToolButton#btnSair:hover {
    background-color: #FEF2F2;
    border: 2px solid #DC2626;
    border-bottom: 5px solid #DC2626;
}
   </string>
  </property>

  <widget class="QWidget" name="centralwidget">
   <layout class="QVBoxLayout" name="layoutPrincipal">

    <property name="leftMargin">
     <number>36</number>
    </property>
    <property name="topMargin">
     <number>30</number>
    </property>
    <property name="rightMargin">
     <number>36</number>
    </property>
    <property name="bottomMargin">
     <number>22</number>
    </property>
    <property name="spacing">
     <number>24</number>
    </property>

    <item>
     <widget class="QFrame" name="headerFrame">
      <property name="minimumSize">
       <size>
        <width>0</width>
        <height>125</height>
       </size>
      </property>

      <layout class="QVBoxLayout" name="layoutCabecalho">
       <property name="leftMargin">
        <number>30</number>
       </property>
       <property name="topMargin">
        <number>20</number>
       </property>
       <property name="rightMargin">
        <number>30</number>
       </property>
       <property name="bottomMargin">
        <number>20</number>
       </property>

       <item>
        <widget class="QLabel" name="labelTitulo">
         <property name="text">
          <string>SISTEMA DE ALMOXARIFADO</string>
         </property>
         <property name="alignment">
          <set>Qt::AlignCenter</set>
         </property>
        </widget>
       </item>

       <item>
        <widget class="QLabel" name="labelSubtitulo">
         <property name="text">
          <string>Controle e organização de produtos e materiais</string>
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
     <layout class="QGridLayout" name="gridBotoes">
      <property name="horizontalSpacing">
       <number>24</number>
      </property>
      <property name="verticalSpacing">
       <number>24</number>
      </property>

      <item row="0" column="0">
       <widget class="QToolButton" name="btnCadastro">
        <property name="minimumSize">
         <size>
          <width>280</width>
          <height>165</height>
         </size>
        </property>
        <property name="cursor">
         <cursorShape>PointingHandCursor</cursorShape>
        </property>
        <property name="text">
         <string>Cadastro</string>
        </property>
        <property name="icon">
         <iconset>
          <normaloff>../imagens/cadastro.svg</normaloff>
         </iconset>
        </property>
        <property name="iconSize">
         <size>
          <width>70</width>
          <height>70</height>
         </size>
        </property>
        <property name="toolButtonStyle">
         <enum>Qt::ToolButtonTextUnderIcon</enum>
        </property>
       </widget>
      </item>

      <item row="0" column="1">
       <widget class="QToolButton" name="btnPesquisa">
        <property name="minimumSize">
         <size>
          <width>280</width>
          <height>165</height>
         </size>
        </property>
        <property name="cursor">
         <cursorShape>PointingHandCursor</cursorShape>
        </property>
        <property name="text">
         <string>Pesquisa</string>
        </property>
        <property name="icon">
         <iconset>
          <normaloff>../imagens/pesquisa.svg</normaloff>
         </iconset>
        </property>
        <property name="iconSize">
         <size>
          <width>70</width>
          <height>70</height>
         </size>
        </property>
        <property name="toolButtonStyle">
         <enum>Qt::ToolButtonTextUnderIcon</enum>
        </property>
       </widget>
      </item>

      <item row="1" column="0">
       <widget class="QToolButton" name="btnSobre">
        <property name="minimumSize">
         <size>
          <width>280</width>
          <height>165</height>
         </size>
        </property>
        <property name="cursor">
         <cursorShape>PointingHandCursor</cursorShape>
        </property>
        <property name="text">
         <string>Sobre</string>
        </property>
        <property name="icon">
         <iconset>
          <normaloff>../imagens/sobre.svg</normaloff>
         </iconset>
        </property>
        <property name="iconSize">
         <size>
          <width>70</width>
          <height>70</height>
         </size>
        </property>
        <property name="toolButtonStyle">
         <enum>Qt::ToolButtonTextUnderIcon</enum>
        </property>
       </widget>
      </item>

      <item row="1" column="1">
       <widget class="QToolButton" name="btnSair">
        <property name="minimumSize">
         <size>
          <width>280</width>
          <height>165</height>
         </size>
        </property>
        <property name="cursor">
         <cursorShape>PointingHandCursor</cursorShape>
        </property>
        <property name="text">
         <string>Sair</string>
        </property>
        <property name="icon">
         <iconset>
          <normaloff>../imagens/sair.svg</normaloff>
         </iconset>
        </property>
        <property name="iconSize">
         <size>
          <width>70</width>
          <height>70</height>
         </size>
        </property>
        <property name="toolButtonStyle">
         <enum>Qt::ToolButtonTextUnderIcon</enum>
        </property>
       </widget>
      </item>
     </layout>
    </item>

    <item>
     <widget class="QLabel" name="labelRodape">
      <property name="text">
       <string>Projeto Final — Programação com Acesso a Banco de Dados</string>
      </property>
      <property name="alignment">
       <set>Qt::AlignCenter</set>
      </property>
     </widget>
    </item>

   </layout>
  </widget>

  <widget class="QStatusBar" name="statusbar"/>
 </widget>

 <resources/>
 <connections/>
</ui>
"""


arquivo_menu = PASTA_TELAS / "menu.ui"
arquivo_menu.write_text(menu_ui, encoding="utf-8")

print("Menu criado com sucesso!")
print(f"Arquivo: {arquivo_menu}")
print(f"Ícones: {PASTA_IMAGENS}")
