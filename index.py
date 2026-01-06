import pyodbc
import random
from datetime import date

def cadastrar_venda():
    codigo = ''.join(random.choices('0123456789', k=4))
    cliente = input("Nome do cliente: ")
    produto = input("Produto vendido: ")
    data = date.today()
    preco = float(input("Preco: "))
    qtd = int(input("Quantidade: "))
    comando = f"""INSERT INTO Vendas(id, cliente, produto, data_venda, preco, quantidade)
	            VALUES ({codigo}, '{cliente}', '{produto}', '{data}', {preco}, {qtd})"""
    return cursor.execute(comando)

def deletar_venda():
    code = int(input("Digite o codigo da compra: "))
    cursor.execute(f"SELECT id FROM Vendas WHERE id = {code}")
    linha = cursor.fetchone()
    if linha:
        comando = f"DELETE FROM Vendas WHERE id = {code}"
        return cursor.execute(comando)
    else:
        print("Codigo de venda nao existente")

cntrl = 0
active = True
conn = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=Vitor;"
    "Database=SyphonSQL"
)
print("Coneccion suscesfull")
cursor = conn.cursor()

while active:
    print("Selecione uma opcao:\n"
    "1 - cadastrar venda\n"
    "2 - ver lista de vendas\n"
    "3 - remover venda\n"
    "4 - fechar programa")
    cntrl = int(input())
    match cntrl:
        case 1:
            cadastrar_venda()
            cursor.commit()
            print("Venda cadastrada com sucesso!!!")
        case 2:
            cursor.execute("SELECT * FROM Vendas")
            for linha in cursor.fetchall():
                print(linha)
            cursor.commit()  
        case 3:
            deletar_venda()
            cursor.commit()
            print("Venda excluida com sucesso!!!")
        case 4:
            print("Fechando programa...")
            active = False