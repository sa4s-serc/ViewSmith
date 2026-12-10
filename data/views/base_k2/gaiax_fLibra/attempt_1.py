import diagrams
from diagrams import Diagram, Edge
from diagrams.aws.blockchain import Blockchain, ManagedBlockchain
from diagrams.firebase.develop import Firestore
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.generic.blank import Blank
from diagrams.onprem.network import Internet
from diagrams.programming.language import TypeScript

graph_attr = {"fontsize": "20", "fontname": "Arial"}
node_attr = {"fontsize": "10", "fontname": "Arial"}
edge_attr = {"fontsize": "10", "fontname": "Arial"}


def main():
    with Diagram(
        "FLibra Hybrid Flea Market dApp Architecture",
        show=False,
        filename="flibra",
    ):
        # Frontend
        nuxt_frontend = TypeScript(
            "Nuxt.js Frontend (Vue 2)\n\n"
            "  index.vue (home/search)\n"
            "  ItemPost.vue\n"
            "  itemDetail/_id.vue\n"
            "  PurchaseItemsList.vue / PostItemsList.vue\n"
            "  myPage.vue\n"
            "  ReviewItem.vue\n"
            "  search.vue\n"
            "  HeaderBar.vue\n"
            "  plugins: web3.js, ipfs.js, store/user.js"
        )

        # Ethereum contracts
        flibra_contract = ManagedBlockchain("Ethereum (Truffle)\nFLibra.sol\n\n"
            "postItem, purchaseItem, itemDelivered,\n"
            "writeReviewToSeller/Purchaser\n"
            "item lifecycle, ownership, reviews")
        item_detail_contract = ManagedBlockchain("Ethereum\nItemDetail.sol\n\n"
            "per-item metadata contract\n"
            "name, photo URI/CID, price,\n"
            "detail, category, condition")
        migrations_contract = ManagedBlockchain("Ethereum\nMigrations.sol\n\n"
            "Truffle scaffolding")

        # Libra network
        libra_network = ManagedBlockchain("Libra\n\n"
            "HD wallet: mnemonic -> BIP39/BIP32\n"
            "m/44'/60'/0'/0/0\n"
            "escrow address: cbab555b...")

        # Data stores
        firestore = Firestore("Firebase Firestore\n\n"
            "source of truth\n"
            "item lists, purchase/delivery,\n"
            "review flags, user docs\n"
            "search_request / search_response")
        elasticsearch = Elasticsearch("Elasticsearch\n\n"
            "searchable replica\n"
            "indexes via Firestore onSnapshot\n"
            "store-and-forward search")
        ipfs = Blank("IPFS\n\n"
            "item photo content storage\n"
            "CID content addressing")

        # Users
        buyer = Blank("Buyer")
        seller = Blank("Seller")

        # Connections
        nuxt_frontend >> Edge(label="interacts via web3.js\n(purchase, post, review)") >> flibra_contract
        nuxt_frontend >> Edge(label="deploys per item\n(bytecode from IPFS)") >> item_detail_contract
        nuxt_frontend >> Edge(label="transfers coins\n(escrow)") >> libra_network
        nuxt_frontend >> Edge(label="reads/writes") >> firestore
        nuxt_frontend >> Edge(label="search via ES") >> elasticsearch
        nuxt_frontend >> Edge(label="upload photo") >> ipfs

        # Ethereum <-> Libra escrow flow
        flibra_contract >> Edge(
            label="itemDelivered()\n"
                  "triggers coin release",
            color="green"
        ) >> libra_network
        libra_network >> Edge(
            color="green",
            label="coin release to seller"
        ) >> seller
        libra_network >> Edge(color="red", label="escrow balance\ncheck + fallback") >> flibra_contract

        # Item lifecycle on Ethereum
        item_detail_contract >> Edge(label="metadata read/write") >> flibra_contract
        migrations_contract >> Edge(label="deploys\nFLibra.sol") >> flibra_contract

        # Data layer sync: Firestore -> Elasticsearch
        firestore >> Edge(
            label="onSnapshot listener\n"
                  "Registration.js / Search.js /\n"
                  "DeleteItem.js",
            color="blue"
        ) >> elasticsearch

        # User interactions
        buyer >> Edge(label="pays Libra coins") >> libra_network
        buyer >> Edge(label="buys item") >> flibra_contract
        seller >> Edge(label="posts item\n(deploys ItemDetail)") >> item_detail_contract

        # Search flow
        nuxt_frontend >> Edge(label="search request doc\n(store-and-forward)") >> firestore
        firestore >> Edge(label="search response docs") >> nuxt_frontend

        # Internet access
        nuxt_frontend >> Edge(label="HTTPS") >> Internet("End Users / Browser")

    print("FLibra architecture diagram generated: flibra.png")


if __name__ == "__main__":
    main()