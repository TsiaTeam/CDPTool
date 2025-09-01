import json
import httpx
import websocket
import sys

def wsConnect():
    rsp = httpx.get(url='http://127.0.0.1:2333/json').text
    for i in json.loads(rsp):
        if 'page' == i['type'] and 'DevTools' not in i['title']:
            return websocket.create_connection(i['webSocketDebuggerUrl'])

def getCallFrameId():
    conn = wsConnect()
    command = {
        'method': 'Debugger.enable',
        'id': 1
    }
    exeCdp(conn, command)
    while True:
        response = json.loads(conn.recv())
        if "method" in response and response["method"] == "Debugger.paused":
            conn.close()
            return response["params"]["callFrames"][0]["callFrameId"]
        
def getResult(callFrameId, expression):
    conn = wsConnect()
    command = {
        'method': 'Debugger.evaluateOnCallFrame',
        'id': 2,
        'params': {
            'callFrameId': callFrameId,
            'expression': expression,
            'objectGroup': 'console',
            'includeCommandLineAPI': True,
            'generatePreview': True,
            'returnByValue': False,
            'silent': False
        }
    }
    rsp = exeCdp(conn, command)
    conn.close()
    return rsp


def exeCdp(conn: websocket, command: dict):
    conn.send(json.dumps(command))
    return json.loads(conn.recv())

def main():
    expression = sys.argv[1]
    print(expression)
    callFrameId = getCallFrameId()
    result = getResult(callFrameId, expression)['result']['result']['preview']['properties']
    for i in result:
        if i['name'] == 'message':
            print(i['value'])

if __name__ == '__main__':
    main()

