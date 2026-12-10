import diagrams
from diagrams import Diagram, Edge
from diagrams.generic.blank import Blank
from diagrams.programming.flowchart import Action

DIAGRAM_TYPE = "TIBC Specification Repository - Layered Architecture"


class TIBCArchitecture(Diagram):
    title = "TIBC Cross-Chain Communication Architecture"
    graph_attr = {
        "rankdir": "TB",
        "splines": "true",
        "nodesep": "0.5",
        "ranksep": "0.7",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.style = "filled"
        self.layout = "top_down"

    def build(self):
        # Layer 0: Repository / Host Environments (TICS 24)
        host_env = Blank(
            "TICS 24 Host Environment\nmodule system | provable/key-value stores\nIdentifier/Path conventions\nException & event system | data availability"
        )
        host_env.labels = {
            "note": "Every chain implements this contract\nstores: commitments/ acks/ receipts/\nport binding | consensus introspection | timestamps"
        }

        # Layer 1: Light Client Standards (TAO Layer)
        client_semantics = Blank(
            "TICS 2 Client Semantics\nClientState | ConsensusState\nCreateClient | UpgradeClient | RegisterRelayer"
        )
        tendermint_client = Blank(
            "TICS 7 Tendermint Client\nMerkle proofs | bisection verification\nFork detection"
        )
        bsc_client = Blank(
            "TICS 8 BSC Client\nEthereum-like headers | parlia consensus\n200-block epochs | inturn/noTurn"
        )
        ethereum_client = Blank(
            "TICS 9 Ethereum Client\nPoW validation | fork handling\nDelayed acks | finality thresholds"
        )

        # Layer 2: Transport Semantics (TAO Layer)
        transport = Blank(
            "TICS 4 Transport Semantics\nPort (FT/NFT/SERVICE/CONTRACT) | Packet\nExact-once delivery\ngoverned by nextSequenceSend counters"
        )
        routing = Blank(
            "TICS 26 Packet Routing\nTIBCModule callbacks\nRouter registry (sealed)\nWhitelist with wildcard '*'"
        )

        # Layer 3: Application Layer
        nft_transfer = Blank(
            "TICS 30 NFT Transfer\nEscrow/lock on source | mint vouchers on dest\nHistory in NFT class field: tibc/nft/A/B/class\nawayFromOrigin flag | ack-based refund"
        )
        # Layer 4: Relayer Algorithms (off-chain)
        relayer = Blank(
            "TICS 18 Relayer Algorithm\nTwo threads: client updates + packet relay\npendingDatagrams | ClearPacket sequence gating\nUpdate-before-packet ordering | incentivization hooks"
        )

        # Containers (subsystems)
        light_clients = self.add(Blank("Light Clients (TAO Layer)", container=True))
        tics24 = self.add(Blank("Host Environments (TICS 24)", container=True))
        transport_layer = self.add(Blank("Transport Semantics (TAO Layer)", container=True))
        app_layer = self.add(Blank("Applications & Relayer", container=True))

        with tics24:
            host_env
        with light_clients:
            client_semantics
            tendermint_client
            bsc_client
            ethereum_client
        with transport_layer:
            transport
            routing
        with app_layer:
            nft_transfer
            relayer

        # Host environment contracts to all layers
        self.add_edge(host_env, client_semantics, label="provides\nstores, ports, timestamps", color="darkgreen")
        self.add_edge(host_env, transport, label="provides\nprovable stores", color="darkblue")
        self.add_edge(host_env, relayer, label="provides\nevents, timestamps", color="darkpurple")

        # Client hierarchy
        self.add_edge(client_semantics, tendermint_client, label="implements", dashed=True)
        self.add_edge(client_semantics, bsc_client, label="implements", dashed=True)
        self.add_edge(client_semantics, ethereum_client, label="implements", dashed=True)

        # Transport dependencies
        self.add_edge(client_semantics, transport, label="required by TICS 4", dashed=True)
        self.add_edge(routing, tendermint_client, label="relay to", style="red")
        self.add_edge(routing, bsc_client, label="relay to", style="red")
        self.add_edge(routing, ethereum_client, label="relay to", style="red")

        # Application & relayer interactions
        self.add_edge(transport, nft_transfer, label="supports", style="blue")
        self.add_edge(transport, relayer, label="exposes packets", style="blue")
        self.add_edge(relayer, client_semantics, label="updates state", style="red")
        self.add_edge(relayer, tendermint_client, label="verifies headers", style="red")
        self.add_edge(relayer, bsc_client, label="verifies headers", style="red")
        self.add_edge(relayer, ethereum_client, label="verifies headers", style="red")
        self.add_edge(nft_transfer, transport, label="uses", style="green")

        # Repository-level metadata edges
        self.add_edge(nft_transfer, relayer, label="relay ordering enforced", style="darkgreen")

        # Bilingual annotation
        self.add(Action("zh: 跨链通信架构\nTICS 标准分层图\nTIBC = Terse Interchain Standards"), self.host_env)


TIBCArchitecture("tiibc_architecture", show=False)