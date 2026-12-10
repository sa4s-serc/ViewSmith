import hashlib
import io

from typing import List

from graphviz import Digraph


def build_qubes_ctap_proxy_diagram() -> Digraph:
    """Produce a three-tier Qubes OS CTAP proxy architecture diagram.

    The view is a box-and-arrow, client-server style diagram showing the
    frontend proxy, the qrexec transport, and the backend sys-usb services,
    together with the key CTAP1/CTAP2 protocol layers and security
    mechanisms described in the repository analysis.
    """
    dot = Digraph(
        name="qubes_ctap_proxy_architecture",
        format="png",
        graph_attr={
            "label": "Qubes OS CTAP Proxy — Three-Tier Proxy Design\n"
                     "Frontend (browser domain) → qrexec → Backend (sys-usb domain)",
            "labelloc": "t",
            "fontname": "Helvetica",
            "fontsize": "14",
            "rankdir": "LR",
        },
        node_attr={
            "fontname": "Helvetica",
            "fontsize": "10",
            "shape": "box",
            "style": "rounded,filled",
            "margin": "0.15,0.08",
        },
        edge_attr={
            "fontname": "Helvetica",
            "fontsize": "9",
            "arrowhead": "vee",
        },
    )

    # Color palette for domain grouping.
    BROWSER_DOM = "#E8F0FE"   # light blue
    QREXEC_TRANS = "#FFF3E0"  # light orange
    SYS_USB_DOM = "#E6F4EA"   # light green
    SECURITY = "#FFEBEE"      # light red for security notes

    def frontend_node(name: str, label: str) -> None:
        dot.node(name, label, fillcolor=BROWSER_DOM, penwidth="1.5")

    def backend_node(name: str, label: str) -> None:
        dot.node(name, label, fillcolor=SYS_USB_DOM, penwidth="1.5")

    def protocol_node(name: str, label: str) -> None:
        dot.node(name, label, fillcolor=BROWSER_DOM, penwidth="1.2")

    def sys_usb_node(name: str, label: str) -> None:
        dot.node(name, label, fillcolor=SYS_USB_DOM, penwidth="1.2")

    def security_node(name: str, label: str) -> None:
        dot.node(name, label, fillcolor=SECURITY, penwidth="1.2")

    # ------------------------------------------------------------------
    # Domain boundary clusters
    # ------------------------------------------------------------------
    with dot.subgraph(name="cluster_browser_domain") as c1:
        c1.attr(
            label="Browser Domain (qubes-app-u2f frontend)",
            style="dashed,rounded",
            fillcolor="#F8FAFF",
            color="#3366CC",
            fontcolor="#3366CC",
        )
        frontend_node("qctap_proxy", "CTAPHID Proxy Daemon\nqctap_proxy.py (qubesctap/client/qctap_proxy.py)")
        protocol_node("ctaphid_hidemu", "CTAPHID HID Emulation\nqubesctap/client/hidemu.py — channel reassembly, fragmentation")
        protocol_node("uhid", "Pure-Python UHID\nqubesctap/client/uhid.py — ctypes /dev/uhid, Bluetooth bus")
        protocol_node("ctap1", "CTAP1 (U2F) Dispatch\nqubesctap/ctap1.py — APDU metaclass, WRONG_DATA checks")
        protocol_node("ctap2", "CTAP2 (FIDO2) Dispatch\nqubesctap/ctap2.py — CBOR requests, frozen dataclasses")
        protocol_node("protocol", "Request/Response Wrapper\nqubesctap/protocol.py — APDU/CBOR unify, allow-list trimming")
        frontend_node("browser", "Browser (Chrome/Firefox)\nCTAPHID HID device")

    with dot.subgraph(name="cluster_qrexec") as c2:
        c2.attr(
            label="qrexec Transport (qubes-rpc policy: @anyvm → sys-usb, user=root)",
            style="dashed,rounded",
            fillcolor="#FFFDF5",
            color="#D2691E",
            fontcolor="#D2691E",
        )
        frontend_node("qrexec_forwarder", "CTAPHIDQrexecDevice\nqrexec-client-vm; return 126 → APDU.USE_NOT_SATISFIED")

    with dot.subgraph(name="cluster_sysusb") as c3:
        c3.attr(
            label="sys-usb Domain (qubesctap/sys_usb/)",
            style="dashed,rounded",
            fillcolor="#F0FFF4",
            color="#2E7D32",
            fontcolor="#2E7D32",
        )
        sys_usb_node("mux", "Device Multiplexer\nqubesctap/sys_usb/mux.py — fan-out, 5s timeout, 30s retry")
        sys_usb_node("get_info", "qctap_get_info\nctap.GetInfo")
        sys_usb_node("make_creds", "qctap_make_credential\nctap.MakeCredential + u2f.Register (policy discovery)")
        sys_usb_node("get_assertion", "qctap_get_assertion\nctap.GetAssertion — allow-list trim, CREDID key handle")
        sys_usb_node("pin", "qctap_client_pin\nctap.ClientPIN — PIN capability probing (_pin_allowed)")
        sys_usb_node("dump", "qctap_dump\ndebug utility")

    # ------------------------------------------------------------------
    # Relationships inside the browser domain
    # ------------------------------------------------------------------
    dot.edge("browser", "ctaphid_hidemu", label="CTAPHID messages", color="#3366CC")
    dot.edge("ctaphid_hidemu", "uhid", label="HID events", color="#3366CC")
    dot.edge("uhid", "qctap_proxy", label=":uhid device events", color="#3366CC")
    dot.edge("qctap_proxy", "protocol", label="RequestWrapper\nAPDU / CBOR", color="#3366CC")
    dot.edge("protocol", "ctap1", label="CTAP1 first", color="#3366CC")
    dot.edge("protocol", "ctap2", label="CTAP2 first, fall back", color="#3366CC", style="dashed")
    dot.edge("ctap2", "protocol", label="CborRequestWrapper.execute\n(try CTAP2, then CTAP1)", color="#3366CC", style="dashed")

    # ------------------------------------------------------------------
    # qrexec forwarder
    # ------------------------------------------------------------------
    dot.edge("qctap_proxy", "qrexec_forwarder", label="spawn qrexec-client-vm\n(key handle + CREDID args)", color="#D2691E")
    dot.edge("qrexec_forwarder", "get_info", label="u2f.GetInfo / ctap.GetInfo", color="#D2691E")
    dot.edge("qrexec_forwarder", "make_creds", label="u2f.Authenticate+<sha256[:32]>", color="#D2691E")
    dot.edge("qrexec_forwarder", "get_assertion", label="ctap.GetAssertion (allow-list)", color="#D2691E")
    dot.edge("qrexec_forwarder", "pin", label="ctap.ClientPIN", color="#D2691E")

    # ------------------------------------------------------------------
    # sys-usb backend fan-out
    # ------------------------------------------------------------------
    dot.edge("qrexec_forwarder", "mux", label="raw requests on stdin", color="#2E7D32")
    dot.edge("mux", "get_info", color="#2E7D32")
    dot.edge("mux", "make_creds", color="#2E7D32")
    dot.edge("mux", "get_assertion", color="#2E7D32")
    dot.edge("mux", "pin", color="#2E7D32")
    dot.edge("mux", "dump", style="dashed", color="#2E7D32")
    dot.edge("get_assertion", "make_creds", label="RegisterArgument\npolicy discovery", style="dashed", color="#2E7D32")

    # ------------------------------------------------------------------
    # Security mechanisms (separate cluster, referenced by dotted edges)
    # ------------------------------------------------------------------
    with dot.subgraph(name="cluster_security") as cs:
        cs.attr(
            label="Security Mechanisms",
            style="dashed,rounded",
            fillcolor="#FFF1F0",
            color="#B71C1C",
            fontcolor="#B71C1C",
        )
        security_node("credid", "Per-qube Credential Isolation\nCREDID = first 128 bits of SHA-256(credential ID)")
        security_node("allowlist", "Key-Handle Allow-List\nallow-list travels as qrexec args; trimmed before forwarding")
        security_node("policy", "qrexec Policy Enforcement\n@anyvm → sys-usb, user=root; optional disable markers\n(/etc/qubes/ctap1-disable, ctap2-disable)")

    # Security highlighting connections (dotted, red)
    dot.edge("qrexec_forwarder", "credid", label="u2f.Authenticate+<sha256[:32]>", color="#B71C1C", style="dashed")
    dot.edge("get_assertion", "allowlist", label="allow-list trim", color="#B71C1C", style="dashed")
    dot.edge("qrexec_forwarder", "policy", label="qrexec policy", color="#B71C1C", style="dashed")

    # Legend
    with dot.subgraph(name="cluster_legend") as cl:
        cl.attr(label="Legend", style="rounded", fillcolor="#FAFAFA", color="#666666")
        dot.node("legend_browser", "Browser Domain", shape="box", fillcolor=BROWSER_DOM, fontcolor="#3366CC")
        dot.node("legend_qrexec", "qrexec Transport", shape="box", fillcolor=QREXEC_TRANS, fontcolor="#D2691E")
        dot.node("legend_sysusb", "sys-usb Backend", shape="box", fillcolor=SYS_USB_DOM, fontcolor="#2E7D32")
        dot.node("legend_security", "Security Mechanism", shape="box", fillcolor=SECURITY, fontcolor="#B71C1C")
        dot.node("legend_edge", "solid = request/response\ndashed = policy, fallback, debug", shape="box", fillcolor="#FFFFFF", fontcolor="#333333")

    return dot


if __name__ == "__main__":
    # Execute and render the graph.
    graph = build_qubes_ctap_proxy_diagram()
    output_filename = "qubes_ctap_proxy_architecture"
    graph.render(output_filename, cleanup=True)
    print(f"Diagram rendered: {output_filename}.png")
    # Sanity: ensure the graph is well-formed by serializing it.
    _ = graph.source
    _ = hashlib.sha256(graph.source.encode("utf-8")).hexdigest()[:16]