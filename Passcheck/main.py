# Este programa classifica senhas de acordo com a quantidade de padroes e sequencias comuns ele encontra
# Para uma senha ser considerada valida, a string precisa conter ao menos 8 caracteres. Destes, ao menos 1 caractere esecial, 1 numero e 1 letra maiuscula
# A string e restrita aos 127 caracteres codificados pela tabela ASCII

vulnerabilidades=[] # lista nao-essencial que guarda mensagens sobre quais vulnerabilidades uma senha tem

def ask_input(): # funcao que pede o input da string
    temp=input("Digite uma string para verificar viabilidade:> ")
    return temp

def verificar(n): # funcao principal na qual ocorre a verificacao da string
    chresp=(33,35,36,37,40,41,42,43,45,46,58,61,63,64,91,92,93,94,95,123,125,126) #tupla de codigos ascii de caracteres especiais permitidos
    chrprob=(32,34,38,39,44,47,59,60,62,96,124,127) #tupla de codigos ascii de caracteres proibidos
    pontos=0 # contador de pontuacao, quanto maior, mais viavel e a senha
    l=[ord(x) for x in n] # cria uma lista do mesmo tamanho da string, traduzindo caracteres em inteiros correspondentes na tabela ASCII
    lc=['']*(len(n)+2) # cria uma lista auxiliar vazia com duas casas a mais que a string para não incorrer em index not found...
    def clamp(pontos,var): # cria uma subfuncao que soma a pontuacao, de forma a nao admitir uma pontuacao negativa
        pontos+=var
        if pontos<0: pontos=0
        return pontos
    if n.isascii() and len(n)>=8:
        # primeira checagem: contagem individual casos invalidativos, contagem de numeros e chars especiais
        numros=0 # quantidade de numeros na string
        esps=0 # quantidade de caracteres especiais na string
        maius=0 # quantidade de caracteres maiusculos na string
        minusc=0 # quantidade de caracteres minusculos na string
        cont=0 # contador de indices para a estrutura do for
        for x in l: # percorre e identifica cada caractere da string de acordo com a tabela ascii
            if x<33 or x in chrprob:
                vulnerabilidades.append("Charactere ASCII proibido")
                return -1
            elif x<123 and x>96:
                minusc+=1
                lc[cont]='m'
            elif x <58 and x>47:
                numros+=1
                lc[cont]='n'
            elif x<91 and x>64:
                maius+=1
                lc[cont]='M'
            elif x in chresp:
                esps+=1
                lc[cont]='e'
            cont+=1
        if numros==0 or esps==0 or maius==0:
            vulnerabilidades.append("Nao ha numeros, caracteres especiais e/ou letras maiusculas")
            return -1 # caso nao haja numeros, especiais ou maiusculas, retornar invalido
        if l[0]<91 and l[0]>64 and maius==1:
            vulnerabilidades.append("Somente a primeira letra eh maiuscula")
            pontos+=1 # caso haja apenas uma maiuscula e ela estiver no inicio da string, a pontuacao é menor
        else: pontos+=maius+2
        pontos+=((esps-1)*2)
        pontos+=(len(n)-abs((maius+minusc)-(numros+esps))) #pontuacao base: numero de caracteres da senha, menos a diferença absoluta entre letras e numeros
        # segunda checagem, deteccao de sequencias e deducao de pontuacao
        cont=0
        while cont<len(n):
            if lc[cont] == lc[cont+1] and lc[cont]!= "e": # existe sequencia
                seq=1
                while True: # determinar o tamanho de uma sequencia de numeros ou letras
                    if lc[cont] == lc[cont+seq]:
                        diff=l[cont]-l[cont+seq]
                        if diff > -2 and diff < 2: # sequencia imediata encontrada
                            clamp(pontos,-1)
                            vulnerabilidades.append("Sequencia simples")
                        seq+=1
                    else: break
                if seq>=4 and lc[cont]=='n': # caso pelo menos 4 numeros seguidos
                    ano=((l[cont]-48)*1000)+((l[cont+1]-48)*100)+((l[cont+2]-48)*10)+(l[cont+3]-48)
                    if ano>1900 and ano<2100:
                        clamp(pontos,-4)
                        vulnerabilidades.append("Contem sequencia numerica que representa ano recente")
                        cont+=3
            cont+=1
        return pontos
    else: return -1

def resultado(pts):
    rslt=""
    if pts<0: rslt="Esta string nao possui elementos suficientes ou possui caracteres restritos."
    elif pts<4: rslt="Esta string seria um senha muito fraca :( - "
    elif pts<7: rslt="Esta string seria uma senha fraca :( - "
    elif pts<11: rslt="Esta string seria uma senha mediana :/ - "
    elif pts<15: rslt="Esta string seria uma senha forte :) - "
    else: rslt= "Esta string seria uma senha muito forte :) - "
    print(rslt,pts," pontos")
    if len(vulnerabilidades)==0:
        print("Nao foram detectadas vulnerabilidades nesta string, tais como sequencias obvias ou anos!")
    else:
        print("Imprimindo lista de vulnerabilidades:")
        print(vulnerabilidades)

temp=ask_input()
pts=verificar(temp)
resultado(pts)