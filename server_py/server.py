
# server.py - Multithreaded TCP server in Python for EducaNet demo
# Usage: python server.py 0.0.0.0 5500
import socket, threading, json, os, sys

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'server_c', 'data')
os.makedirs(DATA_DIR, exist_ok=True)

def read_file(name):
    p = os.path.join(DATA_DIR, name)
    if not os.path.exists(p):
        return None
    with open(p, 'r', encoding='utf-8') as f:
        return f.read()

def handle_request(req_json):
    try:
        obj = json.loads(req_json)
    except:
        return json.dumps({"status":"error","msg":"invalid json"})
    action = obj.get('action')
    if action == 'listar_turmas':
        data = read_file('turmas.json') or '[]'
        return json.dumps({"status":"ok","turmas": json.loads(data)})
    if action == 'listar_alunos':
        data = read_file('alunos.json') or '[]'
        return json.dumps({"status":"ok","alunos": json.loads(data)})
    if action == 'listar_atividades':
        data = read_file('atividades.json') or '[]'
        return json.dumps({"status":"ok","atividades": json.loads(data)})
    if action == 'cadastrar_aluno':
        d = obj.get('data')
        if not d:
            return json.dumps({"status":"error","msg":"missing data"})
        # append naive
        p = os.path.join(DATA_DIR, 'alunos.json')
        arr = []
        if os.path.exists(p):
            try:
                arr = json.loads(open(p, 'r', encoding='utf-8').read())
            except:
                arr = []
        arr.append(d)
        open(p, 'w', encoding='utf-8').write(json.dumps(arr, ensure_ascii=False, indent=2))
        return json.dumps({"status":"ok","aluno":d})
    return json.dumps({"status":"error","msg":"acao desconhecida"})

def client_thread(conn, addr):
    try:
        data = conn.recv(8192).decode('utf-8')
        if not data:
            return
        resp = handle_request(data)
        conn.send(resp.encode('utf-8'))
    except Exception as e:
        try:
            conn.send(json.dumps({"status":"error","msg":str(e)}).encode('utf-8'))
        except:
            pass
    finally:
        conn.close()

def run(host='0.0.0.0', port=5500):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((host, port))
    s.listen(5)
    print(f"Servidor Python rodando em {host}:{port}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=client_thread, args=(conn, addr), daemon=True).start()

if __name__ == '__main__':
    h = sys.argv[1] if len(sys.argv)>1 else '0.0.0.0'
    p = int(sys.argv[2]) if len(sys.argv)>2 else 5500
    run(h,p)
