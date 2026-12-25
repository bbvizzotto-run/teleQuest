# Telecom Quest

[![DOI do Telecom Quest 1.1.0](https://zenodo.org/badge/DOI/10.5281/zenodo.25641736.svg)](https://doi.org/10.5281/zenodo.25641736)

Três aventuras de Engenharia de Telecomunicações da UNIPAMPA, Campus Alegrete. Na **Green Leaf**, o desafio é conhecer o campus. Na **Esmeralda**, cada prédio representa uma disciplina do primeiro semestre. Na **Safira**, cada farol é uma disciplina do segundo.

[**Escolher uma edição**](https://bbvizzotto-run.github.io/teleQuest/) · [Green Leaf no itch.io](https://unipampatelecom.itch.io/telecom-quest) · [Testes automáticos](https://github.com/bbvizzotto-run/teleQuest/actions)

| [Jogar Green Leaf](https://bbvizzotto-run.github.io/teleQuest/green-leaf/) | [Jogar Esmeralda](https://bbvizzotto-run.github.io/teleQuest/esmeralda/) | [Jogar Safira](https://bbvizzotto-run.github.io/teleQuest/safira/) |
| --- | --- | --- |
| ![Portaria do Campus Alegrete](assets/campus.png) | ![Torre da Esmeralda e prédio de Desenho Digital](assets/esmeralda.png) | ![Farol aceso de Algoritmos e Programação](assets/safira.png) |
| **v263** · 12 mapas e cinco selos | **Em teste** · sete disciplinas e 56 fases | **v1.0** · seis disciplinas e 49 andares |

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

## Safira

A tempestade apagou os seis faróis do arquipélago e rompeu o cabo submarino. Converse com Seu José no cais, atravesse as ilhas e entre nos faróis na ordem que quiser. Cada andar tem um painel com desafios da disciplina. Quando o painel é resolvido, o alçapão abre. No alto fica a sala da lente, e a luz volta.

| Farol | Andares | Atividades | O que se faz |
| --- | ---: | ---: | --- |
| Algoritmos e Programação | 9 | 21 | Programas em C que o jogo executa linha a linha |
| Circuitos Digitais | 8 | 18 | Chaves, portas, mapa de Karnaugh e flip-flop |
| Cálculo I | 8 | 21 | Gráficos de limite, derivada e máximo |
| Álgebra Linear | 8 | 19 | Matrizes que transformam um desenho |
| Física I | 9 | 20 | Movimento, forças, energia e rotação em cena |
| Segurança e Saúde no Trabalho | 7 | 15 | Vistoria, proteção, ergonomia e primeiros socorros |
| **Total** | **49** | **114** | |

Na primeira vez, os números são fixos. Ao refazer um painel, a maioria das atividades sorteia outros valores. Depois de três erros, aparece a resolução. O **Diário** guarda o resumo de cada andar vencido.

A higiene e a medicina do trabalho, previstas na ementa de Segurança, ficaram de fora. Em Álgebra Linear, os espaços vetoriais aparecem somente no plano.

O [acesso para professores](https://bbvizzotto-run.github.io/teleQuest/safira/#professor) funciona como na Esmeralda: ative **Modo professor** na tela inicial para abrir todos os andares.

## Controles e partidas salvas

| Ação | Computador | Celular ou tablet |
| --- | --- | --- |
| Escolher edição | Setas e Enter ou clique | Toque no cartão |
| Andar | Setas ou WASD | Direcional na tela |
| Interagir | Espaço ou Enter (na Safira, E ou Enter) | Botão A |
| Pular, na Safira | Espaço | Botão Pular |
| Escadas, na Safira | Setas para cima e para baixo | Direcional na tela |
| Avançar diálogo | Espaço ou Enter | Botão de diálogo ou A, conforme a edição |
| Voltar à seleção | Voltar no navegador | Voltar no navegador |

Cada edição tem sua própria partida no armazenamento local do navegador. Para continuar, use o mesmo navegador, perfil e endereço de hospedagem. O itch.io e o GitHub Pages mantêm partidas separadas. Limpar os dados do site pode apagar o progresso.

## Executar localmente

Abra `index.html` para escolher uma edição. As três também funcionam como arquivos independentes em `green-leaf/index.html`, `esmeralda/index.html` e `safira/index.html`. Para testar com uma origem estável, execute na raiz do repositório e acesse [localhost:8000](http://localhost:8000/).

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Para distribuir somente a Green Leaf no itch.io, coloque o arquivo de `green-leaf/` como `index.html` na raiz do pacote.

## Testes

O [roteiro de testes](tests/navegacao.py) usa Chromium com Playwright em computador e celular emulado. Verifica a seleção de edição, o deslocamento, a missão do diretor, a retomada da partida, o modo professor e a abertura das fases e dos painéis. A correção pedagógica das respostas e a conclusão das campanhas precisam de avaliação separada.

```sh
python -m pip install -r tests/requirements.txt
python -m playwright install chromium
python tests/navegacao.py
```

## Autoria, citação e licença

Para citar a [versão 1.1.0](https://github.com/bbvizzotto-run/teleQuest/releases/tag/v1.1.0) em um trabalho acadêmico, use a referência abaixo ou consulte [CITATION.cff](CITATION.cff).

> ARAÚJO, Bruno A.; VIZZOTTO, Bruno B. *Telecom Quest: Green Leaf, Esmeralda e Safira*. Versão 1.1.0. Zenodo, 2026. [https://doi.org/10.5281/zenodo.25641736](https://doi.org/10.5281/zenodo.25641736).

Para citar o projeto como um todo, use o [DOI que reúne todas as versões](https://doi.org/10.5281/zenodo.25613067). A [versão 1.0.0](https://doi.org/10.5281/zenodo.25613068) contém somente a Green Leaf e a Esmeralda.

O código original do projeto está sob a [licença MIT](LICENSE). A licença do código não abrange artes, áudio, marcas, logotipos ou materiais de terceiros. A fonte Press Start 2P mantém a licença SIL Open Font License 1.1 incluída em `green-leaf/index.html`. A fonte Jersey 10 usada no seletor e na Esmeralda mantém a [SIL Open Font License 1.1](assets/OFL-Jersey-10.txt). As fontes embutidas na Safira também seguem a [SIL Open Font License 1.1](safira/OFL-fontes.txt).
