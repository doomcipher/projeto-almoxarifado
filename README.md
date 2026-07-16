# Sistema de Almoxarifado

Projeto final da disciplina **Programação com Acesso a Banco de Dados**.

O programa foi desenvolvido em Python com interface gráfica criada no Qt Designer. Ele permite cadastrar produtos de um almoxarifado, salvar os dados em um banco SQLite e pesquisar os produtos cadastrados.

---

## 1. Funcionalidades do sistema

O sistema possui quatro telas principais:

### Menu

Tela inicial com os seguintes botões:

* Cadastro;
* Pesquisa;
* Sobre;
* Sair.

### Cadastro

Permite cadastrar um produto informando:

* Código;
* Nome;
* Descrição;
* Categoria;
* Quantidade;
* Localização;
* Estado do produto;
* Situação ativa ou inativa.

Após o cadastro:

* Os dados são salvos no banco;
* Uma mensagem de sucesso é exibida;
* Os campos são limpos automaticamente.

### Pesquisa

Permite pesquisar produtos por:

* Nome;
* Código;
* Categoria;
* Localização;
* Todos os campos ao mesmo tempo.

Os resultados são exibidos em uma tabela.

Quando o campo de pesquisa estiver vazio, todos os produtos cadastrados serão exibidos.

### Sobre

Apresenta:

* Nome do projeto;
* Descrição do sistema;
* Informações dos integrantes;
* Fotos;
* Turma;
* E-mails;
* Redes sociais ou outros links.

---

## 2. Tecnologias utilizadas

* Python 3;
* PyQt5;
* Qt Designer;
* SQLite;
* Git;
* GitHub.

O SQLite já faz parte do Python, portanto não é necessário instalar um servidor de banco de dados.

---

## 3. Estrutura do projeto

```text
projeto-almoxarifado/
├── main.py
├── banco.py
├── README.md
├── .gitignore
│
├── telas/
│   ├── menu.ui
│   ├── cadastro.ui
│   ├── pesquisa.ui
│   └── sobre.ui
│
├── imagens/
│   ├── cadastro.svg
│   ├── pesquisa.svg
│   ├── sobre.svg
│   └── sair.svg
│
├── ferramentas/
│   ├── criar_menu.py
│   ├── criar_cadastro.py
│   ├── criar_pesquisa.py
│   └── criar_sobre.py
│
└── prints/
```

### Arquivos principais

#### `main.py`

É o arquivo principal do programa.

Ele:

* Abre o menu;
* Abre as demais telas;
* Captura os dados do cadastro;
* Exibe mensagens;
* Executa pesquisas;
* Preenche a tabela de resultados;
* Fecha o programa.

#### `banco.py`

Responsável pelo banco de dados.

Ele:

* Cria o arquivo `almoxarifado.db`;
* Cria a tabela `dados`;
* Cadastra produtos;
* Pesquisa produtos;
* Lista os produtos cadastrados.

#### Pasta `telas`

Contém os arquivos `.ui` criados no Qt Designer.

Esses arquivos controlam a aparência das telas.

#### Pasta `imagens`

Contém os ícones e as fotos utilizadas no sistema.

#### Pasta `ferramentas`

Contém os scripts que foram usados para gerar as primeiras versões das telas.

**Atenção:** esses scripts não são necessários para executar o sistema.

#### Pasta `prints`

Deve guardar as capturas de tela usadas no documento da Parte 1 do trabalho.

---

## 4. Como baixar o projeto

Abra o terminal e execute:

```bash
git clone URL_DO_REPOSITORIO
```

Depois entre na pasta:

```bash
cd projeto-almoxarifado
```

Exemplo:

```bash
git clone https://github.com/USUARIO/projeto-almoxarifado.git
cd projeto-almoxarifado
```

---

## 5. Instalação no Ubuntu ou Linux Mint

Atualize a lista de pacotes:

```bash
sudo apt update
```

Instale o Python, o PyQt5 e o Qt Designer:

```bash
sudo apt install python3 python3-pyqt5 qttools5-dev-tools pyqt5-dev-tools
```

Confira se o Python está instalado:

```bash
python3 --version
```

Confira se o PyQt5 está funcionando:

```bash
python3 -c "import PyQt5; print('PyQt5 funcionando')"
```

O resultado esperado é:

```text
PyQt5 funcionando
```

---

## 6. Como executar o programa

Entre na pasta do projeto:

```bash
cd ~/Documents/projeto-almoxarifado
```

Ou entre na pasta onde o repositório foi clonado.

Execute:

```bash
python3 main.py
```

Na primeira execução, o programa criará automaticamente o arquivo:

```text
almoxarifado.db
```

Também será criada automaticamente a tabela:

```text
dados
```

Não é necessário criar o banco manualmente.

---

## 7. Como testar o sistema

### Teste do cadastro

Abra a tela de cadastro e use, por exemplo:

```text
Código: P001
Nome: Mouse sem fio
Categoria: Informática
Quantidade: 10
Localização: Prateleira A
Descrição: Mouse destinado ao laboratório
Estado: Novo
Produto ativo: marcado
```

Clique em:

```text
Salvar produto
```

O sistema deve:

1. Exibir uma mensagem de sucesso;
2. Salvar o produto no banco;
3. Limpar os campos automaticamente.

### Teste de código repetido

Tente cadastrar novamente um produto com o código:

```text
P001
```

O sistema deverá informar que esse código já está cadastrado.

Cada produto deve possuir um código diferente.

### Teste da pesquisa

Abra a tela de pesquisa.

Pesquise por:

```text
P001
```

O produto cadastrado deverá aparecer na tabela.

Também é possível pesquisar por:

```text
Mouse
```

ou:

```text
Informática
```

Para mostrar todos os produtos:

1. Deixe o campo de pesquisa vazio;
2. Selecione `Todos os campos`;
3. Clique em `Pesquisar`.

---

## 8. Como abrir as telas no Qt Designer

Para editar o menu:

```bash
designer telas/menu.ui
```

Para editar o cadastro:

```bash
designer telas/cadastro.ui
```

Para editar a pesquisa:

```bash
designer telas/pesquisa.ui
```

Para editar a tela Sobre:

```bash
designer telas/sobre.ui
```

Caso o comando `designer` não funcione, use:

```bash
/usr/lib/qt5/bin/designer telas/menu.ui
```

Troque `menu.ui` pelo nome da tela desejada.

---

## 9. Como visualizar uma tela no Designer

Depois de abrir um arquivo `.ui`, pressione:

```text
Ctrl + R
```

Isso abre uma prévia da tela.

A prévia permite verificar:

* Cores;
* Tamanho dos componentes;
* Textos;
* Ícones;
* Alinhamento;
* Organização do layout.

Feche a prévia para continuar editando.

---

## 10. Como personalizar as telas

Os arquivos que devem ser personalizados estão dentro de:

```text
telas/
```

É possível alterar:

* Cores;
* Fontes;
* Textos;
* Tamanhos;
* Ícones;
* Fotos;
* Informações dos integrantes;
* Nome da turma;
* Descrição do projeto.

### Cuidado com os nomes dos componentes

O código Python utiliza o `objectName` dos componentes para encontrar os botões e campos.

Não altere os seguintes nomes.

### Menu

```text
btnCadastro
btnPesquisa
btnSobre
btnSair
```

### Cadastro

```text
lineCodigo
lineNome
textDescricao
comboCategoria
spinQuantidade
lineLocalizacao
radioNovo
radioUsado
checkAtivo
btnSalvar
btnLimpar
btnFechar
```

### Pesquisa

```text
comboFiltro
linePesquisa
btnPesquisar
btnLimparPesquisa
tableResultados
labelQuantidadeResultados
btnFechar
```

### Sobre

```text
foto1
foto2
foto3
foto4
nome1
nome2
nome3
nome4
turma1
turma2
turma3
turma4
email1
email2
email3
email4
link1
link2
link3
link4
btnFechar
```

Os textos visíveis podem ser alterados normalmente.

O que não deve ser alterado é a propriedade:

```text
objectName
```

Por exemplo, o texto do botão pode mudar de:

```text
Salvar produto
```

para:

```text
Cadastrar
```

Mas seu `objectName` deve continuar sendo:

```text
btnSalvar
```

---

## 11. Aviso importante sobre a pasta `ferramentas`

Os arquivos da pasta `ferramentas` foram usados para gerar as primeiras versões das telas:

```text
criar_menu.py
criar_cadastro.py
criar_pesquisa.py
criar_sobre.py
```

**Não execute esses arquivos depois de personalizar as telas.**

Executá-los novamente poderá substituir os arquivos `.ui` e apagar as alterações feitas no Qt Designer.

Para trabalhar normalmente, edite diretamente:

```text
telas/menu.ui
telas/cadastro.ui
telas/pesquisa.ui
telas/sobre.ui
```

Os geradores devem ser mantidos apenas como cópia de segurança ou referência.

---

## 12. Como colocar as fotos dos integrantes

Coloque as fotos dentro da pasta:

```text
imagens/
```

Exemplo:

```text
imagens/integrante1.png
imagens/integrante2.png
imagens/integrante3.png
imagens/integrante4.png
```

Depois abra:

```bash
designer telas/sobre.ui
```

No Qt Designer:

1. Selecione o espaço da foto;
2. Procure a propriedade `pixmap`;
3. Escolha a imagem;
4. Confirme que `scaledContents` está ativado;
5. Salve o arquivo.

Use imagens em formato:

* PNG;
* JPG;
* JPEG.

É recomendável usar fotos quadradas para evitar deformação.

---

## 13. Como alterar os dados dos integrantes

Abra:

```bash
designer telas/sobre.ui
```

Selecione os textos e altere a propriedade `text`.

Substitua:

```text
Nome do integrante 1
```

pelo nome real.

Também altere:

```text
Turma: Informática
E-mail: integrante1@email.com
Rede social: @integrante1
```

Repita o processo para os quatro integrantes.

---

## 14. Funcionamento do banco de dados

A tabela principal se chama:

```text
dados
```

Ela possui os seguintes campos:

| Campo         | Função                   |
| ------------- | ------------------------ |
| `id`          | Identificador automático |
| `codigo`      | Código único do produto  |
| `nome`        | Nome do produto          |
| `descricao`   | Descrição adicional      |
| `categoria`   | Categoria do produto     |
| `quantidade`  | Quantidade armazenada    |
| `localizacao` | Local onde está guardado |
| `estado`      | Novo ou usado            |
| `ativo`       | Produto ativo ou inativo |

O campo `id` é preenchido automaticamente pelo banco.

O campo `codigo` não pode ser repetido.

---

## 15. Como apagar os dados de teste

Para começar com um banco completamente vazio, feche o programa e execute:

```bash
rm -f almoxarifado.db
```

Depois execute novamente:

```bash
python3 main.py
```

O programa criará um banco novo e vazio.

**Atenção:** esse comando apaga todos os produtos cadastrados.

Não execute se existirem dados que precisam ser preservados.

---

## 16. Como verificar erros antes de enviar alterações

Execute:

```bash
python3 -m py_compile main.py banco.py
```

Se não aparecer nenhuma mensagem, não existem erros básicos de sintaxe.

Depois execute o programa:

```bash
python3 main.py
```

Teste:

* Abertura do menu;
* Cadastro;
* Limpeza dos campos;
* Pesquisa;
* Tela Sobre;
* Botões Fechar;
* Botão Sair.

---

## 17. Como enviar alterações para o GitHub

Antes de começar a trabalhar, atualize o projeto:

```bash
git pull origin main
```

Depois de realizar e testar as alterações:

```bash
git status
```

Adicione os arquivos:

```bash
git add .
```

Crie um commit explicando o que foi alterado:

```bash
git commit -m "personaliza telas do sistema"
```

Envie:

```bash
git push origin main
```

### Exemplos de mensagens de commit

```bash
git commit -m "atualiza informações dos integrantes"
```

```bash
git commit -m "adiciona fotos na tela sobre"
```

```bash
git commit -m "melhora visual da tela de cadastro"
```

```bash
git commit -m "corrige alinhamento dos botões"
```

Evite mensagens genéricas como:

```text
alterações
coisas
teste
pronto
```

---

## 18. Cuidados ao trabalhar em grupo

Antes de editar:

```bash
git pull origin main
```

Depois de terminar:

```bash
git add .
git commit -m "descrição da alteração"
git push origin main
```

Não é recomendado que duas pessoas editem o mesmo arquivo `.ui` ao mesmo tempo.

Uma divisão possível:

* Pessoa 1: `menu.ui`;
* Pessoa 2: `cadastro.ui`;
* Pessoa 3: `pesquisa.ui`;
* Pessoa 4: `sobre.ui` e documento.

Depois, uma pessoa deve testar o sistema completo.

---

## 19. Arquivos que não devem ser enviados

O `.gitignore` está configurado para ignorar:

* Banco local;
* Cache do Python;
* Ambientes virtuais;
* Arquivos temporários;
* Configurações pessoais do editor.

Normalmente, estes arquivos não aparecem no Git:

```text
almoxarifado.db
__pycache__/
*.pyc
.venv/
.env
.vscode/
```

O banco será criado automaticamente em cada computador.

---

## 20. Possíveis problemas

### Erro: `designer: command not found`

Instale:

```bash
sudo apt install qttools5-dev-tools
```

Ou abra com:

```bash
/usr/lib/qt5/bin/designer
```

### Erro: `No module named PyQt5`

Instale:

```bash
sudo apt install python3-pyqt5
```

Teste:

```bash
python3 -c "import PyQt5"
```

### A tela não abre

Confira se os arquivos existem:

```bash
ls telas
```

O resultado deve incluir:

```text
menu.ui
cadastro.ui
pesquisa.ui
sobre.ui
```

### O botão parou de funcionar depois da personalização

Provavelmente o `objectName` do botão foi alterado.

Abra a tela no Designer e restaure o nome correto.

### O ícone não aparece

Confira se a imagem está dentro da pasta:

```text
imagens/
```

Também confira se o caminho da imagem no Qt Designer está correto.

### O programa informa que o código já existe

Cada produto precisa de um código único.

Use outro código, por exemplo:

```text
P002
P003
P004
```

### O banco ficou com dados errados durante os testes

Feche o programa e apague o banco:

```bash
rm -f almoxarifado.db
```

Depois execute:

```bash
python3 main.py
```

---

## 21. Checklist antes da apresentação

Verifique se:

* [ ] O menu abre corretamente;
* [ ] Os quatro botões possuem imagens;
* [ ] O botão Cadastro abre a tela correta;
* [ ] O cadastro salva no banco;
* [ ] A mensagem de sucesso aparece;
* [ ] Os campos são limpos após salvar;
* [ ] Códigos repetidos são bloqueados;
* [ ] A pesquisa encontra os produtos;
* [ ] A tabela exibe os resultados;
* [ ] A tela Sobre possui os quatro integrantes;
* [ ] As fotos estão aparecendo;
* [ ] Os e-mails e links estão corretos;
* [ ] O botão Fechar funciona nas telas;
* [ ] O botão Sair fecha o programa;
* [ ] Os quatro prints foram salvos;
* [ ] O documento da Parte 1 foi exportado em PDF;
* [ ] O programa foi testado no computador da apresentação.

---

## 22. Ordem recomendada para a apresentação

1. Abrir o programa;
2. Mostrar a tela de Menu;
3. Abrir o Cadastro;
4. Cadastrar um produto;
5. Mostrar a mensagem de sucesso;
6. Mostrar que os campos foram limpos;
7. Abrir a Pesquisa;
8. Pesquisar o produto cadastrado;
9. Mostrar o resultado na tabela;
10. Abrir a tela Sobre;
11. Mostrar os integrantes;
12. Voltar ao menu;
13. Fechar o programa.

---

## 23. Estado atual do projeto

A base do sistema já possui:

* Interface gráfica;
* Quatro telas;
* Banco SQLite;
* Tabela `dados`;
* Cadastro funcional;
* Pesquisa funcional;
* Validação de campos;
* Bloqueio de códigos repetidos;
* Limpeza automática;
* Mensagens de sucesso e erro;
* Navegação entre as telas.

As próximas alterações devem ser principalmente:

* Personalizar os dados dos integrantes;
* Adicionar as fotos;
* Ajustar textos;
* Melhorar detalhes visuais;
* Tirar os prints;
* Produzir o documento final;
* Testar a apresentação.
