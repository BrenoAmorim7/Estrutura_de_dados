
"""Algoritmo Em Pilha, Para desmontagem e remontagem de peças em um carro (LIFO)"""

vermelho = "\033[91m"
verde    = "\033[92m"
amarelo  = "\033[93m"
rosa  =  "\033[95m"
ciano    = "\033[96m"
reset    = "\033[0m"


#Classe da peça, apenas atribuições Big O(1)
class Peca:
    def __init__(self, nome, posicao): #Nome da peça e a posição dela no carro Ex: Vela, cabeçote do motor
        self.nome = nome
        self.posicao = posicao
        self.nova = False

    def __str__(self): #Atribuições, Big O(1)
        estado = " [peça_nova]" if self.nova else ""
        return f"{self.nome} ({self.posicao}){estado}"


class Node: #Atribuições, Big O(1)
    def __init__(self, peca):
        self.dado = peca
        self.prox = None


class PilhaPecas:
    def __init__(self):
        self.topo = None

    def remover_peca(self, peca):                       
        #retira uma peça do carro e coloca na cabeça da pilha Big O(1)
        novo = Node(peca)
        novo.prox = self.topo
        self.topo = novo

    def recolocar_peca(self): #recoloca a peça, retirando da cabeça da pilha Big O(1)                                                                               
        if self.topo is None:
            return None
        peca = self.topo.dado
        self.topo = self.topo.prox
        return peca

    def ver_proxima(self):
        return None if self.topo is None else self.topo.dado

    def buscar(self, nome): #aqui retorna (a peça, quantas peças tem por cima dela big O(n)
        por_cima = 0
        aux = self.topo
        while aux is not None:
            if aux.dado.nome.lower() == nome.lower():
                return aux.dado, por_cima
            aux = aux.prox
            por_cima += 1
        return None

    def trocar_danificada(self, nome): #aqui a peça esta na bancada e é substituida por outra sem mudar a posição Big O(n)
        achado = self.buscar(nome)
        if achado is None:
            return False
        achado[0].nova = True
        return True

    
    #Função listar, percorre toda a lista, se a lista estiver vazia Big O(1), se não Big O(n)
    def listar(self):  #lista todas as peças retiradas e mostra a ordem de recolocagem
        if self.topo is None:
            print(" Você Não retirou nenhuma peça")
            return False
        aux = self.topo
        ordem = 1
        while aux is not None:
            print(f"  {ordem}º a recolocar: {aux.dado}")
            aux = aux.prox
            ordem += 1
            
# função responsável pelo menu e pela interação com o usuário
def menu():
    #Recebendo a placa do carro com tratamento de erro.
    while True:
        carro = input("placa do carro em serviço (ex.: ABC1D23): ").upper()
        carro = carro.replace("-", "").replace(" ", "")
        if carro.isalnum() and 5 <= len(carro) <= 8:
            break
        print("use uma placa válida: use de 5 a 8 letras/números.")


    pilha = PilhaPecas()
    while True:
        print(f"\n--- Carro {carro} ---")
        print(f"{vermelho}1-Remover peça{reset} ")
        print(f'{verde}2-Recolocar peça{reset}')
        print(f"{ciano}3-Ver próxima{reset}")
        print(f"{ciano}4-Buscar peça{reset}     ")
        print(f"{amarelo}5-Listar remontagem{reset}")
        print(f"{rosa}6-Trocar danificada{reset}")
        print(f"0-Sair")
        op = input("Opção: ").strip()
        
        if op == "1":
            nome = input("Peça: ").strip()
            posicao = input("Posição: ").strip()
            if pilha.buscar(nome): # chama a função buscar para verificar repetição Big O(n)
                print("Essa peça já foi removida.")
            else:
                pilha.remover_peca(Peca(nome, posicao))
                print("Registrada.")
        elif op == "2":
            peca = pilha.recolocar_peca() #big O(1), mexe só no topo
            print(f"Recolocar: {peca}" if peca else "Não há peças para recolocar.")
        elif op == "3":
            peca = pilha.ver_proxima() #big O(1), mostra o topo
            print(peca if peca else "Você não desmontou nenhuma peça.")
        elif op == "4":
            achado = pilha.buscar(input("Peça: ").strip()) #big O(n), usa a função buscar
            if achado:
                print(f"{achado[0]} - {achado[1]} peça(s) por cima")
            else:
                print("Peça não encontrada!!")
        elif op == "5":
            pilha.listar() #big O(n)
        elif op == "6":
            ok = pilha.trocar_danificada(input("Peça: ").strip()) #usa buscar, Big O(n)
            print("Peça trocada." if ok else "Peça não encontrada.")
        elif op == "0":
            if pilha.topo is not None:
                print("Atenção: ainda há peças fora do carro!")
                pilha.listar() #big O(n) se ainda tiverem peças para voltarem ao carro
            break
        else:
            print("Opção inválida.") #se nenhuma opção acima for escolhida, esse else acontece e o while repete


if __name__ == "__main__":
    menu()
