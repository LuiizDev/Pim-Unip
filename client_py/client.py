
# client.py - Cliente Python simples (CLI) que envia requisições JSON ao servidor
import socket, json, argparse, sys

parser = argparse.ArgumentParser()
parser.add_argument('--host', required=True)
parser.add_argument('--port', type=int, default=5500)
args = parser.parse_args()

def send_req(req):
    s = socket.socket()
    try:
        s.connect((args.host, args.port))
        s.send(json.dumps(req).encode('utf-8'))
        r = s.recv(8192).decode('utf-8')
        s.close()
        try:
            return json.loads(r)
        except:
            return {"raw": r}
    except Exception as e:
        return {"error": str(e)}

def menu():
    print("=== EducaNet - Cliente ===")
    print("1) Listar turmas")
    print("2) Listar alunos")
    print("3) Listar atividades")
    print("4) Cadastrar aluno (demo)")
    print("0) Sair")
    while True:
        c = input("Escolha: ").strip()
        if c == '1':
            r = send_req({"action":"listar_turmas"})
            print("Resposta:", r)
        elif c == '2':
            r = send_req({"action":"listar_alunos"})
            print("Resposta:", r)
        elif c == '3':
            r = send_req({"action":"listar_atividades"})
            print("Resposta:", r)
        elif c == '4':
            id = input("ID do aluno: ")
            nome = input("Nome do aluno: ")
            r = send_req({"action":"cadastrar_aluno", "data":{"id":id,"nome":nome}})
            print("Resposta:", r)
        elif c == '0':
            print("Tchau")
            sys.exit(0)
        else:
            print("Opcao invalida")

if __name__ == '__main__':
    menu()
