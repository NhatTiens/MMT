#
# Copyright (C) 2025 pdnguyen of HCMC University of Technology VNU-HCM.
# All rights reserved.
# This file is part of the CO3093/CO3094 course.
#
# WeApRous simplified backend for testing HTML serving (index + login)
#

import socket
import threading
import argparse

from .response import *
from .httpadapter import HttpAdapter
from .dictionary import CaseInsensitiveDict

def handle_client(ip, port, conn, addr, routes):
    """
    Initializes an HttpAdapter instance and delegates the client handling logic to it.
    """
    daemon = HttpAdapter(ip, port, conn, addr, routes)
    daemon.handle_client(conn, addr, routes)


def run_backend(ip, port, routes):
    """
    Simplified backend server that listens for incoming HTTP connections
    and delegates each to HttpAdapter using threading.
    """
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        server.bind((ip, port))
        server.listen(10)
        print("[Backend] Listening on port {}".format(port))

        while True:
            conn, addr = server.accept()
            print("[Backend] Incoming connection from {}".format(addr))
            
            # Mỗi client chạy trên 1 thread riêng
            client_thread = threading.Thread(target=handle_client, args=(ip, port, conn, addr, routes))
            client_thread.daemon = True
            client_thread.start()

    except socket.error as e:
        print("[Backend] Socket error: {}".format(e))
    finally:
        server.close()


def create_backend(ip, port, routes={}):
    """
    Entry point for creating and running the backend server.
    """
    run_backend(ip, port, routes)
