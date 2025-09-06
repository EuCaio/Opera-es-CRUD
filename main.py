from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["lidb"]
users = db["users"]

def criar_usuario(nome, idade):
    usuario = {"nome": nome, "idade": idade}
    resultado = users.insert_one(usuario)
    print(f"Usuario criado com id: {resultado.inserted_id}")

def listar_usuarios():
    print("Lista de Usuários")
    for user in users.find():
        print(user)

def buscar_usuario(nome):
    user = users.find_one({"nome": nome})
    if user:
        print("Usuário encontrado:", user)
    else:
        print("Usuário não encontrado.")

def atualizar_usuario(nome, nova_idade):
    resultado = users.update_one({"nome": nome}, {"$set": {"idade": nova_idade}})
    if resultado.matched_count > 0:
        print(f"Usuário {nome} atualizado para idade {nova_idade}.")
    else:
        print("Usuário não encontrado para atualização.")

def deletar_usuario(nome):
    resultado = users.delete_one({"nome": nome})
    if resultado.deleted_count > 0:
        print(f"Usuário {nome} deletado com sucesso.")
    else:
        print("Usuário não encontrado para exclusão.")



if __name__ == "__main__":

    criar_usuario("Caio", 30)
    criar_usuario("Rodrigo", 20)

    listar_usuarios()

    buscar_usuario("Caio")

    atualizar_usuario("Caio", 26)

    deletar_usuario("Rodrigo")

    listar_usuarios()