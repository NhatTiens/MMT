import socket
import threading
from .response import *
from .httpadapter import HttpAdapter
from .dictionary import CaseInsensitiveDict

def forward_request(host, port, request):
    """Forward HTTP request đến backend server"""
    backend = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        backend.connect((host, port))
        backend.sendall(request.encode())
        response = b""
        while True:
            chunk = backend.recv(4096)
            if not chunk:
                break
            response += chunk
        return response
    except socket.error as e:
        print("[Proxy] Socket error: {}".format(e))
        return (
            "HTTP/1.1 404 Not Found\r\n"
            "Content-Type: text/plain\r\n"
            "Content-Length: 13\r\n"
            "\r\n"
            "404 Not Found"
        ).encode("utf-8")
    finally:
        backend.close()

def resolve_routing_policy(hostname, routes):
    """
    Handles an routing policy to return the matching proxy_pass.
    It determines the target backend to forward the request to.

    :params host (str): IP address of the request target server.
    :params port (int): port number of the request target server.
    :params routes (dict): dictionary mapping hostnames and location.
    """

    print(hostname)
    proxy_map, policy = routes.get(hostname,('127.0.0.1:9000','round-robin'))
    print (proxy_map)
    print (policy)

    proxy_host = ''
    proxy_port = '9000'
    if isinstance(proxy_map, list):
        if len(proxy_map) == 0:
            print("[Proxy] Emtpy resolved routing of hostname {}".format(hostname))
            print ("Empty proxy_map result")
            # TODO: implement the error handling for non mapped host
            #       the policy is design by team, but it can be 
            #       basic default host in your self-defined system
            # Use a dummy host to raise an invalid connection
            proxy_host = '127.0.0.1'
            proxy_port = '9000'
        elif len(value) == 1:
            proxy_host, proxy_port = proxy_map[0].split(":", 2)
        #elif: # apply the policy handling 
        #   proxy_map
        #   policy
        else:
            # Out-of-handle mapped host
            proxy_host = '127.0.0.1'
            proxy_port = '9000'
    else:
        print("[Proxy] resolve route of hostname {} is a singulair to".format(hostname))
        proxy_host, proxy_port = proxy_map.split(":", 2)

    return proxy_host, proxy_port

def handle_client(ip, port, conn, addr):
    """Nhận request từ browser → forward đến backend"""
    request = conn.recv(1024).decode()

    print("[Proxy] New request from {}".format(addr))
    print("[Proxy] Forwarding to backend 127.0.0.1:9000")

    response = forward_request("127.0.0.1", 9000, request)
    conn.sendall(response)
    conn.close()


def run_proxy(ip, port):
    """Chạy proxy đơn giản chỉ chuyển request đến backend"""
    proxy = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        proxy.bind((ip, port))
        proxy.listen(10)
        print("[Proxy] Listening on {}:{}".format(ip, port))
        while True:
            conn, addr = proxy.accept()
            thread = threading.Thread(target=handle_client, args=(ip, port, conn, addr))
            thread.daemon = True
            thread.start()
    except socket.error as e:
        print("[Proxy] Socket error: {}".format(e))
    finally:
        proxy.close()


def create_proxy(ip, port, routes=None):
    run_proxy(ip, port)
