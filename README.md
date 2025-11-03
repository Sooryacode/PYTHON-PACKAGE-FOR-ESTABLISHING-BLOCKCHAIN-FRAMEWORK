Blockchain-Based P2P System with Leader Election and Smart Contracts

Overview:
This project is a Python-based peer-to-peer (P2P) blockchain network featuring:
- WebSocket-based real-time communication
- Leader election via random number and mean calculation
- Temporary ledger handling per node
- Smart contract triggers for automated elections
- Support for legacy systems (terminal + GUI compatibility)



Software Requirements:
- Python 3.9 or higher
- Libraries (install with `pip install -r requirements.txt`):
  - websockets
  - asyncio
  - PySimpleGUI
  - json
  - random
  - threading
  - time
  - os
  - csv
  - datetime

A `requirements.txt` file should be included with all necessary dependencies.


Hardware Requirements:
- Minimum Dual-core CPU
- At least 4 GB RAM
- 500 MB free disk space
- Stable internet (for multi-node testing across devices)


How to Run the Project:
1. Install Dependencies
pip install -r requirements.txt


2. Project Structure
<pre>
p2p_blockchain
  ├── blockchain.py 
  ├── election.py 
  ├── gui.py 
  ├── ledger.py 
  ├── main.py 
  ├── networking.py 
  ├── node.py 
  ├── smartcontracts.py 

main.py
nodes.csv
</pre>

3. Run a Node
Run a node from the terminal:
python main.py --node_id node1 --port 5001

Replace `node1` and `5001` with a unique ID and available port for each node.

4. Add More Nodes
Edit `nodes.csv` with entries like:

localhost:5001
localhost:5002
localhost:5003
192.168.0.101:5004
192.168.0.102:5005
192.168.0.103:5006


Core Functionalities:
- Real-time P2P communication using WebSockets
- Leader election based on mean proximity
- Transaction handling and validation
- Smart contracts to auto-trigger elections
- Modular codebase for easy upgrades
