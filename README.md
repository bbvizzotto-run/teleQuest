![Telecom Quest Green Leaf — Campus Alegrete, a jornada dos calouros](assets/banner.png)

<p align="center">
  <a href="https://github.com/bbvizzotto-run/teleQuest/raw/refs/heads/main/index.html"><img src="assets/jogar.svg" width="266" alt="Baixar para jogar"></a><br>
  Abra o arquivo <code>index.html</code> no navegador para jogar offline.
</p>

# Telecom Quest · Green Leaf

É seu primeiro dia na Engenharia de Telecomunicações da UNIPAMPA, no Campus Alegrete. Encontre o diretor, faça sua matrícula na Secretaria Acadêmica e explore os laboratórios para conquistar os quatro selos do curso. No caminho, faça uma pausa para um truco na cafeteria ou dê um carinho no caramelo.

| Chegada ao campus | Fusão de fibra no LAOC |
| :---: | :---: |
| ![Portaria e diretor na entrada do campus](assets/campus.png) | ![Laboratório de Óptica e Comunicações com a bancada de fusão](assets/laoc.png) |

## Versão atual

**v207** — Aluno Bruno no canto sudeste do LAOC, com contato para sugestões. Quadro e bancada de fusão deslocados para a esquerda.

## Como jogar

1. Clique em **Baixar para jogar** ou clone este repositório.
2. Abra `index.html` em um navegador moderno.
3. Inicie uma partida ou continue o progresso salvo no mesmo navegador.

O arquivo `index.html` reúne o jogo completo, incluindo imagens e sons. Não exige instalação de dependências nem compilação. Os links para páginas institucionais exigem conexão.

Para testar em um servidor local, execute o comando abaixo na pasta do projeto.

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

## Arte da edição Green Leaf

<p align="center">
  <a href="assets/cover.png"><img src="assets/cover.png" width="340" alt="Capa da edição Green Leaf com os calouros e o caramelo na portaria da UNIPAMPA"></a>
</p>

<p align="center">
  <a href="assets/cover.png">Capa</a> · <a href="assets/banner.png">Banner</a> · <a href="assets/social-preview.png">Prévia para compartilhamento</a>
</p>

**Autoria do jogo** — Bruno A. Araújo e Bruno B. Vizzotto.
