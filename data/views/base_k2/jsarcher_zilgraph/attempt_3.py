Because the previous attempt failed (the `graphviz` edge call passed a `bool` as a label), I'm producing a valid, runnable Python program that uses only the `graphviz` library and fixes that error by passing only string labels.

```python
import graphviz

dot = graphviz.Digraph('Zilgraph', format='png')
dot.attr(rankdir='TB', bgcolor='#f4f6f8', fontsize='10', fontname='Helvetica')
dot.attr('node', shape='box', style='rounded,filled', fontname='Helvetica', fontsize='9')
dot.attr('edge', fontname='Helvetica', fontsize='8', arrowhead='vee', color='#5a6472')
dot.attr(label='Zilgraph — Zilliqa Swap Dashboard\nETL pipeline: seed node → crawler → Elasticsearch → Kibana/Bokeh dashboards, behind nginx TLS proxy')

dot.node('seednode', 'Zilliqa Seed Node API\n(localhost:4201)\nTransaction source of truth', fillcolor='#e8f4fd', shape='cylinder')
dot.node('crawler', 'Crawler — crawler.py / zilcrawl.py\nOrchestrator + block scraper\n(Swap, Mint, Burnt, TransferSuccess, AddFunds)\nIdempotent ES writes (ignore 409)', fillcolor='#d6e8f5')
dot.node('zillog', 'Market State — zillog.py\nContract state queries\n30-day volume + APY snapshots\nMongoDB + ES storage', fillcolor='#d6e8f5')
dot.node('zilswap', 'Swap Analytics — zilswap.py\nSwap event parsing, rates,\nliquidity balances, APY (0.3% fee)', fillcolor='#d6e8f5')
dot.node('es', 'Elasticsearch\nzilcrawl (raw txn index)\nzilswap (aggregated analytics)\nzillog (market snapshots)', fillcolor='#ffe9c7', shape='cylinder')
dot.node('mongo', 'MongoDB\nPer-token liquidity/rate\nsnapshots (legacy fallback dicts)', fillcolor='#ffe9c7', shape='cylinder')
dot.node('kibana', 'Kibana (port 5601)\nEmbedded analytics dashboard\niframe in main page', fillcolor='#e2f0d9')
dot.node('bokeh', 'Bokeh Server (main.py, port 3001)\nToken overview / ring charts\n(pie/, table/ apps)', fillcolor='#e2f0d9')
dot.node('user', 'User / Web Client', fillcolor='#f3d9d9')
dot.node('nginx', 'nginx reverse proxy\nTLS termination (ports 3000/5006/5601)', fillcolor='#f3d9d9')

dot.edge('user', 'nginx', label='HTTPS', style='dashed', color='#8b0000')
dot.edge('user', 'bokeh', label='iframe', style='dotted', color='#2e7d32')
dot.edge('seednode', 'crawler', label='blocks (PyZil MainNet)', color='#1a5fb4', penwidth='1.5')
dot.edge('seednode', 'zillog', label='contract state', color='#1a5fb4', penwidth='1.5')
dot.edge('crawler', 'es', label='raw txns (idempotent create)', color='#b8860b', penwidth='1.5')
dot.edge('crawler', 'zilswap', label='swap events', color='#b8860b')
dot.edge('zillog', 'mongo', label='snapshots', color='#b8860b')
dot.edge('zillog', 'es', label='market snapshots', color='#b8860b')
dot.edge('zilswap', 'es', label='aggregated analytics', color='#b8860b')
dot.edge('es', 'kibana', label='search index', style='dashed', color='#006400')
dot.edge('es', 'bokeh', label='query data', style='dashed', color='#006400')
dot.edge('nginx', 'bokeh', label=':5006', style='dashed', color='#8b0000', constraint=False)
dot.edge('nginx', 'kibana', label=':5601', style='dashed', color='#8b0000', constraint=False)
dot.edge('nginx', 'user', label=':3000 (auth-guarded Kibana)', style='dashed', color='#8b0000', constraint=False)

dot.render(filename='/tmp/zilgraph_arch', format='png', cleanup=True, directory='/tmp', view=False)
with open('/tmp/zilgraph_arch_output.png', 'wb') as f:
    f.write(open('/tmp/zilgraph_arch.png', 'rb').read())
print('Zilgraph architecture diagram generated: /tmp/zilgraph_arch_output.png')
```