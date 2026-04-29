import json
from bottle import run, post, request, response, get

mis_elementos= [10,20,30]

@get('/elementos')
def ver_lista():
    return {"lista_actual": mis_elementos}

@post('/inserta')
def inserta():
    data = request.json
    elemento = data.get('elemento')
    if elemento is  None:
        response.status = 400
        return json.dumps({'error': 'No se ha proporcionado un elemento válido'})
    
    if elemento not in mis_elementos:
        mis_elementos.append(elemento)
    
    return {"mis_elementos": mis_elementos}

#Invoke-RestMethod -Uri "http://localhost:8086/inserta" -Method Post -ContentType "application/json" -Body '{"elemento": 50}' comando para añadir un elemento a la lista desde PowerShell

if __name__ == '__main__':
    run(host='localhost', port=8086, debug=True)