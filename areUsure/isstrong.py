import string 


#verifica se a senha dada está na lista(o arquivo de texto) das senhas mais comuns 
def checa_senhas_comuns(senha):
    with open('10-million-passwords.txt', 'r') as f:
        comum = f.read().splitlines()
    if senha in comum:
        return True
    return False

def a_senha_eh_forte(senha):
    media = 0
    tamanho = len(senha)
    
    maiscula = any(c.isupper() for c in senha)
    minuscula = any(c.islower() for c in senha)
    caractere_especial = any(c in string.punctuation for c in senha)
    numero = any(c.isdigit() for c in senha)
    
    caracteres = [maiscula, minuscula, caractere_especial, numero]
    
    if tamanho > 8:
        media += 1
    if tamanho > 12:
        media += 1
    if tamanho > 17:
        media += 1
    if tamanho > 20:
        media += 1
        
    media += sum(caracteres) - 1
    
    if media < 4:
        return "Senha fraca", media
    elif media == 4:
        return "Senha média", media
    elif 4 < media < 6:
        return "Senha boa", media
    else:
        return "Senha forte", media
    
def feedback_senha(senha):
    if checa_senhas_comuns(senha):
        return "Senha muito comum. Crie uma senha mais forte"
    
    
    forca, media = a_senha_eh_forte(senha)
    
    feedback = f"Senha é {forca} (Pontuação: {media}/7)\n"
    
    if media < 4:
        feedback += "Dicas para melhorar sua senha:\n"
        if len(senha) <= 8:
            feedback += "Aumente o tamanho da senha para mais de 8 caracteres.\n"
        if not any(c.isupper() for c in senha):
            feedback += "Adicione alguma letra maiuscula\n"
        if not any(c.islower() for c in senha):
            feedback += "Adicione alguma letra minuscula\n"
        if not any(c in string.punctuation for c in senha):
            feedback += "Adicione algum caractere especial\n"
        if not any(c.isdigit() for c in senha):
            feedback += "Adicione algum numero\n"
        
    return feedback

senha = input("Informe sua senha para avaliarmos: \n")
print(feedback_senha(senha))