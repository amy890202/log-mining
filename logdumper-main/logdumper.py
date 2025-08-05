#!/usr/bin/python3
import sshtunnel
import subprocess
import argparse
import os
import json

parser = argparse.ArgumentParser()
# static
parser.add_argument(
    "index",
    nargs=1,
    type=str,
)
parser.add_argument(
    "query",
    nargs=1,
    type=str,
)
parser.add_argument(
    "output",
    nargs='?',
    type=str,
    default="log",
    help="name of log file, default 'log'"
)
# optional
parser.add_argument(
    "-lp", "--local_bind_port",
    nargs='?',
    type=int,
    help="local binding port, default 9200"
)
parser.add_argument(
    "-li", "--limit",
    nargs='?',
    type=int,
    help="number of entries per operation, default 10000"
)
parser.add_argument(
    "-s", "--size",
    nargs='?',
    type=int,
    help="number of entries you want to fetch"
)
parser.add_argument(
    "-j", '--json',
    nargs='?',
    const=True,
    help='Output to json format'
)
args = parser.parse_args()
print(args)

INDEX = args.index[0]
QUERY = args.query[0]
OUTPUT = args.output
local_bind_port = args.local_bind_port if args.local_bind_port else 9200
remote_bind_port = 9200
SERVER = f'127.0.0.1:{local_bind_port}'

if os.path.isfile(OUTPUT):
    print(f'Output file \'{OUTPUT}\' already exists.\n')
    exit(0)

# 從環境變數讀取 SSH 連線資訊
SSH_HOST = os.getenv('SSH_HOST', 'example.ssh.server')
SSH_USERNAME = os.getenv('SSH_USERNAME')
SSH_PASSWORD = os.getenv('SSH_PASSWORD')

if not SSH_USERNAME or not SSH_PASSWORD:
    print("Please set SSH_USERNAME and SSH_PASSWORD environment variables.")
    exit(1)

print('[*] Creating SSH tunnel ...\n')
try:
    server = sshtunnel.SSHTunnelForwarder(
        SSH_HOST,
        ssh_username=SSH_USERNAME,
        ssh_password=SSH_PASSWORD,
        remote_bind_address=("10.0.0.1", remote_bind_port),
        local_bind_address=('127.0.0.1', local_bind_port)
    )
    server.start()
    print(f'[*] Tunnel [ 127.0.0.1:{local_bind_port} ] <== ( {SSH_HOST} ) ==> [ 10.0.0.1:9200 ] established.\n')
except Exception as e:
    print(f'[*] Failed to establish SSH tunnel: {e}\n')
    exit(1)

print('[*] Start dumping logs ...\n')

# elasticdump header 參數從環境變數讀取
PROXY_USER = os.getenv('PROXY_USER', 'siwatch_admin')
PROXY_ROLES = os.getenv('PROXY_ROLES', 'sw_admin')
FORWARDED_FOR = os.getenv('FORWARDED_FOR', '127.0.0.1')

headers = {
    "x-proxy-user": PROXY_USER,
    "x-proxy-roles": PROXY_ROLES,
    "x-forwarded-for": FORWARDED_FOR
}
headers_json = json.dumps(headers)

cmd = f'NODE_TLS_REJECT_UNAUTHORIZED=0 elasticdump --headers=\'{headers_json}\' --input="https://{SERVER}/{INDEX}" --output="{OUTPUT}" --type=data --searchBody="@{QUERY}"'

if args.limit:
    cmd += f' --limit={args.limit}'
else:
    cmd += f' --limit=10000'
if args.size:
    cmd += f' --size={args.size}'

p = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
for line in iter(p.stdout.readline, b''):
    print(line.rstrip().decode())

if args.json:
    jd = []
    with open(OUTPUT, 'r') as f:
        for line in f:
            jd.append(json.loads(line))
    with open(f'{OUTPUT}.json', 'w') as f:
        json.dump(jd, f, indent=4)
    os.remove(OUTPUT)

print('\n[*] Done.')

server.stop()
