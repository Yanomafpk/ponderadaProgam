# Ponderada — Jogo da Velha com Equações de Bellman

Implementação **do zero** (sem Gym ou bibliotecas de RL) de um agente que aprende a jogar Tic Tac Toe aplicando a **Equação de Bellman** de forma iterativa e amostral sobre uma função de ação-valor tabular $Q(s,a)$.

## Estrutura

| Arquivo | Conteúdo |
|---|---|
| [teste.py](teste.py) | Classe `JogoDaVelha` — ambiente MDP (tabuleiro, transições, fim de jogo, visualização). |
| [ponderada.ipynb](ponderada.ipynb) | Notebook com modelagem MDP, treino com Bellman, métricas, avaliação e partida demo. |
| [requirements.txt](requirements.txt) | Dependências (apenas `matplotlib` para os gráficos). |

## Como executar

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook ponderada.ipynb
```

Rode as células em ordem. O treino (50.000 episódios) leva alguns segundos.

## Modelagem como MDP

- **Estado** $s$: tabuleiro 3×3 representado como tupla imutável de tuplas em `{0, 1, -1}` (vazio, agente, oponente). Usada como chave da Q-table.
- **Ação** $a$: par `(linha, coluna)` de uma casa vazia. `obter_acoes_validas()` devolve o conjunto $A(s)$.
- **Transição**: determinística para a jogada do agente; estocástica para a jogada do oponente (uniforme entre as casas vazias).
- **Recompensa**: $+1$ vitória do agente, $-1$ derrota, $0$ empate, $0$ em passos intermediários.
- **Episódio**: uma partida, termina em vitória/derrota/empate.

## Equação de Bellman aplicada

Aplicação amostral da Equação de Bellman, atualização passo-a-passo:

$$Q(s,a) \leftarrow Q(s,a) + \alpha\bigl[r + \gamma \max_{a'} Q(s',a') - Q(s,a)\bigr]$$

- Em estado terminal, `target = r` (sem bootstrap).
- Em estado não-terminal, `target = r + γ · max_{a'} Q(s', a')` com $a'$ restrito às ações válidas em $s'$.

## Hiperparâmetros

| Parâmetro | Valor | Justificativa |
|---|---|---|
| `alpha` (taxa de aprendizado) | 0.2 | Rápido o suficiente para convergir em 50k episódios, estável diante do ruído do oponente aleatório. |
| `gamma` (desconto) | 0.9 | Recompensa é terminal e o episódio é curto (≤9 jogadas); manter <1 ainda discrimina vitórias rápidas. |
| `epsilon` (exploração) | 1.0 → 0.05 (linear) | Começa puramente estocástico (item 2a); decai garantindo exploração inicial e exploração final. |
| `episodios` | 50.000 | Espaço de estados pequeno (~2.4k visitados); suficiente para Q convergir. |

## Métricas

Geradas no notebook:

1. **Taxa de vitória/derrota** em janela móvel de 1000 episódios — mede a melhora da política.
2. **|ΔQ| médio por episódio** — proxy de convergência (quando as atualizações ficam pequenas, $Q$ está próximo do ponto fixo $Q^*$).

## Resultado

Após o treino, avaliação com $\varepsilon = 0$ contra oponente aleatório (1000 partidas):

- **Vitórias: 987 (98,7%)**
- Empates: 13 (1,3%)
- **Derrotas: 0**

Q-table com 2.423 estados visitados.

## Entrega

- [x] Notebook `.ipynb` com ambiente, agente e documentação.
- [ ] Vídeo de 6–10 min explicando MDP, Bellman, resultados.

## Regra eliminatória

Nenhuma biblioteca de RL pronta é utilizada — apenas `random`, `collections` (stdlib) e `matplotlib` (gráficos).
