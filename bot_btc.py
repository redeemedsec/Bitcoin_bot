import ssl
import websocket
import json
import bitstamp.client
import credenciais

def cliente():
    return bitstamp.client.Trading(
    username = credenciais.USERNAME, key = credenciais.KEY, secret = credenciais
    )

def comprar():
    trading_client = client()
    trading_client.buy_market_order(quantidade)


def vender():
    trading_client = client()
    trading_client.sell_market_order(quantidade)

def ao_abrir(ws):
    print("conexao aberta")

    json_subscribe = ws.send("""
{
    "event": "bts:subscribe",
    "data": {
        "channel": "live_trades_btcusd"
    }
}
    """)

def ao_fechar(ws, close_status_code, close_msg):
    print("conexao fechada")

def ao_receber_mensagem(ws, mensagem):
    mensagem = json.loads(mensagem)
    price = mensagem["data"]["price"]
    print(price)

    if price > 80000:
        vender()
    elif price < 60000:
        comprar()
    else:
        print("aguardando momento ideal")

def erro(ws, erro):
    print(erro)



if __name__ == "__main__":
    websocket.enableTrace(False)

    ws = websocket.WebSocketApp(
        "wss://ws.bitstamp.net.",
        on_open=ao_abrir,
        on_message=ao_receber_mensagem,
        on_error=erro,
        on_close=ao_fechar
    )

    ws.run_forever(sslopt={"cert_reqs": ssl.CERT_NONE})