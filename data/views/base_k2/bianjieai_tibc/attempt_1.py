import diagrams
from diagrams import Diagram
from diagrams.generic.blank import Blank
from diagrams.programming.flowchart import Action
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.network import Nginx
from diagrams.onprem.queue import RabbitMQ
from diagrams.saas.chat import Slack


class TIBCArchitecture(Diagram):
    title = "TIBC Cross-Chain Communication Architecture"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style = "filled"
        self.layout = "left_to_right"

    def build(self):
        # Layer 1: Host Environments (TICS 24)
        host_env = PostgreSQL("TICS 24 Host Environment\nmodule system, stores, ports, timestamps")
        host_env.labels = {
            "note": "Provable/key-value stores\nIdentifier/Path conventions\nException & event system\nData availability"
        }

        # Layer 2: Light Clients (TICS 2, 7, 8, 9)
        client_semantics = Blank("TICS 2 Client Semantics\nClientState, ConsensusState\nCreateClient / UpgradeClient")
        tendermint_client = Blank("TICS 7 Tendermint Client\nMerkle proofs, bisection verification")
        bsc_client = Blank("TICS 8 BSC Client\nparlia consensus, epoch-based validators")
        ethereum_client = Blank("TICS 9 Ethereum Client\nPoW validation, delayed acks")

        # Layer 3: Transport (TICS 4, 26)
        transport = Blank("TICS 4 Transport Semantics\nPort/Packet, exact-once delivery\ncommitments/acks/receipts/")
        routing = Blank("TICS 26 Packet Routing\nRouter registry, route sealing\nWhitelist with wildcard *")

        # Layer 4: Applications & Relayer
        nft_transfer = Blank("TICS 30 NFT Transfer\nCross-chain NFT escrow/mint\nHistory in class field path")
        relayer = Blank("TICS 18 Relayer Algorithm\nTwo threads: client updates + packet relay\npendingDatagrams, ClearPacket gating")

        # Subsystem containers
        self.subsystem_light_clients = self.add(Blank("Light Clients (TAO Layer)", container=True))
        self.subsystem_transport = self.add(Blank("Transport (TAO Layer)", container=True))
        self.subsystem_applications = self.add(Blank("Applications & Relayer", container=True))

        with self.subsystem_light_clients:
            client_semantics
            tendermint_client
            bsc_client
            ethereum_client
        with self.subsystem_transport:
            transport
            routing
        with self.subsystem_applications:
            nft_transfer
            relayer

        # Host environment shared across layers
        self.add_edge(host_env, client_semantics, label="provides")
        self.add_edge(host_env, transport, label="stores & ports")
        self.add_edge(host_env, relayer, label="events / timestamps")

        # Light client dependencies
        self.add_edge(client_semantics, tendermint_client, label="implements", dashed=True)
        self.add_edge(client_semantics, bsc_client, label="implements", dashed=True)
        self.add_edge(client_semantics, ethereum_client, label="implements", dashed=True)

        # Transport dependencies
        self.add_edge(client_semantics, transport, label="required", dashed=True)
        self.add_edge(transport, routing, label="routes via")
        self.add_edge(routing, tendermint_client, label="relay to", style="red")
        self.add_edge(routing, bsc_client, label="relay to", style="red")
        self.add_edge(routing, ethereum_client, label="relay to", style="red")

        # Application & relayer
        self.add_edge(transport, nft_transfer, label="supports")
        self.add_edge(transport, relayer, label="exposes pendingDatagrams")
        self.add_edge(relayer, client_semantics, label="updates", style="red")
        self.add_edge(relayer, tendermint_client, label="verifies headers", style="red")
        self.add_edge(relayer, bsc_client, label="verifies headers", style="red")
        self.add_edge(relayer, ethereum_client, label="verifies headers", style="red")

        # Bilingual note
        self.note = Action("zh: 跨链通信架构\nTICS 标准分层图")


TIBCArchitecture("tiibc_architecture", show=False)