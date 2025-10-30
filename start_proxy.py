#
# start_proxy.py (simplified reverse proxy)
#
# Compatible with simplified daemon/proxy.py
# Purpose: forward browser requests on port 8080 → backend port 9000
#

import argparse
from daemon import create_proxy

PROXY_PORT = 8080

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="Proxy",
        description="Start the simple reverse proxy server",
        epilog="WeApRous simplified proxy"
    )
    parser.add_argument(
        "--server-ip",
        type=str,
        default="0.0.0.0",
        help="IP address to bind the proxy (default: 0.0.0.0)"
    )
    parser.add_argument(
        "--server-port",
        type=int,
        default=PROXY_PORT,
        help=f"Port number to bind the proxy (default: {PROXY_PORT})"
    )

    args = parser.parse_args()
    ip = args.server_ip
    port = args.server_port

    print("[Proxy] Starting simple reverse proxy...")
    create_proxy(ip, port, routes={})
