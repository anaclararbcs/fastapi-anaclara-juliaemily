@app.get("/aluno")
def get_aluno():
    return{"/"}

@app.get("/aluno/{nome_aluno}")
def get_aluno_by_name(nome_aluno: str):
    return{"o nome do aluno é:" nome_aluno}