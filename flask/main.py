from flask import Flask
import random
testa_croce = ["🪙", "🪙"]

app = Flask(__name__)
lista_fatti = ["Elon Musk sostiene che i social network sono progettati per tenerci all'interno della piattaforma, in modo che trascorriamo il maggior tempo possibile a guardare contenuti.", 
            "Secondo uno studio condotto nel 2018, più del 50% delle persone di età compresa tra i 18 e i 34 anni si considera dipendente dal proprio smartphone.", 
            "I social network hanno aspetti positivi e negativi e dobbiamo essere consapevoli di entrambi quando usiamo queste piattaforme.", 
            "Lo studio della dipendenza tecnologica è una delle aree più rilevanti della ricerca scientifica moderna."]
risultato = ["Testa", "Croce"]


@app.route("/")
def index():
    return f'<h1>Ciao! In questa pagina puoi fare un sacco di cose!</h1><a href="/fatto_casuale">Vedi un fatto casuale!</a><br><a href="/lancia_moneta">Lancia una moneta!</a><br><a href="/password_casuale">Genera una password casuale!</a><br><a href="/giochino!">Gioca ad un giochino!!!!!!!!!</a>' 

@app.route("/fatto_casuale")
def facts():
    return f'<p>{random.choice(lista_fatti)}</p>'

@app.route("/lancia_moneta")
def lancio_moneta():
    return f'<p>Il risultato del lancio della moneta è: {random.choice(risultato)} {random.choice(testa_croce)} </p>'
    
@app.route("/password_casuale")
def password_casuale():
    return f'<a href="/8caratteri">8 caratteri</a><br><a href="/9caratteri">9 caratteri<a/><br><a href="/10caratteri">10 caratteri<a/><br><a href="/11caratteri">11 caratteri<a/><br><a href="/12caratteri">12 caratteri<a/><br><a href="/13caratteri">13 caratteri</a><br><a href="/14caratteri">14 caratteri<a/><br><a href="/15caratteri">15 caratteri<a/><br><a href="/16caratteri">16 caratteri</a><br><a href="/17caratteri">17 caratteri<a/><br><a href="/18caratteri">18 caratteri<a/><br><a href="/19caratteri">19 caratteri<a/><br><a href="/20caratteri">20 caratteri</a>'

@app.route("/<int:lunghezza>caratteri")
def genera_password(lunghezza):
    caratteri = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    password = ""
    for i in range(lunghezza):
        password += random.choice(caratteri)
    return f'<p>La tua password casuale di {lunghezza} caratteri è: {password}</p>'

@app.route("/giochino!")  
def giochino():
    return f'<h1>Primo indovinello</h1><a>Quanto fa 22 piu 85?</a><br><a href="/107">107</a><br><a href="/108">108</a><br><a href="/109">109</a>'
app.run(debug=True)


@app.route("/107")
def risposta1_corretta():
    return f'<h1>Corretto!</h1><a href="/secondo_indovinello">Vai al secondo indovinello</a>'
@app.route("/108")
def risposta1_sbagliata1():
    return f'<h1>Sbagliato!</h1><a href="/giochino!">Riprova</a>'
@app.route("/109")
def risposta1_sbagliata2():
    return f'<h1>Sbagliato!</h1><a href="/giochino!">Riprova</a>'