import random
import time

print('{:=^50}'.format(' EXE 045 '))

jogadas = {
    1 : 'pedra',
    2 : 'papel',
    3 : 'tesoura'
}
escolha_maquina = random.choice(list(jogadas.keys()))
maquina = jogadas[escolha_maquina]
print('{:-^50}'.format(' JOGO JOKENPÔ '), end='\n\n')
print('Escolha a sua jogada:')
print('[1] Pedra')
print('[2] Papel')
print('[3] Tesoura')
jogador = int(input('R: '), end='\n')

## CORRIGIR LÓGICA!!!

# JOGADAS ERROR
if not (jogador == 1 or jogador == 2 or jogador == 3 ):
    print('JOGADA ERRADA! Não existe essa jogada.')

print('JO')
time.sleep(1)
print('KEN')
time.sleep(1)
print('PO!!!')

print('- ' * 50)
print(f'MAQUINA: {maquina}')
print(F'JOGADOR: {jogador}')
print(('- ' * 50), end='\n')

# JOGADAS EMPATE
if((maquina == 'pedra' and jogador == 1) or (maquina == 'papel' and jogador == 2) or (maquina == 'tesoura' and jogador == 3)):
    print('O jogo deu EMPATE')
# JOGADAS JOGADOR VITORIA
elif((maquina == 'pedra' and jogador == 2) or (maquina == 'papel' and jogador == 3) or (maquina == 'tesoura' and jogador == 1)):
    print('VOCÊ GANHOU! 🎉')
else:
    print('Voce perdeu. Persista e não desisti!')
print(('-' * 50), end='\n')
print('=' * 50)