import sys
import os
import asyncio
import argparse
from p2p_blockchain.node import Node
#from p2p_blockchain.gui import BlockchainGUI

# Set up virtual environment path
venv_site_packages = os.path.join(os.getcwd(), 'venv', 'Lib', 'site-packages')
if venv_site_packages not in sys.path:
    sys.path.insert(0, venv_site_packages)

async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--node_id", type=str, required=True)
    parser.add_argument("--port", type=int, required=True)
    args = parser.parse_args()

    node = Node(args.node_id, args.port)

    await node.start()

if __name__ == "__main__":
    asyncio.run(main())