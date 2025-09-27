from random import randint

inicio = 0 

while inicio==0:
    jugador=input("escoje entre Piedra(R),papel(P), y tijera(T)")
    
    if jugador=="R":
        eleccion="🪨"
        inicio=1
        
    elif jugador=="p":
        eleccion=="📄"
        inicio=1
        
    elif jugador=="T":
        eleccion=="✂️"
        inicio=1
        
    else:
        print("Haz ingresado el cuando mal,vuelve a escojer")
        
computadora=randint(1,3)

if computadora==1:
    eleccion1="🪨"
elif computadora==2:
    eleccion1="📄"
else:
    eleccion1="✂️"
    
if eleccion=="🪨" and eleccion1=="🪨":
    print("has empatado")
elif eleccion=="🪨" and eleccion1=="📄":
    print("has perdido")
elif eleccion=="🪨" and eleccion1=="✂️":
    print("has gandado")
elif eleccion=="📄" and eleccion1=="📄":
    print("has empatado")
elif eleccion=="📄" and eleccion1=="🪨":
    print("has ganado")
elif eleccion=="📄" and eleccion1=="✂️":
    print("has perdido")
elif eleccion=="✂️" and eleccion1=="✂️":
    print ("has empatado")
elif eleccion=="✂️" and eleccion1=="🪨":
    print("has perdido")
elif eleccion=="✂️" and eleccion1=="📄":
    print("has ganado")
