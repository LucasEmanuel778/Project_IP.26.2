
# Sabrina Doesn't Know How To Integrate

## Descrição do Projeto:
Um jogo 2D inspirado na cantora Sabrina Carpenter, que conta com movimentação de personagem e 5 itens colecionáveis ​​exclusivos. Desenvolvido como um projeto acadêmico, o jogo baseia-se em títulos no estilo "classicvania", como o *Castlevania* original de 1986. A mecânica de combate gira em torno de derrotar inimigos icônicos, como integrais, limites e derivadas. Para enfrentar essas criaturas temíveis, que buscam invadir o plano terreno, teremos nossa heroína: Sabrina Carpenter.


## Como executar o projeto:
Passo a passo

1. Verifique se você tem o Python instalado
Abra o terminal e rode:
```bash
python --version
```
Se não tiver instalado ou estiver em uma versão antiga, instale pelo terminal:
* **Windows:**
  ```bash
  winget install --id Python.Python.3.12 -e
  ```
* **Linux (Ubuntu/Debian):**
  ```bash
  sudo apt update && sudo apt install python3.12 python3.12-venv -y
  ```
* **macOS:**
  ```bash
  brew install python@3.12
  ```

2. **Baixe o projeto.** Clone o repositório ou baixe o ZIP pelo botão verde “Code” do GitHub e extraia:

```bash
git clone https://github.com/LucasEmanuel778/Project_IP.26.2.git
cd Project_IP.26.2
```

3. **Instale as dependências:**

```bash
pip install -r requirements.txt
```

4. **Execute o jogo:**

```bash
python main.py
```

No Linux/macOS, pode ser necessário usar python3 e pip3.


## Participantes do Projeto:
- Lucas Emanuel Araújo Arruda (leaa2);
- Brian Miguel da Silva Santos (bmss);
- Mateus Soares Mendes (msm4);
- Lucas Kauã Gomes (lkgs);
- Vitor Gabriel Jose de Oliveira Belo (vgjob);
- João Pedro Cabral Bezerra Cavalcanti (jpcbc).


## Capturas de tela:

### Tela inicial do jogo
![Tela inicial](assets/prints/menu.png)

### Jogabilidade
![Jogabilidade1](assets/prints/jogabilidade1.png)
![Jogabilidade2](assets/prints/jogabilidade2.png)

### Tela final do jogo
![Tela de Game Over](assets/prints/game_over.png)


## Estrutura do Projeto:
A estrutura separa o código-fonte dos recursos do jogo (imagens, sons e fontes).

```text
Project_IP_26_2/
├── main.py
├── constants.py
├── requirements.txt
├── README.md
├── assets/
│   ├── fonts/
│   ├── images/
│   ├── coletaveis/
│   ├── npc/
│   ├── pilar/
│   ├── sounds/
│   ├── fases/
│   └── prints/
└── src/
    ├── entities/
    │   ├── player.py
    │   ├── inimigos.py
    │   ├── npcs.py
    │   ├── boss.py
    │   └── coletavel.py
    ├── managers/
    │   ├── level_manager.py
    │   └── audio_manager.py
    └── ui/
        ├── telas.py
        └── score_manager.py

```


- **main.py:** arquivo principal, usado para iniciar o jogo. Contém a classe `Game`, com o loop principal (eventos, atualização e desenho) e a máquina de estados que controla qual tela aparece (menu, jogando, pausado e game over).
- **constants.py:** constantes globais, como tamanho da tela, FPS, cores, caminho da fonte e nomes dos estados do jogo.
- **requirements.txt:** dependências do projeto (pygame).
- **src/entities/:** os objetos que existem dentro do jogo.
  - `player.py`: a Sabrina. Movimento, pulo, gravidade, colisão com plataformas, ataque de chicote, vida e animações.
  - `inimigos.py`: os inimigos, com patrulha, vida e dano recebido.
  - `npcs.py`: personagens que conversam com a jogadora (tecla E), com animação e caixa de diálogo.
  - `coletavel.py`: itens coletáveis. Uma classe base e uma subclasse para cada item, cada uma com seu efeito.
- **assets/fases/dados_fases.py:** os dados dos 5 cenários (imagem de fundo, plataformas, coletáveis e inimigos). Para criar ou ajustar uma fase, basta editar esse arquivo, sem mexer na lógica do jogo.
- **src/managers/:** classes que gerenciam partes do jogo.
  - `level_manager.py`: monta os cenários a partir dos dados das fases e controla a troca de uma tela para outra.
  - `audio_manager.py`: música de fundo (tocar, pausar, retomar) e efeitos sonoros.
  - `score_manager.py`: pontuação e HUD (barra de vida e pontos).
- **src/ui/telas.py:** as telas com botões (menu inicial, pausa e game over), todas baseadas em uma mesma classe, que cuida da navegação por mouse e teclado.
- **assets/:** arquivos usados pelo jogo: `fonts/` (fonte), `images/` (cenários e sprites), `npc/` (animação do NPC), `sounds/` (música e efeitos) e `prints/` (capturas de tela do README).


## Ferramentas utilizadas:
### Bibliotecas
- pygame: biblioteca principal do jogo. Usada para criar a janela, desenhar na tela (sprites, plataformas, HUD e menus), tratar os eventos de teclado e mouse, controlar o FPS e o tempo (pygame.time), detectar colisões (pygame.Rect) e tocar música e efeitos sonoros (pygame.mixer).
- sys: usada para encerrar o programa corretamente ao fechar o jogo.

### Ferramentas
- Python 3.10+: linguagem de programação do projeto.
- VSCode: editor de código usado no desenvolvimento.
- Git e GitHub: controle de versão e trabalho em equipe, com branches e pull requests.
- Pixilart e Gemini: O desenvolvimento das artes foi realizado no aplicativo mobile Pixilart, com o apoio do Gemini.
- Discord e WhatsApp: comunicação e organização da equipe.


## Regras do Jogo:
- Sabrina precisa atravessar os cenários da UFPE (CIn, NIATE, CCEN, corredores e sala de aula) derrotando os inimigos, coletando itens e sobrevivendo, enquanto acumula o máximo de pontos;
- O jogador controla a Sabrina Carpenter que inicia a partida com uma quantidade definida de vidas;
- A partida se estende até que toda a vida seja esgotada ou até que o jogador derrote o boss final (o CALCULUS);
- Os itens coletáveis ficam espalhados pelas fases:

| Item | Efeito |
|---|---|
| CD | +100 pontos |
| Coração | Recupera 25 pontos de vida (máximo de 100) |
| Pena | Aumenta a força do pulo |
| Batom | +10 de dano no chicote |
| Café | +75 de velocidade |


## Controles:
| Tecla | Ação |
|---|---|
| A / W / D | Movimentar |
| K ou ESPAÇO | Chicotear |
| E | Conversar com NPC |
| P ou ESC | Pausar e Despausar |
| ← / → ou A / D | Navegar pelos menus |
| ENTER | Confirmar opção no menu |
| F11 | Tela cheia |


## Divisão de tarefas:
A definição dos principais elementos do jogo, como tema, lógica, regras, personagens e visual da interface, foi feita de maneira colaborativa. Todos os integrantes apresentaram sugestões durante as reuniões do grupo, e as decisões foram tomadas em consenso ao longo do desenvolvimento.

Detalhes técnicos:

* **Lucas Emanuel Araújo Arruda:**<br>
Classe Player (movimentação 2D, limites da tela, animações de direção/estado);<br>
Sistema de colisão e controle de inputs (teclado/mouse);<br>
Classe Inimigo (movimentação, comportamento e colisões).

* **Brian Miguel da Silva Santos:**<br>
Telas de Menu Inicial, Instruções, Pausa e Fim de Jogo (botões interativos);<br>
Renderização do mapa/cenário 2D, plano de fundo e eventuais obstáculos do ambiente.

* **Mateus Soares Mendes:**<br>
Estrutura do repositório GitHub (main, branches e .gitignore);<br>
Loop principal do jogo (Game), máquina de estados (Menu, Jogando, Game Over);<br>
Revisão de Pull Requests (PRs) e integração das classes;<br>
Gestão do GitHub e organização das pastas;<br>
Construção do ReadMe.

* **Lucas Kauã Gomes:**<br>
Classe ScoreManager / Inventario para registrar a quantidade coletada de cada um dos 5 tipos de objetos;<br>
Exibição em tempo real na tela (HUD com contadores individuais e ícones);<br>

* **Vitor Gabriel Jose de Oliveira Belo:**<br>
Classe Inimigo (movimentação, comportamento e colisões);<br>
Classe AudioManager (música de fundo e efeitos sonoros ao coletar cada tipo de item);<br>
Feedback visual de coleta (partículas, textos flutuantes de +1, transições).<br>

* **João Pedro Cabral Bezerra Cavalcanti:**<br>
Classe base abstrata/pai Coletavel (herança e polimorfismo);<br>
Implementação de 5 subclasses distintas de objetos coletáveis (com comportamentos, pontuações ou efeitos diferentes);<br>
Lógica de spawn aleatório dos coletáveis.


## Conceitos aprendidos durante a disciplina utilizados no jogo:
- Variáveis e tipos de dados: vida (int), pos_x e vel_y (float) no player.py, olhando_direita e atacando (bool), nomes dos NPCs (str).
- Condicionais: Colisões do player, troca de estados do jogo (menu, jogando, pausado, game over), checagem se a vida chegou a 0.
- Laços de repetição: O while self.rodando do loop principal em main.py, e for para percorrer plataformas, inimigos e coletáveis a cada frame.
- Funções: Métodos como update(), draw(), tomar_dano() e aplicar_efeito(), que devolve os pontos ganhos.
- Listas: self.plataformas, self.coletaveis, self.inimigos e a lista de falas dos NPCs.
- List comprehension: Remoção dos itens coletados e dos inimigos mortos ([item for item in self.coletaveis if not item.coletado]).
- Tuplas: Coordenadas (x, y) e as falas dos NPCs no formato ("Daniel", "texto").
- Dicionários: FASES em dados_fases.py, cada cenário em level_manager.py, MAPA_COLETAVEIS e EFEITOS do AudioManager.
- Conjuntos: alvos_atingidos no player, para um mesmo golpe não acertar o mesmo inimigo várias vezes.
- Strings e f-strings: Textos da HUD, como f"Pontos: {self.pontos}".
- Módulos e organização em pastas: Código dividido em entities, managers, fases e ui, usando import entre os arquivos.
- Constantes: constants.py com tamanho da tela, FPS, cores e nomes dos estados.
- Orientação a objetos: Player, Inimigo, NPC, Game, LevelManager, AudioManager, ScoreManager.
- Herança e polimorfismo: Coletavel é a classe base e ColetavelPulo, ColetavelDano etc. herdam dela, cada uma com seu próprio aplicar_efeito().
- Bibliotecas externas: pygame para janela, imagens, sons, eventos e colisões.
- Máquina de estados: A variável self.estado controla qual tela aparece e o que é atualizado.


## Desafios, erros e lições aprendidas:
### Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?
Nosso maior erro foi demorar muito pra finalizar o projeto, deixamos passar os dias (claro, cada um com seus problemas pessoais), mas achamos que poderíamos acabar antes do que realmente terminamos. No final deu tudo certo e finalizamos a tempo.

### Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?
Inicialmente, a maior dificuldade foi aprender a usar as ferramentas necessárias na construção do jogo: pygame, organização em blocos (POO), Git e Github, pois tivemos pouco ou zero contato anteriormente. Durante a construção do projeto o desafio foi administrar o ritmo de desenvolvimento do jogo com a rotina de estudos para a semana de provas. Lidamos da melhor maneira possível com aulas grátis no YouTube e com a assistência de colegas que já sabiam um pouco.

### Quais as lições aprendidas durante o projeto?
Durante o projeto, desenvolvemos a noção de trabalho em equipe, que exige muita organização, responsabilidade e comunicação clara mesmo com divergências. Além disso, também evoluímos habilidades práticas em Python, Pygame, programação orientada a objetos, Git e GitHub. 

