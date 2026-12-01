import random
import sys

from .Cartela import Cartela, estimar_chances, formatar_chance

class Cumbuca:
    def __init__(self):
        self.numeros = list(range(1, 76))
    
    def sortear(self):
        if not self.numeros:
            return None
        
        posicao = random.randint(0, len(self.numeros) - 1)
        numero_sorteado = self.numeros.pop(posicao)
        return numero_sorteado
    
    def conferir(self, numero_sorteado, cartelas):
        """
        Confere se o número sorteado existe nas cartelas e exibe as cartelas destacando o número.
        
        Args:
            numero_sorteado: Número que foi sorteado
            cartelas: Lista de listas representando as cartelas
        """
        encontrado = False
        
        for i, cartela in enumerate(cartelas):
            cartela_atual = cartela.cartela[i] if hasattr(cartela, 'cartela') else cartela
            
            if numero_sorteado in cartela_atual:
                encontrado = True
                break
        
        if encontrado:
            print(f"\n🎯 NÚMERO {numero_sorteado} ENCONTRADO NAS CARTELAS!")
            self._exibir_destacado(numero_sorteado, cartelas)
        else:
            print(f"\n❌ Número {numero_sorteado} não encontrado nas cartelas.")
    
    def _exibir_destacado(self, numero_sorteado, cartelas):
        """
        Exibe as cartelas com o número sorteado destacado.
        """
        cartelas = [cartela.cartela[i] if hasattr(cartela, 'cartela') else cartela
                    for i, cartela in enumerate(cartelas)]
        Cartela.exibir_cartelas(cartelas, [numero_sorteado], cor=91)
    
    def conferir_manual(self, cartelas):
        """
        Permite inserir números manualmente via teclado e conferir nas cartelas.
        
        Args:
            cartelas: Lista de listas representando as cartelas
        """
        cartelas = [cartela.cartela[i] if hasattr(cartela, 'cartela') else cartela
                    for i, cartela in enumerate(cartelas)]
        numeros_inseridos = []
        numeros_por_cartela = [set() for _ in cartelas]
        terminal = sys.stdout.isatty()
        confirmar_bingo = False
        mensagem = ''

        if not terminal:
            print("\n🔢 MODO DE CONFERÊNCIA MANUAL")
            print("Digite os números sorteados um por vez (1-75)")
            print("Digite 'fim' para encerrar e ver o resultado final")
            print("=" * 50)

        while True:
            if terminal:
                print("\033[H\033[2J🔢 MODO DE CONFERÊNCIA MANUAL")
                print("📊 PROGRESSO ATUAL:")
                Cartela.exibir_cartelas(cartelas, numeros_inseridos)
            if mensagem:
                print(f"\n{mensagem}")

            if confirmar_bingo:
                continuar = input("\nDeseja continuar sorteando números? (S/N): ").strip().upper()
                if continuar == 'N':
                    break
                if continuar == 'S':
                    confirmar_bingo = False
                    mensagem = ''
                else:
                    mensagem = "❌ Digite 'S' para sim ou 'N' para não!"
                continue

            entrada = input("\nDigite um número (1-75) ou 'fim': ").strip().lower()
            if entrada == 'fim':
                break

            try:
                numero = int(entrada)
            except ValueError:
                mensagem = "❌ Entrada inválida! Digite um número ou 'fim'."
                continue

            if numero not in range(1, 76):
                mensagem = "❌ Número inválido! Digite um número entre 1 e 75."
                continue
            if numero in numeros_inseridos:
                mensagem = f"⚠️ Número {numero} já foi inserido!"
                continue

            numeros_inseridos.append(numero)
            mensagem = f"✅ Número {numero} adicionado"
            for cartela, acertos in zip(cartelas, numeros_por_cartela):
                if numero in cartela:
                    acertos.add(numero)
                    if len(acertos) == len(cartela):
                        confirmar_bingo = True

            if confirmar_bingo:
                mensagem += "\n🎊 UMA OU MAIS CARTELAS FORAM COMPLETAS! 🎊"
            if not terminal:
                print(f"\n{mensagem}")
                print("\n📊 PROGRESSO ATUAL:")
                self._exibir_pontuacao(cartelas, numeros_por_cartela, numeros_inseridos)
                mensagem = ''

        if terminal:
            print("\033[H\033[2J", end='')
        print("\n" + "=" * 50)
        print("📊 RESULTADO FINAL DA CONFERÊNCIA")
        print("=" * 50)

        if numeros_inseridos:
            numeros_ordenados = sorted(numeros_inseridos)
            print(f"🎲 Números conferidos: {' - '.join(map(str, numeros_ordenados))}")
            print(f"\n📈 PONTUAÇÃO DAS CARTELAS:")
            if terminal:
                Cartela.exibir_cartelas(cartelas, numeros_inseridos)
            else:
                self._exibir_pontuacao(cartelas, numeros_por_cartela, numeros_inseridos)
            print(f"\n📋 Total de números conferidos: {len(numeros_inseridos)}")
        else:
            print("Nenhum número foi inserido.")

    @staticmethod
    def _exibir_pontuacao(cartelas, numeros_por_cartela, sorteados):
        faixas = Cartela(gerar=False).faixas_colunas()
        chances = estimar_chances(cartelas, sorteados, faixas)
        pontuacoes = zip(cartelas, numeros_por_cartela, chances)
        for i, (cartela, numeros_cartela, chance) in enumerate(pontuacoes, 1):
            acertos = len(numeros_cartela)
            total = len(cartela)
            percentual = (acertos / total) * 100
            print(f"Cartela {i}: {acertos}/{total} números ({percentual:.1f}%) | "
                  f"Faltam: {total - acertos} | Chance: {formatar_chance(chance)}")

            if acertos == total:
                print(f"🎊🎉 BINGO! CARTELA {i} COMPLETA! 🎉🎊")
            elif acertos >= 20:
                print(f"🔥 Quase lá! Cartela {i} está quase completa!")
            elif acertos >= 15:
                print(f"👍 Bom progresso! Cartela {i} com {acertos} acertos!")
            elif acertos >= 10:
                print(f"📈 Cartela {i} com {acertos} acertos parciais")
            elif acertos > 0:
                print(f"📍 Cartela {i} com {acertos} acerto(s)")
