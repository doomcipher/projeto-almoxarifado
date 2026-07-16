from pathlib import Path

PROJETO = Path.home() / "Documents" / "projeto-almoxarifado"
PASTA_TELAS = PROJETO / "telas"

PASTA_TELAS.mkdir(parents=True, exist_ok=True)

sobre_ui = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>TelaSobre</class>

 <widget class="QDialog" name="TelaSobre">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>950</width>
    <height>750</height>
   </rect>
  </property>

  <property name="minimumSize">
   <size>
    <width>850</width>
    <height>680</height>
   </size>
  </property>

  <property name="windowTitle">
   <string>Sobre o Sistema</string>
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

QFrame#integrante1Frame,
QFrame#integrante2Frame,
QFrame#integrante3Frame,
QFrame#integrante4Frame {
    background-color: white;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
}

QFrame#projetoFrame {
    background-color: white;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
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

QLabel#labelSecao {
    color: #0F172A;
    font-size: 18px;
    font-weight: 700;
}

QLabel#foto1,
QLabel#foto2,
QLabel#foto3,
QLabel#foto4 {
    background-color: #E2E8F0;
    color: #64748B;
    border: 2px dashed #94A3B8;
    border-radius: 45px;
    font-size: 13px;
    font-weight: 700;
}

QLabel#nome1,
QLabel#nome2,
QLabel#nome3,
QLabel#nome4 {
    color: #0F172A;
    font-size: 16px;
    font-weight: 700;
}

QLabel {
    color: #475569;
    font-size: 13px;
}

QLabel#labelNomeProjeto {
    color: #2563EB;
    font-size: 19px;
    font-weight: 700;
}

QPushButton#btnFechar {
    background-color: #DC2626;
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 45px;
    padding-left: 28px;
    padding-right: 28px;
    font-size: 14px;
    font-weight: 700;
}

QPushButton#btnFechar:hover {
    background-color: #B91C1C;
}

QPushButton#btnFechar:pressed {
    background-color: #991B1B;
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
    <number>18</number>
   </property>

   <item>
    <widget class="QFrame" name="headerFrame">
     <property name="minimumSize">
      <size>
       <width>0</width>
       <height>110</height>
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
         <string>SOBRE O PROJETO</string>
        </property>
        <property name="alignment">
         <set>Qt::AlignCenter</set>
        </property>
       </widget>
      </item>

      <item>
       <widget class="QLabel" name="labelSubtitulo">
        <property name="text">
         <string>Conheça o sistema e os integrantes responsáveis pelo desenvolvimento</string>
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
    <widget class="QFrame" name="projetoFrame">
     <layout class="QVBoxLayout" name="layoutProjeto">
      <property name="leftMargin">
       <number>24</number>
      </property>
      <property name="topMargin">
       <number>16</number>
      </property>
      <property name="rightMargin">
       <number>24</number>
      </property>
      <property name="bottomMargin">
       <number>16</number>
      </property>
      <property name="spacing">
       <number>6</number>
      </property>

      <item>
       <widget class="QLabel" name="labelNomeProjeto">
        <property name="text">
         <string>Sistema de Almoxarifado</string>
        </property>
        <property name="alignment">
         <set>Qt::AlignCenter</set>
        </property>
       </widget>
      </item>

      <item>
       <widget class="QLabel" name="labelDescricaoProjeto">
        <property name="text">
         <string>Sistema desenvolvido para cadastrar, organizar e pesquisar produtos e materiais armazenados em um almoxarifado.</string>
        </property>
        <property name="wordWrap">
         <bool>true</bool>
        </property>
        <property name="alignment">
         <set>Qt::AlignCenter</set>
        </property>
       </widget>
      </item>

      <item>
       <widget class="QLabel" name="labelDisciplina">
        <property name="text">
         <string>Programação com Acesso a Banco de Dados — Projeto Final — 2026</string>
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
    <widget class="QLabel" name="labelSecao">
     <property name="text">
      <string>Integrantes do grupo</string>
     </property>
    </widget>
   </item>

   <item>
    <layout class="QGridLayout" name="gridIntegrantes">
     <property name="horizontalSpacing">
      <number>18</number>
     </property>
     <property name="verticalSpacing">
      <number>18</number>
     </property>

     <item row="0" column="0">
      <widget class="QFrame" name="integrante1Frame">
       <layout class="QHBoxLayout" name="layoutIntegrante1">
        <property name="leftMargin">
         <number>18</number>
        </property>
        <property name="topMargin">
         <number>16</number>
        </property>
        <property name="rightMargin">
         <number>18</number>
        </property>
        <property name="bottomMargin">
         <number>16</number>
        </property>
        <property name="spacing">
         <number>16</number>
        </property>

        <item>
         <widget class="QLabel" name="foto1">
          <property name="minimumSize">
           <size>
            <width>90</width>
            <height>90</height>
           </size>
          </property>
          <property name="maximumSize">
           <size>
            <width>90</width>
            <height>90</height>
           </size>
          </property>
          <property name="text">
           <string>FOTO</string>
          </property>
          <property name="alignment">
           <set>Qt::AlignCenter</set>
          </property>
          <property name="scaledContents">
           <bool>true</bool>
          </property>
         </widget>
        </item>

        <item>
         <layout class="QVBoxLayout" name="dadosIntegrante1">
          <item>
           <widget class="QLabel" name="nome1">
            <property name="text">
             <string>Nome do integrante 1</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="turma1">
            <property name="text">
             <string>Turma: Informática</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="email1">
            <property name="text">
             <string>E-mail: integrante1@email.com</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="link1">
            <property name="text">
             <string>Rede social: @integrante1</string>
            </property>
           </widget>
          </item>
         </layout>
        </item>
       </layout>
      </widget>
     </item>

     <item row="0" column="1">
      <widget class="QFrame" name="integrante2Frame">
       <layout class="QHBoxLayout" name="layoutIntegrante2">
        <property name="leftMargin">
         <number>18</number>
        </property>
        <property name="topMargin">
         <number>16</number>
        </property>
        <property name="rightMargin">
         <number>18</number>
        </property>
        <property name="bottomMargin">
         <number>16</number>
        </property>
        <property name="spacing">
         <number>16</number>
        </property>

        <item>
         <widget class="QLabel" name="foto2">
          <property name="minimumSize">
           <size>
            <width>90</width>
            <height>90</height>
           </size>
          </property>
          <property name="maximumSize">
           <size>
            <width>90</width>
            <height>90</height>
           </size>
          </property>
          <property name="text">
           <string>FOTO</string>
          </property>
          <property name="alignment">
           <set>Qt::AlignCenter</set>
          </property>
          <property name="scaledContents">
           <bool>true</bool>
          </property>
         </widget>
        </item>

        <item>
         <layout class="QVBoxLayout" name="dadosIntegrante2">
          <item>
           <widget class="QLabel" name="nome2">
            <property name="text">
             <string>Nome do integrante 2</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="turma2">
            <property name="text">
             <string>Turma: Informática</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="email2">
            <property name="text">
             <string>E-mail: integrante2@email.com</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="link2">
            <property name="text">
             <string>Rede social: @integrante2</string>
            </property>
           </widget>
          </item>
         </layout>
        </item>
       </layout>
      </widget>
     </item>

     <item row="1" column="0">
      <widget class="QFrame" name="integrante3Frame">
       <layout class="QHBoxLayout" name="layoutIntegrante3">
        <property name="leftMargin">
         <number>18</number>
        </property>
        <property name="topMargin">
         <number>16</number>
        </property>
        <property name="rightMargin">
         <number>18</number>
        </property>
        <property name="bottomMargin">
         <number>16</number>
        </property>
        <property name="spacing">
         <number>16</number>
        </property>

        <item>
         <widget class="QLabel" name="foto3">
          <property name="minimumSize">
           <size>
            <width>90</width>
            <height>90</height>
           </size>
          </property>
          <property name="maximumSize">
           <size>
            <width>90</width>
            <height>90</height>
           </size>
          </property>
          <property name="text">
           <string>FOTO</string>
          </property>
          <property name="alignment">
           <set>Qt::AlignCenter</set>
          </property>
          <property name="scaledContents">
           <bool>true</bool>
          </property>
         </widget>
        </item>

        <item>
         <layout class="QVBoxLayout" name="dadosIntegrante3">
          <item>
           <widget class="QLabel" name="nome3">
            <property name="text">
             <string>Nome do integrante 3</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="turma3">
            <property name="text">
             <string>Turma: Informática</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="email3">
            <property name="text">
             <string>E-mail: integrante3@email.com</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="link3">
            <property name="text">
             <string>Rede social: @integrante3</string>
            </property>
           </widget>
          </item>
         </layout>
        </item>
       </layout>
      </widget>
     </item>

     <item row="1" column="1">
      <widget class="QFrame" name="integrante4Frame">
       <layout class="QHBoxLayout" name="layoutIntegrante4">
        <property name="leftMargin">
         <number>18</number>
        </property>
        <property name="topMargin">
         <number>16</number>
        </property>
        <property name="rightMargin">
         <number>18</number>
        </property>
        <property name="bottomMargin">
         <number>16</number>
        </property>
        <property name="spacing">
         <number>16</number>
        </property>

        <item>
         <widget class="QLabel" name="foto4">
          <property name="minimumSize">
           <size>
            <width>90</width>
            <height>90</height>
           </size>
          </property>
          <property name="maximumSize">
           <size>
            <width>90</width>
            <height>90</height>
           </size>
          </property>
          <property name="text">
           <string>FOTO</string>
          </property>
          <property name="alignment">
           <set>Qt::AlignCenter</set>
          </property>
          <property name="scaledContents">
           <bool>true</bool>
          </property>
         </widget>
        </item>

        <item>
         <layout class="QVBoxLayout" name="dadosIntegrante4">
          <item>
           <widget class="QLabel" name="nome4">
            <property name="text">
             <string>Nome do integrante 4</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="turma4">
            <property name="text">
             <string>Turma: Informática</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="email4">
            <property name="text">
             <string>E-mail: integrante4@email.com</string>
            </property>
           </widget>
          </item>

          <item>
           <widget class="QLabel" name="link4">
            <property name="text">
             <string>Rede social: @integrante4</string>
            </property>
           </widget>
          </item>
         </layout>
        </item>
       </layout>
      </widget>
     </item>
    </layout>
   </item>

   <item>
    <layout class="QHBoxLayout" name="layoutRodape">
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

 <resources/>
 <connections/>
</ui>
"""

arquivo = PASTA_TELAS / "sobre.ui"
arquivo.write_text(sobre_ui, encoding="utf-8")

print("Tela Sobre criada com sucesso!")
print(f"Arquivo: {arquivo}")
