"""
Cálculo Numérico - Checkpoint
Soma de Riemann para aproximação de integrais definidas usando NumPy.

A Soma de Riemann aproxima a integral de f(x) no intervalo [a, b]
somando as áreas de n retângulos de largura Δx = (b - a) / n.

    ∫[a,b] f(x) dx ≈ Σ f(x_i) * Δx

Métodos disponíveis:
    - 'left':     altura avaliada na extremidade esquerda do subintervalo
    - 'midpoint': altura avaliada no ponto médio do subintervalo (mais preciso)
    - 'right':    altura avaliada na extremidade direita do subintervalo
"""

import os

import matplotlib.pyplot as plt
import numpy as np

# Métodos válidos aceitos pela função riemann_sum
VALID_METHODS = ('left', 'midpoint', 'right')


def riemann_sum(f, a, b, n, method='left'):
    """
    Calcula a Soma de Riemann de uma função f no intervalo [a, b].

    Parâmetros:
        f (callable): função matemática a ser integrada (vetorizada via NumPy).
        a (float): limite inferior do intervalo.
        b (float): limite superior do intervalo.
        n (int): número de subintervalos.
        method (str): 'left', 'midpoint' ou 'right'.

    Retorna:
        tuple: (area, x_points, heights, dx)
            area     (float)  - valor aproximado da integral (área sob a curva)
            x_points (ndarray)- pontos de avaliação x_i usados como alturas
            heights  (ndarray)- valores f(x_i) das alturas dos retângulos
            dx       (float)  - largura de cada subintervalo Δx = (b - a) / n
    """
    if method not in VALID_METHODS:
        raise ValueError(
            f"Método inválido: '{method}'. Use um de {VALID_METHODS}."
        )
    if n <= 0:
        raise ValueError("O número de subintervalos 'n' deve ser positivo.")

    # Largura de cada retângulo
    dx = (b - a) / n

    # Índices i = 0, 1, ..., n-1 (um ponto de avaliação por subintervalo)
    i = np.arange(n)

    # Deslocamento dentro do subintervalo [a + i*dx, a + (i+1)*dx]
    #   left:     início do subintervalo          -> deslocamento 0.0
    #   midpoint: centro do subintervalo           -> deslocamento 0.5 * dx
    #   right:    fim do subintervalo              -> deslocamento 1.0 * dx
    offsets = {'left': 0.0, 'midpoint': 0.5, 'right': 1.0}[method]

    # Pontos de avaliação x_i e respectivas alturas f(x_i)
    x_points = a + (i + offsets) * dx
    heights = f(x_points)

    # Área aproximada: soma de todos os retângulos (altura * base)
    area = np.sum(heights) * dx

    return float(area), x_points, heights, dx


# ---------------------------------------------------------------------------
# Funções do Checkpoint
# ---------------------------------------------------------------------------

# f1(x) = -e^(-x)
f1 = lambda x: -np.exp(-x)

# f2(x) = sin(x)
f2 = lambda x: np.sin(x)


def print_result(label, result):
    """Imprime o resultado de forma legível no terminal."""
    area, x_points, heights, dx = result
    print(f"\n--- {label} ---")
    print(f"dx  (largura)     : {dx:.6f}")
    print(f"Area aproximada   : {area:.6f}")
    print(f"Primeiros x_i     : {x_points[:5]}")
    print(f"Primeiras f(x_i)  : {heights[:5]}")


def plot_riemann(f, a, b, n, method, title, filename=None):
    """
    Visualiza a Soma de Riemann: curva da função, retângulos de
    aproximação e pontos de avaliação em um único gráfico.

    Parâmetros:
        f (callable): função matemática a ser integrada (vetorizada via NumPy).
        a (float): limite inferior do intervalo.
        b (float): limite superior do intervalo.
        n (int): número de subintervalos.
        method (str): 'left', 'midpoint' ou 'right'.
        title (str): título base do gráfico.
        filename (str | None): se informado, salva o gráfico como .png
            dentro da pasta assets/ do projeto. Se None, exibe na tela.

    Retorna:
        tuple: (area, x_points, heights, dx) — mesmos dados de riemann_sum().
    """
    # Calcula a soma de Riemann reutilizando a função numérica
    area, x_points, heights, dx = riemann_sum(f, a, b, n, method=method)

    fig, ax = plt.subplots(figsize=(10, 6))

    # --- Curva contínua da função -------------------------------------
    # Malha densa para desenhar f(x) com suavidade sobre os retângulos
    x_dense = np.linspace(a, b, 400)
    ax.plot(
        x_dense, f(x_dense),
        color='#1f77b4', linewidth=2.5, label='f(x)', zorder=3,
    )

    # --- Retângulos de aproximação (gráfico de barras) -----------------
    # Alinhamento conforme o método:
    #   left:     x_i é o lado esquerdo  -> align='edge'
    #   midpoint: x_i é o centro         -> align='center'
    #   right:    x_i é o lado direito   -> align='edge' deslocado -dx
    align_map = {'left': 'edge', 'midpoint': 'center', 'right': 'edge'}
    bar_x_map = {'left': x_points, 'midpoint': x_points, 'right': x_points - dx}

    ax.bar(
        bar_x_map[method], heights,
        width=dx, align=align_map[method],
        color='darkorange', alpha=0.4,
        edgecolor='black', linewidth=1.0,
        label=f'Retângulos ({method})', zorder=2,
    )

    # --- Pontos de avaliação (dispersão) -------------------------------
    ax.scatter(
        x_points, heights,
        color='red', s=25, zorder=4,
        label='Pontos de avaliação',
    )

    # Linha de referência no eixo x (importante para funções negativas)
    ax.axhline(0, color='black', linewidth=0.8)

    # Título informa o método, o valor de n e a área calculada
    ax.set_title(f'{title}\nMétodo: {method} | n = {n} | Área ≈ {area:.6f}')
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    ax.legend(loc='best')
    fig.tight_layout()

    # --- Salvamento automático ou exibição -----------------------------
    if filename is not None:
        assets_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
        os.makedirs(assets_dir, exist_ok=True)
        filepath = os.path.join(assets_dir, filename)
        fig.savefig(filepath, dpi=150, bbox_inches='tight')
        plt.close(fig)
        print(f"Grafico salvo em: {filepath}")
    else:
        plt.show()

    return area, x_points, heights, dx


def generate_summary_table():
    """
    Executa todas as combinacoes exigidas pelo trabalho e imprime uma
    tabela-resumo em sintaxe Markdown no terminal.

    Combinacoes:
        Funcoes  : f1(x) = -e^(-x) e f2(x) = sin(x)
        Intervalos: f1 -> [0, 1] e [1, 5]  |  f2 -> [0, pi] e [0, 2*pi]
        n        : 5, 10, 20, 50
        Metodos  : 'left', 'midpoint', 'right'

    Retorna:
        str: conteudo completo da tabela em Markdown (util para salvar em .md).
    """
    # Casos do trabalho: (funcao, rotulo da funcao, lista de intervalos)
    cases = [
        (f1, 'f1(x) = -e^(-x)', [(0.0, 1.0), (1.0, 5.0)]),
        (f2, 'f2(x) = sin(x)',  [(0.0, np.pi), (0.0, 2.0 * np.pi)]),
    ]

    # Valores de n solicitados
    n_values = (5, 10, 20, 50)

    # Cabecalho da tabela em Markdown
    lines = [
        '| Funcao | Intervalo | Metodo | n=5 | n=10 | n=20 | n=50 |',
        '|--------|-----------|--------|-----|------|------|------|',
    ]

    # Percorre todas as combinacoes: funcao x intervalo x metodo x n
    for func, label, intervals in cases:
        for a, b in intervals:
            for method in VALID_METHODS:
                # Colunas fixas da linha: funcao, intervalo e metodo
                row = f'| {label} | [{a:g}, {b:g}] | {method} '
                # Colunas de area para cada valor de n (4 casas decimais)
                for n in n_values:
                    area, _, _, _ = riemann_sum(func, a, b, n, method=method)
                    row += f'| {area:.4f} '
                lines.append(row + '|')

    table = '\n'.join(lines)

    # Exibe a tabela no terminal
    print('\n' + '=' * 60)
    print('TABELA-RESUMO DAS AREAS (sintaxe Markdown)')
    print('=' * 60)
    print(table)

    return table


if __name__ == '__main__':
    # Configuração padrão dos testes
    a, b, n = 0.0, np.pi, 1000

    print("=" * 60)
    print("SOMA DE RIEMANN - CHECKPOINT")
    print(f"Intervalo: [{a}, {b:.4f}] | Subintervalos: n = {n}")
    print("=" * 60)

    for method in VALID_METHODS:
        # Teste com f1(x) = -e^(-x)
        r1 = riemann_sum(f1, a, b, n, method=method)
        print_result(f"f1(x) = -e^(-x) | metodo '{method}'", r1)

        # Teste com f2(x) = sin(x)
        r2 = riemann_sum(f2, a, b, n, method=method)
        print_result(f"f2(x) = sin(x)  | metodo '{method}'", r2)

    # ------------------------------------------------------------------
    # Geracao de graficos de exemplo salvos na pasta assets/
    # (n menor para os retangulos ficarem visiveis no grafico)
    # ------------------------------------------------------------------
    print("\n" + "=" * 60)
    print("GERACAO DE GRAFICOS -> pasta assets/")
    print("=" * 60)

    # Um grafico por metodo para f2(x) = sin(x)
    for method in VALID_METHODS:
        plot_riemann(
            f2, 0.0, np.pi, n=20, method=method,
            title='f2(x) = sin(x)',
            filename=f'riemann_sin_{method}.png',
        )

    # Exemplo adicional com f1(x) = -e^(-x) usando midpoint
    plot_riemann(
        f1, 0.0, 5.0, n=20, method='midpoint',
        title='f1(x) = -e^(-x)',
        filename='riemann_f1_midpoint.png',
    )

    # ------------------------------------------------------------------
    # Tabela-resumo em Markdown com todas as combinacoes do trabalho
    # ------------------------------------------------------------------
    generate_summary_table()
