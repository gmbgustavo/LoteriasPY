#!/usr/bin/env python3
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Bingo.Cartela import Cartela, Geracartela
from Bingo.Cumbuca import Cumbuca

TAM_CARTELA = 25

def main():
    print("🎲 BINGO DA AMIZADE 🎲")
    print("=" * 40)
    
    # Menu de escolha
    while True:
        print("\nEscolha o modo de jogo:")
        print("1 - Sorteio Automático")
        print("2 - Conferência Manual")
        print("3 - Sorteio Apenas")
        print("4 - Gerar Cartelas em PDF")
        print("5 - Criar Cartela Manualmente")
        print("6 - Sair")
        
        escolha = input("\nDigite sua opção (1-6): ").strip()
        
        if escolha == '1':
            modo_automatico()
            break
        elif escolha == '2':
            modo_manual()
            break
        elif escolha == '3':
            modo_sorteio_apenas()
            break
        elif escolha == '4':
            modo_gerar_pdf()
            break
        elif escolha == '5':
            modo_cartela_manual()
            break
        elif escolha == '6':
            print("👋 Até logo!")
            break
        else:
            print("❌ Opção inválida! Tente novamente.")

def modo_automatico():
    cumbuca = Cumbuca()
    qtde = -1
    while qtde not in range(1, 100):
        try:
            qtde = int(input("Quantas cartelas? (1 - 99):  "))
        except ValueError:
            print("❌ Digite um número válido!")

    cartelas = Cartela(tam_cartela=TAM_CARTELA, quantidade=qtde, num_max=75)
    terminal = sys.stdout.isatty() and os.environ.get('TERM') != 'dumb'
    numeros_sorteados_por_cartela = [set() for _ in range(cartelas.quantidade)]
    numeros_sorteados_global = []
    vencedora = None
    esgotado = False

    def exibir_progresso(tela_ativa=False):
        margem = '' if tela_ativa else '\n'
        if not numeros_sorteados_global:
            print(f"{margem}🎲 CARTELAS INICIAIS 🎲")
            cartelas.print_cartela()
            if not tela_ativa and not terminal:
                print("\n🎮 MODO AUTOMÁTICO INICIADO!")
                print("=" * 70)
            return

        print(f"{margem}🎯 NÚMERO SORTEADO: {numeros_sorteados_global[-1]}")
        if not tela_ativa:
            print("\n📊 PROGRESSO ATUAL:")
        cartelas.print_cartela(sorteados=numeros_sorteados_global)
        numeros_ordenados = sorted(numeros_sorteados_global)
        print(f"🎲 Histórico: {' - '.join(map(str, numeros_ordenados))}")
        print(f"📋 Total de números sorteados: {len(numeros_sorteados_global)}")
        print(f"📋 Números restantes: {len(cumbuca.numeros)}")

    # A tela alternativa impede que as atualizações ocupem o histórico do terminal.
    if terminal:
        print("\033[?1049h", end='', flush=True)
    try:
        while True:
            if terminal:
                print("\033[H\033[2J🎮 MODO AUTOMÁTICO")
            exibir_progresso(tela_ativa=terminal)
            margem = '' if terminal else '\n'
            entrada = input(f"{margem}👆 Enter para sortear um número ou 'q' para sair: ").strip().lower()
            if entrada == 'q':
                break

            numero_sorteado = cumbuca.sortear()
            if numero_sorteado is None:
                esgotado = True
                break

            numeros_sorteados_global.append(numero_sorteado)
            for i, cartela_atual in enumerate(cartelas.cartela):
                if numero_sorteado in cartela_atual:
                    numeros_sorteados_por_cartela[i].add(numero_sorteado)
                    if len(numeros_sorteados_por_cartela[i]) == TAM_CARTELA:
                        vencedora = i
                        break
            if vencedora is not None:
                break
    finally:
        if terminal:
            print("\033[?1049l", end='', flush=True)

    if vencedora is not None:
        print(f"\n🎯 NÚMERO SORTEADO: {numeros_sorteados_global[-1]}")
        print(f"\n🎊🎉 BINGO! CARTELA {vencedora + 1} COMPLETA! 🎉🎊")
        print(f"Parabéns! Todos os números da Cartela {vencedora + 1} foram sorteados!")
        print(f"\n🏆 CARTELA VENCEDORA {vencedora + 1}")
        cartelas.print_cartela(indice=vencedora, sorteados=numeros_sorteados_global)
        return

    if terminal:
        exibir_progresso()
    if esgotado:
        print("\n🏁 Todos os números foram sorteados!")

def modo_manual():
    # Instancia a Cumbuca
    cumbuca = Cumbuca()

    qtde = -1
    while qtde not in range(1, 100):
        try:
            qtde = int(input("Quantas cartelas? (1 - 99):  "))
        except ValueError:
            print("❌ Digite um número válido!")

    cartelas = Cartela(tam_cartela=TAM_CARTELA, quantidade=qtde, num_max=75)
    if not sys.stdout.isatty():
        print("\n🎲 CARTELAS INICIAIS 🎲")
        cartelas.print_cartela()
    cumbuca.conferir_manual(cartelas.cartela)

def modo_sorteio_apenas():
    # Instancia a Cumbuca
    cumbuca = Cumbuca()
    
    numeros_sorteados_global = set()
    
    print("\n🎲 MODO DE SORTEIO APENAS 🎲")
    print("Use os números sorteados em sua cartela física")
    print("Pressione Enter para sortear um número (ou 'fim' para encerrar)")
    print("=" * 60)
    
    while True:
        entrada = input("\n👆 Pressione Enter para sortear...").strip().lower()
        if entrada == 'fim':
            break
        
        # Sorteia um número
        numero_sorteado = cumbuca.sortear()
        
        if numero_sorteado is None:
            print("\n🏁 Todos os números foram sorteados!")
            break
        
        print(f"\n🎯 NÚMERO SORTEADO: {numero_sorteado}")
        
        # Adiciona ao controle global
        numeros_sorteados_global.add(numero_sorteado)
        
        # Exibe números sorteados em sequência
        numeros_ordenados = sorted(numeros_sorteados_global)
        print(f"🎲 Números sorteados: {' - '.join(map(str, numeros_ordenados))}")
        print(f"📋 Total de números sorteados: {len(numeros_sorteados_global)}")
        print(f"📋 Números restantes: {len(cumbuca.numeros)}")
    
    # Exibe resultado final
    if numeros_sorteados_global:
        numeros_ordenados = sorted(numeros_sorteados_global)
        print(f"\n" + "=" * 60)
        print(f"🏁 SORTEIO FINALIZADO")
        print("=" * 60)
        print(f"🎲 Todos os números sorteados:")
        print(f"{' - '.join(map(str, numeros_ordenados))}")
        print(f"\n📋 Total de números sorteados: {len(numeros_sorteados_global)}")
    else:
        print("\nNenhum número foi sorteado.")

def modo_cartela_manual():
    print("\n📝 CRIAÇÃO DE CARTELAS MANUAIS 📝")
    print("=" * 40)
    
    cartelas_criadas = []
    
    while True:
        # Cria uma nova cartela manualmente (gerar=False evita sortear uma
        # cartela aleatória que seria descartada)
        cartela = Cartela(tam_cartela=TAM_CARTELA, quantidade=1, num_max=75, gerar=False)
        nova_cartela = cartela.criar_cartela_manual()
        cartelas_criadas.append(nova_cartela)
        
        # Exibe a cartela criada
        print(f"\n🎲 CARTELA {len(cartelas_criadas)} CRIADA 🎲")
        cartela.exibir_grade(nova_cartela, len(cartelas_criadas))
        
        # Pergunta se deseja criar outra cartela
        while True:
            escolha = input("\nDeseja cadastrar outra cartela? (S/N): ").strip().upper()
            if escolha in ['S', 'N']:
                break
            print("❌ Digite 'S' para sim ou 'N' para não!")
        
        if escolha == 'N':
            break
    
    # Inicia a conferência das cartelas criadas
    if cartelas_criadas:
        print(f"\n🎯 INICIANDO CONFERÊNCIA DAS {len(cartelas_criadas)} CARTELAS 🎯")
        print("=" * 60)
        
        # Instancia a Cumbuca para conferência
        cumbuca = Cumbuca()
        
        # Conferência manual
        cumbuca.conferir_manual(cartelas_criadas)
    else:
        print("\nNenhuma cartela foi criada.")

def modo_gerar_pdf():
    print("\n📄 GERADOR DE CARTELAS EM PDF 📄")
    print("=" * 40)
    
    # Solicita quantidade de cartelas
    while True:
        try:
            quantidade = int(input("Quantas cartelas deseja gerar? (1-99): ").strip())
            if 1 <= quantidade <= 99:
                break
            else:
                print("❌ Quantidade deve estar entre 1 e 99!")
        except ValueError:
            print("❌ Digite um número válido!")
    
    # Solicita nome do arquivo
    nome_arquivo = input("Nome do arquivo PDF (Enter para 'cartelas_bingo.pdf'): ").strip()
    if not nome_arquivo:
        nome_arquivo = 'cartelas_bingo.pdf'
    elif not nome_arquivo.lower().endswith('.pdf'):
        nome_arquivo += '.pdf'
    
    # Gera as cartelas
    print(f"\n🎲 Gerando {quantidade} cartela(s)...")
    cartelas = Cartela(tam_cartela=TAM_CARTELA, quantidade=quantidade, num_max=75)
    
    # Salva em PDF
    arquivo = Geracartela.salva_pdf(cartelas.cartela, nome_arquivo)
    if arquivo:
        print(f"📄 Arquivo: {os.path.abspath(arquivo)}")
    
    # Pergunta se deseja visualizar as cartelas
    visualizar = input("\nDeseja visualizar as cartelas no terminal? (S/N): ").strip().upper()
    if visualizar == 'S':
        print("\n🎲 CARTELAS GERADAS 🎲")
        cartelas.print_cartela()

if __name__ == "__main__":
    main()
