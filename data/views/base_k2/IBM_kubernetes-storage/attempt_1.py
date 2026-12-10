import graphviz

# Define the architecture based on the repository's Kubernetes storage workshop
# The view shows the storage hierarchy pedagogy: container/pod-level to managed services

dot = graphviz.Digraph(
    comment="kube-storage101: Kubernetes Storage Workshop Architecture",
    format="png",
    graph_attr={
        "fontsize": "12",
        "label": "kube-storage101: Kubernetes Storage Hierarchy Workshop",
        "labelloc": "t",
        "rankdir": "LR",
        "bgcolor": "white",
    },
)


def style_component(name, desc, color="#f4f4f4", shape="box"):
    """Helper to add a component node with a description label."""
    dot.node(
        name,
        f"{name}\n{desc}",
        shape=shape,
        style="filled",
        fillcolor=color,
        fontsize="10",
        fontname="Helvetica",
    )


def add_edge(src, dst, label=None, color="#555555", style="-", fontsize="9"):
    """Helper to add a connector edge between two components."""
    kwargs = {"color": color, "fontname": "Helvetica", "fontsize": fontsize}
    if label:
        kwargs["label"] = label
    if style:
        kwargs["style"] = style
    dot.edge(src, dst, **kwargs)


# --- Cluster 1: Lab 1 — Pod-level persistence ---
style_component("Lab1", "hostPath + emptyDir", color="#e8f4e8")
style_component("GuestbookApp", "NodeJS guestbook workload", color="#fff3cd")
style_component("Pod1", "hostPath /var/data", color="#e8f4e8")
style_component("emptyDir", "Pod-scoped ephemeral storage", color="#e8f4e8")
add_edge("Lab1", "GuestbookApp", label="contains")
add_edge("GuestbookApp", "Pod1", label="runs in")
add_edge("Pod1", "hostPath", label="mounts")
add_edge("Pod1", "emptyDir", label="mounts")

# --- Lab 2: IBM Cloud File Storage (NFS, RWX) ---
style_component("Lab2", "IBM Cloud File Storage (NFS)", color="#e3f2fd")
style_component("PVC_RWX", "StorageClass: ibmc-file-gold", color="#e3f2fd")
style_component("CosFileSystem", "NFS RWX access", color="#e3f2fd")
add_edge("Lab2", "PVC_RWX", label="creates")
add_edge("PVC_RWX", "CosFileSystem", label="provisioned by")
add_edge("PVC_RWX", "GuestbookApp", label="mounted by", style="dashed")

# --- Lab 3-4: Block Storage + StatefulSet MongoDB ---
style_component("Lab3", "IBM Cloud Block Storage", color="#fce4ec")
style_component("Helm", "Helm + Bitnami MongoDB", color="#e3f2fd")
style_component("StatefulSet", "MongoDB StatefulSet", color="#e3f2fd")
style_component("BlockPV", "Provisioned PVC", color="#fce4ec")
add_edge("Lab3", "Helm", label="installs via")
add_edge("Helm", "StatefulSet", label="renders")
add_edge("StatefulSet", "BlockPV", label="claims")
add_edge("BlockPV", "CosFileSystem", label="block-backed", style="dotted")

# --- Lab 5: Object storage via COS plugin (s3fs-fuse) ---
style_component("Lab5", "COS via s3fs-fuse", color="#fff8e1")
style_component("COS", "IBM Cloud Object Storage", color="#fff8e1")
style_component("PVC_S3", "Dynamic PVC (ibm.io/bucket)", color="#fff8e1")
style_component("Secret_COS", "K8s Secret (credentials)", color="#fff8e1")
style_component("s3fsPlugin", "FlexVolume + dynamic provisioner", color="#fff8e1")
add_edge("Lab5", "PVC_S3", label="creates")
add_edge("PVC_S3", "s3fsPlugin", label="uses")
add_edge("PVC_S3", "COS", label="proxied via")
add_edge("PVC_S3", "Secret_COS", label="references", style="dashed")

# --- Lab 7: External CloudantDB ---
style_component("Lab7", "External CloudantDB", color="#f3e5f5")
style_component("Cloudant", "Managed IBM Cloudant service", color="#f3e5f5")
style_component("GuestbookCloudant", "guestbook-deployment-cloudant.yaml", color="#f3e5f5")
add_edge("Lab7", "Cloudant", label="connects to")
add_edge("Cloudant", "GuestbookCloudant", label="serves data", style="dashed")

# --- Cross-cutting: Deployment and access pattern ---
style_component("GuestbookService", "NodePort Service", color="#f0f0f0")
add_edge("GuestbookApp", "GuestbookService", label="exposed as")
add_edge("GuestbookService", "External", label="NodePort")

# --- Legend / metadata nodes ---
style_component("Legend", "Storage hierarchy: Pod > NFS > Block > Object > Managed", color="#e0e0e0")
style_component("Legend2", "Pattern: Build → Push → Deploy → Inspect", color="#e0e0e0")

dot.render("kube_storage101_architecture", cleanup=True)
print("Diagram rendered: kube_storage101_architecture.png")