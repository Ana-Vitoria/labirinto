# main.py
import sys
from aventura_pkg.labirinto import criar_labirinto, imprimir_labirinto
from aventura_pkg.jogador import Jogador
from aventura_pkg.utils import imprime_instrucoes, imprime_menu
from pynput import keyboard

def jogo(nome, dificuldade):
    """Inicia o jogo com base no nome e dificuldade."""
    jogador = Jogador(nome)
    labirinto = criar_labirinto(dificuldade)
    imprimir_labirinto(labirinto)

    # Função para capturar o movimento do jogador
    def on_press(key):
        if key == keyboard.Key.esc:
            return False  # Para o jogo se pressionar ESC
        jogador.mover(key)
        imprimir_labirinto(labirinto)  # Redesenha o labirinto
        return True

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py [--name <nome>] [--dificuldade <x>]")
        sys.exit(1)

    nome = "Jogador"
    dificuldade = 1

    for i in range(1, len(sys.argv)):
        if sys.argv[i] == "--name":
            nome = sys.argv[i+1]
        elif sys.argv[i] == "--dificuldade":
            dificuldade = int(sys.argv[i+1])

    imprime_menu()

    escolha = input("Escolha uma opção: ")

    if escolha == '1':
        imprime_instrucoes()
    elif escolha == '2':
        jogo(nome, dificuldade)
    elif escolha == '3':
        print("Saindo do jogo...")
        sys.exit(0)
    else:
        print("Opção inválida")

if __name__ == "__main__":
    main()
