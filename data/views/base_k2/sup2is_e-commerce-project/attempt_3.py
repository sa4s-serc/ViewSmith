from graphviz import Digraph

dot = Digraph(comment="E-Commerce Microservices Architecture", format="png")
dot.attr(rankdir="LR", bgcolor="white", fontname="Helvetica", fontsize="20")
dot.attr("node", shape="box", style="rounded", fontname="Helvetica", fontsize="12")
dot.attr("edge", fontname="Helvetica", fontsize="10")

# External / client layer
client = dot.node("client", "Client / Browser", shape="ellipse", style="filled", fillcolor="#D6EAF8")
nginx = dot.node("nginx", "nginx (Load Balancer)", shape="box", style="filled", fillcolor="#F5B7B1")
zuul = dot.node("zuul", "Zuul API Gateway\nJWT filter, routing", shape="box", style="filled", fillcolor="#F9E79F")

# Services
eureka = dot.node("eureka", "Eureka\nService Discovery (8761)", shape="cylinder", style="filled", fillcolor="#D5F5E3")
auth_svc = dot.node("auth_svc", "Authentication Service\nPOST /auth/token\nJWT issuance", shape="box", style="filled", fillcolor="#D6EAF8")
member_svc = dot.node("member_svc", "Member Service\nCRUD / JWT lookups\nCache-aside (Redis)", shape="box", style="filled", fillcolor="#D6EAF8")
product_svc = dot.node("product_svc", "Product Service\nCatalog + QueryDSL search\nRedis stock cache", shape="box", style="filled", fillcolor="#D6EAF8")
order_svc = dot.node("order_svc", "Order Service\nLifecycle mgmt\nFeign stock decrement", shape="box", style="filled", fillcolor="#D6EAF8")

# Supporting infrastructure
redis = dot.node("redis", "Redis Cache", shape="cylinder", style="filled", fillcolor="#FADBD8")
db = dot.node("db", "MySQL (e-commerce DB)", shape="cylinder", style="filled", fillcolor="#FADBD8")
zipkin = dot.node("zipkin", "Zipkin\nDistributed Tracing", shape="box", style="filled", fillcolor="#D5F5E3")

# Defect annotations (dashed red nodes)
defect1 = dot.node("d1", "DEFECT 1: local profile fails\n(missing jwt.secret)", shape="box", style="dashed,filled", fillcolor="#F5B7B1", color="#C0392B", fontname="Helvetica", fontsize="10")
defect2 = dot.node("d2", "DEFECT 2: Stock decrement\nafter order commit\n(inconsistency window)", shape="box", style="dashed,filled", fillcolor="#F5B7B1", color="#C0392B", fontname="Helvetica", fontsize="10")
defect7 = dot.node("d7", "DEFECT 7: Redis vs DB\nstock divergence", shape="box", style="dashed,filled", fillcolor="#F5B7B1", color="#C0392B", fontname="Helvetica", fontsize="10")

# External / client layer
dot.edge(client, nginx, label="HTTPS")
dot.edge(nginx, zuul, label="proxy")

# Gateway to services (routing)
dot.edge(zuul, member_svc, label="/api/member/**", color="#1A5276", penwidth="2.0")
dot.edge(zuul, product_svc, label="/api/product/**", color="#1A5276", penwidth="2.0")
dot.edge(zuul, order_svc, label="/api/order/**", color="#1A5276", penwidth="2.0")
dot.edge(zuul, auth_svc, label="/auth/**", color="#1A5276", penwidth="2.0")

# JWT flow: Zuul -> member (cached member lookup)
dot.edge(zuul, member_svc, label="Bearer token\nlookup", style="dashed", color="#7D3C98", penwidth="1.5")
dot.edge(member_svc, redis, label="read cache\n(member:<email>)", style="dashed", color="#7D3C98", penwidth="1.5")
dot.edge(redis, member_svc, label="miss -> DB", style="dashed", color="#7D3C98", penwidth="1.5")
dot.edge(member_svc, db, label="MemberRepository", style="dashed", color="#1A5276", penwidth="1.2")

# Authentication -> Member (Feign verify)
dot.edge(auth_svc, member_svc, label="Feign:\nMemberServiceClient", style="dashed", color="#B03A2E")

# Product / order stock via Redis
dot.edge(product_svc, redis, label="stock cache\n(product:<id>)", style="dashed", color="#1A5276", penwidth="1.2")
dot.edge(order_svc, redis, label="stock check (Redis-first)", style="dashed", color="#1A5276", penwidth="1.2")

# Order -> Product Feign stock decrement (blocking, defect 2)
dot.edge(order_svc, product_svc, label="Feign: modifyStock\n(blocking, after commit)", color="#C0392B", style="dashed", penwidth="2.0")
dot.edge(order_svc, db, label="OrderRepository.save", style="dashed", color="#1A5276", penwidth="1.2")
dot.edge(order_svc, redis, label="stock decrement", style="dashed", color="#C0392B", penwidth="1.2")

# DB connections
dot.edge(member_svc, db, label="", style="invis")
dot.edge(product_svc, db, label="ProductRepository", style="dashed", color="#1A5276", penwidth="1.2")
dot.edge(order_svc, db, label="", style="invis")

# Eureka registration
dot.edge(member_svc, eureka, label="register", style="dashed", color="#117A65", penwidth="1.0")
dot.edge(product_svc, eureka, label="register", style="dashed", color="#117A65", penwidth="1.0")
dot.edge(order_svc, eureka, label="register", style="dashed", color="#117A65", penwidth="1.0")
dot.edge(auth_svc, eureka, label="register", style="dashed", color="#117A65", penwidth="1.0")

# Observability
dot.edge(order_svc, zipkin, label="trace", style="dashed", color="#1E8449", penwidth="1.0")
dot.edge(member_svc, zipkin, label="trace", style="dashed", color="#1E8449", penwidth="1.0")
dot.edge(product_svc, zipkin, label="trace", style="dashed", color="#1E8449", penwidth="1.0")

# Defect annotations
dot.edge(order_svc, defect2, style="dashed", color="#C0392B")
dot.edge(product_svc, defect7, style="dashed", color="#C0392B")
dot.edge(member_svc, defect1, style="dashed", color="#C0392B")

# Legend
with dot.subgraph(name="cluster_legend") as leg:
    leg.attr(label="Legend", style="rounded", color="#7F8C8D", fontname="Helvetica", fontsize="11")
    leg.node("lg1", "Service (Spring Boot 2.3.1 / Cloud Hoxton.RELEASE)", shape="box", style="rounded,filled", fillcolor="#D6EAF8")
    leg.node("lg2", "Cache / DB", shape="cylinder", style="filled", fillcolor="#FADBD8")
    a = leg.node("", shape="none", width=1, height=1)
    b = leg.node("", shape="none", width=1, height=1)
    c = leg.node("", shape="none", width=1, height=1)
    dot.edge(a, lg1, style="dashed", color="#C0392B", arrowhead="none", penwidth="2.0")
    dot.edge(b, lg2, style="dashed", color="#C0392B", arrowhead="none", penwidth="2.0")
    dot.edge(c, "defect", style="dashed", color="#C0392B", arrowhead="none", penwidth="2.0")

dot.render("ecommerce_architecture", cleanup=True)