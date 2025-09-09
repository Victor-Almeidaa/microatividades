# Definição da função
def loginUsuario(perfil):
    # Converter o valor do parâmetro para letras minúsculas
    if perfil.lower() == "admin":
        print("Bem-vindo, Administrador")
    else:
        print("Bem-vindo, Usuário")

# Chamadas da função com diferentes valores
loginUsuario("Admin")
loginUsuario("admin")
loginUsuario("User")
loginUsuario("usuário")
