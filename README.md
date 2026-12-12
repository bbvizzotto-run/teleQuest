# teleQuest

A pixel art quest game at the Campus Alegrete of Universidade Federal do Pampa.

Telecom Quest é um jogo de exploração em estilo 16 bits para apresentar o Campus Alegrete da UNIPAMPA aos calouros, com foco no curso de Engenharia de Telecomunicações.

## Versão atual

**v155** — A nova faixa de pedestres leva ao Café. A via passa ao norte do estacionamento do A2 e segue para noroeste até as proximidades do RU. A cerca fecha a lateral leste e a guarita nordeste permanece fechada.

## Como jogar

1. Baixe ou clone este repositório.
2. Abra `index.html` em um navegador moderno.
3. Inicie uma partida ou continue o progresso salvo no mesmo navegador.

O jogo é autocontido: HTML, CSS, JavaScript, imagens e sons estão reunidos em `index.html`. Não exige instalação de dependências nem compilação. O jogo pode ser executado offline; links para páginas institucionais exigem conexão.

Opcionalmente, para executar por um servidor local, na pasta do projeto use:

```bash
python3 -m http.server 8000
```

Depois, abra <http://localhost:8000>.

## Controles

| Ação | Computador | Celular/tablet |
| --- | --- | --- |
| Andar | Setas ou WASD | Direcional na tela |
| Interagir / confirmar | Espaço ou Enter | Botão A |
| Fechar diálogo | Esc | Opção de fechar/sair na tela |

As instruções específicas de cada desafio aparecem durante o jogo. As zonas de passagem próximas às portas e escadas conectam os ambientes.

## Conteúdo

- Exploração do campus, incluindo A1 Acadêmico e Administrativo, A2/DTIC, A3 e Restaurante Universitário.
- Personagens, informações sobre laboratórios e espaços do campus e desafios temáticos de Telecomunicações.
- Galeria dos Campeões com egressos do curso.
- Controles por teclado e toque, música e efeitos sonoros com opção de silenciar.
- Progresso salvo no armazenamento local do navegador (`localStorage`). O progresso fica vinculado ao navegador e à origem usada para abrir o jogo.

## Arquivos

- `index.html`: código-fonte e jogo completo, baseado em `Telecom_Quest_v155.html`.
- `README.md`: apresentação e instruções de execução.

As próximas alterações podem ser feitas diretamente em `index.html`. Este repositório contém a versão consolidada atual, sem as cópias históricas numeradas e arquivos temporários de desenvolvimento.

