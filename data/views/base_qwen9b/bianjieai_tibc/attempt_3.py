from diagrams import Diagram, Cluster, Edge
from diagrams.programming.flowchart import Process, Decision, StartEnd
from diagrams.programming.language import Python
from diagrams.generic.database import Database
from diagrams.onprem.network import Firewall, Router as NetworkRouter
from diagrams.onprem.queue import Queue

with Diagram("TIBC (Terse Inter-Blockchain Communication) Architecture", show_keys=True, direction="TB", rankdir="TB"):

    # Define Styles
    style_core = {"fillcolor": "lightblue", "strokecolor": "steelblue", "strokestyle": "solid"}
    style_client = {"fillcolor": "lightgreen", "strokecolor": "darkgreen", "strokestyle": "solid"}
    style_relayer = {"fillcolor": "lightyellow", "strokecolor": "orange", "strokestyle": "solid"}
    style_app = {"fillcolor": "lightcoral", "strokecolor": "crimson", "strokestyle": "solid"}
    style_chain = {"fillcolor": "white", "strokecolor": "gray", "strokestyle": "dashed"}
    style_security = {"fillcolor": "white", "strokecolor": "gray", "strokestyle": "dotted"}

    # Layer 1: Core Transport & Semantics
    with Cluster("Layer 1: Core Transport & Semantics (TIBC/TAO)", **style_core):
        tics_002 = Process("Client Semantics (TICS-002)", **style_core)
        tics_004 = Process("Port & Packet Semantics (TICS-004)", **style_core)
        tics_024 = Process("Host Environments (TICS-024)", **style_core)
        tics_026_core = Process("Packet Routing (TICS-026)", **style_core)
        
        # Internal Flow: Semantics define the base, Ports manage the packet lifecycle, Hosts execute, Router dispatches
        tics_002 >> tics_004
        tics_004 >> tics_026_core
        tics_026_core >> tics_024

    # Layer 2: Client Verification
    with Cluster("Layer 2: Client Verification (TIBC/TAO - Instantiation)", **style_client):
        tm_client = Process("Tendermint Client (TICS-007)", **style_client)
        bsc_client = Process("BSC Client (TICS-008)", **style_client)
        eth_client = Process("Ethereum Client (TICS-009)", **style_client)
        consensus_state = Database("ConsensusState / CommitmentRoot", **style_client)
        
        # Clients all verify against the same logical state structure
        tm_client >> consensus_state
        bsc_client >> consensus_state
        eth_client >> consensus_state
        
        # Security Layer (Light Client Verification)
        security_layer = Firewall("Light Client Verification", **style_security)
        security_layer >> consensus_state

    # Layer 3: Relayer Logic
    with Cluster("Layer 3: Relayer Logic (TIBC/APP)", **style_relayer):
        relayer_update = Process("Thread 1: UpdateClient", **style_relayer)
        relayer_pending = Process("Thread 2: PendingDatagrams", **style_relayer)
        event_store = Queue("Transaction Logs (Event Sourcing)", **style_relayer)
        tics_026_relayer = Process("Router Struct (TICS-026)", **style_relayer)
        clean_packet = Process("CleanPacket (State Cleanup)", **style_relayer)
        
        # Relayer internal flow
        relayer_update >> consensus_state
        relayer_pending >> event_store
        event_store >> relayer_pending
        relayer_pending >> tics_026_relayer
        
        # Cleanup logic
        clean_packet >> tics_004

    # Layer 4: Application Layer
    with Cluster("Layer 4: Application Layer (TIBC/APP)", **style_app):
        app_logic = Process("Business Logic", **style_app)
        nft_app = Process("NFT Transfer (TICS-030)", **style_app)
        
        # Routing directs packets to specific apps
        tics_026_relayer >> app_logic
        app_logic >> nft_app

    # External Chains (Heterogeneous)
    with Cluster("Heterogeneous Chains", **style_chain):
        chain_tendermint = Process("Chain A (Tendermint)", **style_chain)
        chain_bsc = Process("Chain B (PoA/Parlia)", **style_chain)
        chain_eth = Process("Chain C (PoW/Ethash)", **style_chain)
        
        # Chains feed into their respective clients
        chain_tendermint >> tm_client
        chain_bsc >> bsc_client
        chain_eth >> eth_client

    # External Relayer & Network
    with Cluster("External Relayer & Network", **style_chain):
        external_relayer = Process("External Relayer", **style_chain)
        network_router = NetworkRouter("Network Router (TICS-026)", **style_chain)
        
        # Relayer connects to chains
        external_relayer >> chain_tendermint
        external_relayer >> chain_bsc
        external_relayer >> chain_eth
        
        # Relayer also connects to the core routing logic
        external_relayer >> tics_026_relayer

    # Cross-layer Connections
    # Security also interacts with the cleanup process to ensure integrity
    Edge.from_node(security_layer).to_node(clean_packet)
    
    # Data flow from Host Environment back to Host for packet execution
    tics_024 >> external_relayer