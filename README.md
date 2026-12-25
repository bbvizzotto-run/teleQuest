# Telecom Quest

[![DOI do Telecom Quest 1.0.0](https://zenodo.org/badge/DOI/10.5281/zenodo.25613068.svg)](https://doi.org/10.5281/zenodo.25613068)

Duas aventuras de Engenharia de Telecomunicações da UNIPAMPA, Campus Alegrete. Na **Green Leaf**, o desafio é conhecer o campus. Na **Esmeralda**, cada prédio representa uma disciplina do primeiro semestre.

[**Escolher uma edição**](https://bbvizzotto-run.github.io/teleQuest/) · [Green Leaf no itch.io](https://unipampatelecom.itch.io/telecom-quest) · [Testes automáticos](https://github.com/bbvizzotto-run/teleQuest/actions)

| [Jogar Green Leaf](https://bbvizzotto-run.github.io/teleQuest/green-leaf/) | [Jogar Esmeralda](https://bbvizzotto-run.github.io/teleQuest/esmeralda/) |
| --- | --- |
| ![Portaria do Campus Alegrete](assets/campus.png) | ![Torre da Esmeralda e prédio de Desenho Digital](assets/esmeralda.png) |
| **v263** · 12 mapas e cinco selos | **Em teste** · sete disciplinas e 56 fases |

## Green Leaf

Converse com o diretor na portaria, faça a matrícula na Secretaria Acadêmica e procure a Coordenação na sala A1-328. Explore o A1, o A3 e o Restaurante Universitário. Passe pelo A2 para conhecer o DTIC e procure o caramelo pelo caminho.

Os cinco selos correspondem aos desafios de antenas no LEMA, sinais em Telecom, fusão de fibra no LAOC, circuitos no GAMA e microscopia no GOMNDI. Depois de concluir as missões e reunir os selos, volte à Secretaria para retirar o diploma. O jogo também inclui a Galeria dos Campeões, com egressos do curso.

[Arte da capa](assets/cover.png) · [Banner](assets/banner.png) · [Bancada de fusão no LAOC](assets/laoc.png) · [Prévia para compartilhamento](assets/social-preview.png)

## Esmeralda

Escolha um calouro, converse com Seu Nilton e entre em um dos sete prédios. A placa ao lado da porta indica o percentual de fases concluídas. Complete cada disciplina para ganhar um fragmento e leve os sete à Torre da Esmeralda.

| Disciplina | Fases |
| --- | ---: |
| Introdução à Lógica | 8 |
| Funções e Análise Gráfica | 9 |
| Introdução à Engenharia de Telecomunicações | 7 |
| Geometria Analítica | 8 |
| Desenho Digital | 10 |
| Fundamentos da Matemática | 9 |
| Extensão I | 5 |
| **Total** | **56** |

A partir de três fases vencidas, a torre abre a **Revisão**: cinco perguntas misturadas, só do que o aluno já resolveu. O que escapa volta antes, e no fim aparece a lista de conceitos para retomar.

### Uso em aula

No [acesso para professores](https://bbvizzotto-run.github.io/teleQuest/esmeralda/#professor), ative **Modo professor** na tela inicial e escolha uma fase para demonstrar. Se o jogo já estiver aberto, recarregue a página com `#professor` no endereço. O link é público e libera a opção de demonstração sem exigir senha.

Para o Moodle, use o [link dos estudantes](https://bbvizzotto-run.github.io/teleQuest/esmeralda/). As fases são liberadas conforme o aluno avança.

## Controles e partidas salvas

| Ação | Computador | Celular ou tablet |
| --- | --- | --- |
| Escolher edição | Setas e Enter ou clique | Toque no cartão |
| Andar | Setas ou WASD | Direcional na tela |
| Interagir | Espaço ou Enter | Botão A |
| Avançar diálogo | Espaço ou Enter | Botão de diálogo ou A, conforme a edição |
| Voltar à seleção | Voltar no navegador | Voltar no navegador |

Cada edição tem sua própria partida no armazenamento local do navegador. Para continuar, use o mesmo navegador, perfil e endereço de hospedagem. O itch.io e o GitHub Pages mantêm partidas separadas. Limpar os dados do site pode apagar o progresso.

## Executar localmente

Abra `index.html` para escolher uma edição. As duas também funcionam como arquivos independentes em `green-leaf/index.html` e `esmeralda/index.html`. Para testar com uma origem estável, execute na raiz do repositório e acesse [localhost:8000](http://localhost:8000/).

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Para distribuir somente a Green Leaf no itch.io, coloque o arquivo de `green-leaf/` como `index.html` na raiz do pacote.

## Testes

O [roteiro de testes](tests/navegacao.py) usa Chromium com Playwright em computador e celular emulado. Verifica a seleção de edição, o deslocamento, a missão do diretor, a retomada da partida, o modo professor e a abertura das fases. A correção pedagógica das respostas e a conclusão das campanhas precisam de avaliação separada.

```sh
python -m pip install -r tests/requirements.txt
python -m playwright install chromium
python tests/navegacao.py
```

## Autoria, citação e licença

Para citar a [versão 1.0.0](https://github.com/bbvizzotto-run/teleQuest/releases/tag/v1.0.0) em um trabalho acadêmico, use a referência abaixo ou consulte [CITATION.cff](CITATION.cff).

> ARAÚJO, Bruno A.; VIZZOTTO, Bruno B. *Telecom Quest: Green Leaf e Esmeralda*. Versão 1.0.0. Zenodo, 2026. [https://doi.org/10.5281/zenodo.25613068](https://doi.org/10.5281/zenodo.25613068).

Para citar o projeto como um todo, use o [DOI que reúne todas as versões](https://doi.org/10.5281/zenodo.25613067).

O código original do projeto está sob a [licença MIT](LICENSE). A licença do código não abrange artes, áudio, marcas, logotipos ou materiais de terceiros. A fonte Press Start 2P mantém a licença SIL Open Font License 1.1 incluída em `green-leaf/index.html`. A fonte Jersey 10 usada no seletor e na Esmeralda mantém a [SIL Open Font License 1.1](assets/OFL-Jersey-10.txt).
