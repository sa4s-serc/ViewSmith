from diagrams import Diagram, Cluster
from diagrams.programming.flowchart import Process, Decision, StartEnd
from diagrams.generic.database import Database
from diagrams.onprem.queue import Queue
from diagrams.onprem.network import Firewall

with Diagram("TIBC (Terse Inter-Blockchain Communication) Architecture", show_keys=False, direction="TB"):

    # Layer 1: Core Transport & Semantics
    with Cluster("Core Transport & Semantics (TIBC/TAO)", fillcolor="lightblue", strokecolor="steelblue"):
        tics_002 = Process("Client Semantics (TICS-002)")
        tics_004 = Process("Port & Packet Semantics (TICS-004)")
        tics_024 = Process("Host Environments (TICS-024)")
        tics_026 = Process("Packet Routing (TICS-026)")
        
        tics_002 >> tics_004
        tics_004 >> tics_024
        tics_026 >> tics_002

    # Layer 2: Client Verification
    with Cluster("Client Verification (TIBC/TAO - Instantiation)", fillcolor="lightgreen", strokecolor="darkgreen"):
        tm_client = Process("Tendermint Client (TICS-007)")
        bsc_client = Process("BSC Client (TICS-008)")
        eth_client = Process("Ethereum Client (TICS-009)")
        consensus_state = Database("ConsensusState / CommitmentRoot")
        
        tm_client >> consensus_state
        bsc_client >> consensus_state
        eth_client >> consensus_state

    # Layer 3: Relayer Logic
    with Cluster("Relayer Logic (TIBC/APP)", fillcolor="lightyellow", strokecolor="orange"):
        relayer_update = Process("Thread 1: UpdateClient")
        relayer_pending = Process("Thread 2: PendingDatagrams")
        event_store = Database("Transaction Logs (Event Sourcing)")
        router = Process("Router Struct (TICS-026)")
        
        relayer_update >> consensus_state
        relayer_pending >> event_store
        event_store >> relayer_pending
        relayer_pending >> router
        router >> tics_026

    # Layer 4: Application
    with Cluster("Application Layer (TIBC/APP)", fillcolor="lightcoral", strokecolor="crimson"):
        nft_app = Process("NFT Transfer (TICS-030)")
        app_logic = Process("Business Logic")
        
        router >> app_logic
        app_logic >> nft_app

    # External Chains (Heterogeneous)
    with Cluster("Heterogeneous Chains", fillcolor="white", strokecolor="gray"):
        chain_tendermint = Process("Chain A (Tendermint)")
        chain_bsc = Process("Chain B (PoA/Parlia)")
        chain_eth = Process("Chain C (PoW/Ethash)")
        
        chain_tendermint >> tm_client
        chain_bsc >> bsc_client
        chain_eth >> eth_client

    # Security & Cleanup
    with Cluster("Security & Maintenance", fillcolor="white", strokecolor="gray"):
        security_layer = Firewall("Light Client Verification")
        cleanup_process = Process("CleanPacket (State Cleanup)")
        
        security_layer >> consensus_state
        cleanup_process >> tics_004

    # Connecting Relayer to Chains
    relayer_pending >> chain_tendermint
    relayer_pending >> chain_bsc
    relayer_pending >> chain_eth

    # Connecting App to Chains via Router
    nft_app >> router