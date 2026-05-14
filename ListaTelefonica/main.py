import os

def exitfunc(n):
    exit()
    return 0

contatos={

}

def importar(n):
    nomearq=n[1]
    try:
        with open(nomearq,"r") as arq:
            linhas=arq.readlines()
            for x in linhas:
                xx=x.split(":")
                xx[-1].strip()
                if len(xx)>1:
                    contatos.update({xx[0]:xx[1]})
                else: return 2
            return 3
    except FileNotFoundError:
        return 1

def add_contato(n):
    if len(n)<3:
        return 4
    else:
        tam=len(n)-2
        nome=n[1]
        tam-=1
        tam2=tam
        while tam>0:
            nome=nome+" "+n[tam2]
            tam-=1
            tam2+=1
        contatos.update({nome:n[-1]})
        return 5

def listagem(n):
    if len(contatos)==0: return 6
    if len(n)<2: return 4
    else:
        elemns=0
        pags=1
        chaves=list(contatos.keys())
        valores=list(contatos.values())
        cont=0
        try: elemns=int(n[1])
        except: return 4
        ctts=len(contatos.keys())
        pags+=ctts//elemns
        if ctts==elemns: pags-=1
        if elemns>ctts: elemns=ctts
        for w in range(pags):
            try: os.system("cls")
            except: os.system("clear")
            print(f"Exibindo pagina {w+1} de {pags}")
            for t in range(elemns):
                try:
                    print(chaves[cont]+" -> "+valores[cont])
                    cont+=1
                except: break
            print("Digite Enter para prosseguir ou exit para sair da lista...")
            temp=ask_input()
            if temp=="exit": return 0
        return 0

def exportar(n):
    if len(contatos)==0: return 6
    if len(n)<2: return 4
    nomearq=n[1]
    chaves=list(contatos.keys())
    try:
        with open(nomearq,"x") as arq:
            for k in chaves:
                arq.write(k+":"+contatos[k]+"\n")
    except FileExistsError:
        with open(nomearq,"w") as arq:
            for k in chaves:
                arq.write(k+":"+contatos[k]+"\n")
    print("Contatos exportados com sucesso para "+nomearq+"!")
    return 0

def busca(n):
    if len(contatos)==0: return 6
    if len(n)<2: return 4
    termo=n[1]
    if (len(n)-2)>0:
        termosadd=len(n)-2
        for g in range(termosadd):
            termo=termo+n[g+2]
    chaves=list(contatos.keys())
    achados=0
    try: os.system("cls")
    except: os.system("clear")
    for h in chaves:
        if termo in h:
            achados+=1
            print(h+" -> "+contatos[h])
    if achados==0: return 7
    else: return 0

cmds={
    "search": busca,
    "add": add_contato,
    "import": importar,
    "export": exportar,
    "exit": exitfunc,
    "list": listagem
}

erros={
    1: "O arquivo informado nao existe...",
    2: "O arquivo importado nao possui 2 ou mais argumentos por linha...",
    3: "Contatos importados com sucesso!",
    4: "O comando nao apresenta a sintaxe correta...",
    5: "Contato adicionado/modificado com sucesso!",
    6: "Sua lista de contatos esta vazia!",
    7: "Nao foi encontrado nenhum contato com este termo de busca..."
}

def ask_input():
    n=input(">")
    l=n.split()
    return l

def constroi_menu():
    while True:
        try: os.system("cls")
        except: os.system("clear")
        print('''Bem-vindo a lista Telefonica
    Digite search (nome) para realizar uma busca por nome...
    Digite add (nome) (numero) para adicionar um novo contato...
    Digite import (arquivo.txt) para importar uma lista de contatos...
    Digite export (arquivo.txt) para exportar a lista atual para algum arquivo...
    Digite list (numero) para exibir uma lista de todos os contatos contendo x elementos por pagina...
    Digite exit para fechar o programa...''')
        n=ask_input()
        if n[0] in cmds.keys():
            resp=cmds[n[0]](n)
            if resp!=0:
                print(erros[resp])
        else:
            print("Nao foi possivel identificar um comando, por favor digite Enter e tente novamente...")
            temp=ask_input()
        print("Digite Enter para continuar...")
        temp=ask_input()



constroi_menu()