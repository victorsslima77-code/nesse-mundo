import json,re,difflib,unicodedata
T="""Neste mundo, todo mundo nasce com um seletor de velocidade no cinto. Gira, e o número que cai é a sua velocidade. Todo mundo gira, menos eu. O meu está travado no 1 desde que eu nasci. Mas uma pessoa sempre espera por mim. Eu nunca entendi por quê. Na escola, o máximo é 3. Os professores ajustam na entrada. Mas no último dia de aula, o 10 é liberado. Meu nome é Léo. E eu giro meu seletor mil vezes por dia. Nunca sai do 1. De tanto girar, minhas mãos ficaram fortes. Fortes demais. Léo, abre os potes! Minha mãe pede. Todos: picles, geleia, até o pote de prego. Na saída, a turma vira um risco de vento. Tchau, tartaruga! Só o Tobias, meu irmãozinho, fica. Também no 1. Sempre do meu lado. Você não queria ser rápido, Tobias? Ele só sorri e segura a minha mão. Último dia. O sinal toca. A cidade inteira gira pro 10. VUM! Mil crianças disparam pela avenida, direto pra ponte do rio. Mas a ponte levadiça tá subindo. E no 10, ninguém consegue parar. Aí o Tobias solta a minha mão. E gira o seletor dele. Clique. 10. Ele nunca foi lento. Todo dia, ele girava pro 1 só pra andar comigo. Ele passa na frente de todo mundo gritando: Para! A ponte! A turma freia na beirada. Mas o Tobias não. Ele escorrega e despenca lá de cima. E eu, no 1, nunca vou chegar. Eu agarro o meu seletor. É só um pote, Léo. Um pote gigante. Giro. Giro. CRAC! A trava quebra. 10. 11. 12. FUUUM! Peguei o Tobias no ar, a um palmo da água. Dessa vez, eu cheguei primeiro. E eu ainda abro os potes.""".split()
W=json.load(open('work/raw.json'))
n=lambda s:re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
A=[n(x) for x in T];B=[n(w['w']) for w in W]
out=[None]*len(T); pares=0
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
    if op=='equal':
        for k in range(i2-i1): out[i1+k]=[W[j1+k]['s'],W[j1+k]['e']]; pares+=1
    elif op=='replace':
        s,e=W[j1]['s'],W[j2-1]['e']; L=[max(1,len(A[k])) for k in range(i1,i2)]; t=s
        if i2-i1==j2-j1:
            for k in range(i2-i1): out[i1+k]=[W[j1+k]['s'],W[j1+k]['e']]
        else:
            for k,l in zip(range(i1,i2),L): d=(e-s)*l/sum(L); out[k]=[t,t+d]; t+=d
for k in range(len(T)):
    if out[k] is None: p=out[k-1][1]; q=next(o for o in out[k+1:] if o)[0]; out[k]=[p,max(q,p+.05)]
json.dump([dict(w=w,s=round(o[0],3),e=round(o[1],3)) for w,o in zip(T,out)],open('work/words.json','w'),ensure_ascii=False)
print(f'{pares}/{len(T)} iguais'); print(' '.join(f'{w}@{o[0]:.2f}' for w,o in zip(T,out)))
