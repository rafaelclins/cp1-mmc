# Checkpoint 01 — Soma de Riemann

**Instituição:** FIAP — Faculdade de Informática e Administração Paulista
**Curso:** _Ciências da Computação_
**Disciplina:** Modelagem Matemática e Computacional (MMC)
**Professor:** Roberto G. Beraldo
**Checkpoint 01 — 2º Semestre**

| Aluno | RM |
|----------|-------|
| _Rafael Côrtes Lins_ | _RM570588_ |

---

## Descrição do Projeto

Este projeto implementa, em Python, o cálculo numérico da **Soma de Riemann** para
aproximar a área sob a curva de funções matemáticas no intervalo $[a, b]$:

$$\int_a^b f(x)\,dx \approx \sum_{i=0}^{n-1} f(x_i)\,\Delta x, \qquad \Delta x = \frac{b-a}{n}$$

Três variantes do método são avaliadas, diferindo apenas pelo ponto onde a altura
$f(x_i)$ de cada retângulo é amostrada:

- **`left`** — extremo **esquerdo** de cada subintervalo;
- **`midpoint`** — **ponto médio** de cada subintervalo;
- **`right`** — extremo **direito** de cada subintervalo.

As funções estudadas neste checkpoint são:

$$f_1(x) = -e^{-x} \qquad \text{e} \qquad f_2(x) = \sin(x)$$

O script utiliza **NumPy** para os cálculos vetorizados e gera automaticamente a
tabela-resumo em Markdown e gráficos com **Matplotlib**, salvos na pasta `assets/`.

## Estrutura do Projeto

```
cp1-mmc/
├── main.py              # Cálculo das somas de Riemann, tabela e gráficos
├── requirements.txt     # Dependências do projeto
├── README.md            # Este arquivo
└── assets/              # Gráficos .png gerados pelo script
    ├── riemann_sin_left.png
    ├── riemann_sin_midpoint.png
    ├── riemann_sin_right.png
    └── riemann_f1_midpoint.png
```

## Instalação e Execução

### 1. Clonar o repositório

```bash
git clone https://github.com/rafaelclins/cp1-mmc.git
cd cp1-mmc
```

### 2. Instalar as dependências

Recomenda-se o uso de um ambiente virtual:

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

pip install -r requirements.txt
```

Dependências: `numpy` e `matplotlib` (ver `requirements.txt`).

### 3. Executar o script

```bash
python main.py
```

Saídas geradas:

- Resultados numéricos das somas de Riemann no terminal;
- 4 gráficos `.png` salvos em `assets/`;
- Tabela-resumo em sintaxe Markdown com todas as combinações do trabalho.

## Tabela de Resultados

Áreas aproximadas pela Soma de Riemann (`generate_summary_table()`), com 4 casas decimais:

| Função | Intervalo | Método | n=5 | n=10 | n=20 | n=50 |
|------------------|------------|------------|---------|---------|---------|---------|
| $f_1(x)=-e^{-x}$ | $[0, 1]$ | left | -0.6974 | -0.6643 | -0.6481 | -0.6385 |
| $f_1(x)=-e^{-x}$ | $[0, 1]$ | midpoint | -0.6311 | -0.6319 | -0.6321 | -0.6321 |
| $f_1(x)=-e^{-x}$ | $[0, 1]$ | right | -0.5710 | -0.6010 | -0.6164 | -0.6258 |
| $f_1(x)=-e^{-x}$ | $[1, 5]$ | left | -0.5247 | -0.4382 | -0.3985 | -0.3758 |
| $f_1(x)=-e^{-x}$ | $[1, 5]$ | midpoint | -0.3517 | -0.3587 | -0.3605 | -0.3610 |
| $f_1(x)=-e^{-x}$ | $[1, 5]$ | right | -0.2357 | -0.2937 | -0.3262 | -0.3469 |
| $f_2(x)=\sin(x)$ | $[0, \pi]$ | left | 1.9338 | 1.9835 | 1.9959 | 1.9993 |
| $f_2(x)=\sin(x)$ | $[0, \pi]$ | midpoint | 2.0333 | 2.0082 | 2.0021 | 2.0003 |
| $f_2(x)=\sin(x)$ | $[0, \pi]$ | right | 1.9338 | 1.9835 | 1.9959 | 1.9993 |
| $f_2(x)=\sin(x)$ | $[0, 2\pi]$ | left | 0.0000 | 0.0000 | 0.0000 | -0.0000 |
| $f_2(x)=\sin(x)$ | $[0, 2\pi]$ | midpoint | 0.0000 | -0.0000 | -0.0000 | 0.0000 |
| $f_2(x)=\sin(x)$ | $[0, 2\pi]$ | right | -0.0000 | -0.0000 | -0.0000 | 0.0000 |

Valores exatos para conferência:

| Integral | Valor exato |
|----------------------------|------------------------------|
| $\int_0^1 -e^{-x}\,dx$ | $e^{-1}-1 \approx -0.6321$ |
| $\int_1^5 -e^{-x}\,dx$ | $e^{-5}-e^{-1} \approx -0.3611$ |
| $\int_0^{\pi} \sin(x)\,dx$ | $2$ |
| $\int_0^{2\pi} \sin(x)\,dx$ | $0$ |

## Visualização Gráfica

Aproximação por retângulos de $f_2(x)=\sin(x)$ em $[0, \pi]$, $n=20$:

![Método da esquerda](assets/riemann_sin_left.png)
*Método `left`: alturas avaliadas no extremo esquerdo.*

![Método do ponto médio](assets/riemann_sin_midpoint.png)
*Método `midpoint`: alturas avaliadas no centro de cada subintervalo.*

![Método da direita](assets/riemann_sin_right.png)
*Método `right`: alturas avaliadas no extremo direito.*

Função negativa $f_1(x)=-e^{-x}$ em $[0, 5]$ (área orientada abaixo do eixo $x$):

![Método do ponto médio para f1](assets/riemann_f1_midpoint.png)

---

## Respostas às Perguntas para Discussão

### 1. Efeito do aumento do número de subdivisões ($n$)

Ao aumentar $n$, a largura de cada retângulo diminui segundo
$\Delta x = \dfrac{b-a}{n}$, e a soma discreta $\sum f(x_i)\Delta x$ se aproxima do
limite que define a Integral Definida:

$$\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=0}^{n-1} f(x_i)\,\Delta x$$

Geometricamente, o "escalonamento" formado pelos retângulos passa a acompanhar a
curva cada vez mais de perto, pois as regiões não capturadas (os "degraus" entre o
retângulo e a curva) ficam progressivamente menores. A tabela confirma essa
convergência: para $\int_0^{\pi}\sin(x)\,dx$, o método `left` evolui de
$1.9338$ ($n=5$) para $1.9993$ ($n=50$), tendendo ao valor exato $2$. Os métodos
`left` e `right` têm erro global da ordem $O(\Delta x)$, enquanto o ponto médio
converge mais rápido, com erro $O(\Delta x^2)$.

### 2. Método de menor erro: Ponto Médio (Centro)

O ponto médio apresenta menor erro global porque, em cada subintervalo, os erros
de **subestimativa** e **superestimativa** tendem a se **cancelar**. Ao avaliar a
altura no centro $x_i^\ast = a + \left(i + \tfrac{1}{2}\right)\Delta x$, a pequena
região em que a curva fica *acima* do topo do retângulo é compensada, dentro do
mesmo subintervalo, pela região em que fica *abaixo* — os dois "triângulos" de
erro têm áreas aproximadamente iguais e sinais opostos.

Nos métodos `left` e `right`, esse cancelamento **não ocorre**: para $f_1$
(decrescente), todo retângulo `left` superestima e todo `right` subestima,
acumulando erro sistemático da ordem de um período inteiro de $\Delta x$. Isso é
visível na tabela: em $[0,1]$, com $n=50$, `left` dá $-0.6385$ e `right`
$-0.6258$, ambos distantes de $-0.6321$, enquanto o `midpoint` já atinge
$-0.6321$. Analiticamente, o erro por subintervalo do ponto médio é proporcional a
$f''(\xi)\,\Delta x^3/24$ com sinal dependente da concavidade, e termos
alternados se anulam parcialmente ao longo de $[a,b]$, resultando em erro global
$O(\Delta x^2)$.

### 3. Sinais das áreas: positiva, negativa e nula (área orientada)

A Soma de Riemann calcula **área orientada** (com sinal): quando $f(x_i) > 0$, o
retângulo fica acima do eixo $x$ e contribui positivamente; quando $f(x_i) < 0$,
o retângulo fica abaixo do eixo e contribui **negativamente** com a soma.

Esse é exatamente o comportamento de $f_1(x) = -e^{-x} < 0$: todas as áreas da
tabela são negativas, indicando região integralmente abaixo do eixo.

Já para $f_2(x)=\sin(x)$ em $[0, 2\pi]$, o resultado é **nulo**: no primeiro lobo,
$\sin(x) > 0$ em $[0, \pi]$, e no segundo, $\sin(x) < 0$ em $[\pi, 2\pi]$. Como as
duas regiões são simétricas em módulo ($\int_0^{\pi}\sin = 2$ e
$\int_{\pi}^{2\pi}\sin = -2$), suas contribuições se cancelam:
$\int_0^{2\pi}\sin(x)\,dx = 2 + (-2) = 0$. A tabela mostra isso com clareza —
todos os métodos retornam $\approx \pm 0.0000$, independentemente de $n$.

### 4. Método dos Trapézios

No método dos trapézios, substituímos os retângulos por **segmentos de reta**
que conectam os extremos de cada subintervalo, $(x_i, f(x_i))$ e
$(x_{i+1}, f(x_{i+1}))$, formando trapézios de área:

$$T_n = \frac{\Delta x}{2}\left[f(a) + 2\sum_{i=1}^{n-1} f(x_i) + f(b)\right]
      = \frac{f(x_i)+f(x_{i+1})}{2}\,\Delta x \;\text{(por subintervalo)}$$

A vantagem é que o traço linear **acompanha a inclinação local da função**,
enquanto o topo do retângulo é constante ("achatado"). Para funções com
curvatura suave, a reta secante entre dois pontos da curva reproduz muito melhor
a geometria local, reduzindo a lacuna entre a figura geométrica e a curva. O erro
global cai para $O(\Delta x^2)$ — mesmo nível do ponto médio e superior aos
métodos `left`/`right` — e o método é **exato para funções lineares**, caso em
que a secante coincide com a própria reta. De fato, o trapézio é a média dos
métodos esquerdo e direito: $\dfrac{\text{esq.} + \text{dir.}}{2}$, o que explica
seu ganho imediato de precisão.
