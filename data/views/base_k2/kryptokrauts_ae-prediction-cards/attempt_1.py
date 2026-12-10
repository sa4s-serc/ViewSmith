def render():
    from diagrams import Diagram, Edge, Cluster
    from diagrams.aws import Client
    from diagrams.programming.language import Python, TypeScript
    from diagrams.onprem.network import Internet
    from diagrams.saas.cdn import Akamai

    with Diagram(
        "ae-prediction-cards",
        filename="architecture",
        direction="LR",
        graph_attr={"bgcolor": "white"},
    ):
        # Smart Contract Layer
        with Cluster("Smart Contract Layer"):
            contract = Client("PredictionCards.aes")
            oracle = Python("Oracle Service")
            chain = Python("ChainInteraction")
            chain2 = Python("ProcessPredictionService")

        # Oracle Layer
        with Cluster("Oracle Layer"):
            oracle2 = Python("Quarkus Oracle Service")
            coin = Python("CoinGecko API")
            oracle2 >> Edge(label="query/fetch prices", style="dashed") >> coin

        # Processing Layer
        with Cluster("Processing Layer"):
            proc = Python("Spring Boot Service")
            proc >> Edge(label="askOracle()", style="dashed") >> chain
            proc >> Edge(label="processOracleResponse()", style="dashed") >> chain2

        # Client Layer
        with Cluster("Client Layer"):
            frontend = Python("React/TypeScript SPA")
            wallet = Python("Superhero Wallet")
            frontend >> Edge(label="wallet integration", style="dashed") >> wallet

        # Cross-layer interactions
        contract << Edge(label="deploy/interface", style="dotted") << contract
        oracle2 << Edge(label="exposes", style="dotted") << oracle
        frontend << Edge(label="reads via", style="dotted") << contract
        frontend << Edge(label="talks to", style="dashed") << proc


render()