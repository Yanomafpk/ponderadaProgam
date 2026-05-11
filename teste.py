"""
Ambiente de simulacao do Jogo da Velha (Tic Tac Toe) modelado como um MDP.

Modelagem MDP:
- Estado (s): conteudo do tabuleiro 3x3 em um dado instante. Internamente o
  estado e mantido como lista de listas (`self.tabuleiro`); para uso como
  chave em dicionarios (Q-table), `obter_estado()` retorna uma tupla
  imutavel.
- Acao (a): par (linha, coluna) indicando onde marcar. As acoes validas
  em um estado s sao as casas vazias (ver `obter_acoes_validas`).
- Transicao: deterministica para o jogador escolhido em `aplicar_acao`.
  A jogada do oponente (`mover_oponente`) introduz a estocasticidade no
  MDP (oponente aleatorio uniforme entre as casas vazias).
- Recompensa: definida no loop de treinamento a partir do retorno de
  `verificar_vencedor` (+1 vitoria do agente, -1 derrota, 0 empate,
  0 para passos intermediarios).

Este modulo nao usa nenhuma biblioteca de RL pronta.
"""

import random

vazio    = 0
agente   = 1
oponente = -1


class JogoDaVelha:
    def __init__(self):
        self.tabuleiro = [
            [vazio, vazio, vazio],
            [vazio, vazio, vazio],
            [vazio, vazio, vazio],
        ]

    def reset(self):
        """Volta o ambiente ao estado inicial (tabuleiro vazio)."""
        self.tabuleiro = [
            [vazio, vazio, vazio],
            [vazio, vazio, vazio],
            [vazio, vazio, vazio],
        ]

    def renderizar(self):
        """Visualizacao textual do tabuleiro (uso em desenvolvimento/depuracao)."""
        simbolos = {agente: "X", oponente: "O", vazio: "."}
        print()
        for i in range(3):
            print(" ".join(simbolos[self.tabuleiro[i][j]] for j in range(3)))
        print()

    def obter_estado(self):
        """Retorna o estado como tupla imutavel (hashable) para servir de
        chave na Q-table."""
        return tuple(tuple(linha) for linha in self.tabuleiro)

    def verificar_vencedor(self):
        """Retorna 1, -1, 'empate' ou None (jogo em andamento)."""
        for i in range(3):
            if self.tabuleiro[i][0] == self.tabuleiro[i][1] == self.tabuleiro[i][2] != vazio:
                return self.tabuleiro[i][0]
        for j in range(3):
            if self.tabuleiro[0][j] == self.tabuleiro[1][j] == self.tabuleiro[2][j] != vazio:
                return self.tabuleiro[0][j]
        if self.tabuleiro[0][0] == self.tabuleiro[1][1] == self.tabuleiro[2][2] != vazio:
            return self.tabuleiro[0][0]
        if self.tabuleiro[0][2] == self.tabuleiro[1][1] == self.tabuleiro[2][0] != vazio:
            return self.tabuleiro[0][2]

        for i in range(3):
            for j in range(3):
                if self.tabuleiro[i][j] == vazio:
                    return None
        return "empate"

    def obter_acoes_validas(self):
        """Lista de (linha, coluna) com as casas ainda vazias."""
        return [
            (i, j)
            for i in range(3)
            for j in range(3)
            if self.tabuleiro[i][j] == vazio
        ]

    def aplicar_acao(self, acao, jogador=agente):
        """Aplica `acao` no tabuleiro para `jogador`. Retorna True se a
        jogada foi valida."""
        linha, coluna = acao
        if self.tabuleiro[linha][coluna] == vazio:
            self.tabuleiro[linha][coluna] = jogador
            return True
        return False

    def mover_oponente(self):
        """Oponente aleatorio uniforme. Retorna a acao escolhida (ou None)."""
        acoes_validas = self.obter_acoes_validas()
        if not acoes_validas:
            return None
        acao = random.choice(acoes_validas)
        self.tabuleiro[acao[0]][acao[1]] = oponente
        return acao
