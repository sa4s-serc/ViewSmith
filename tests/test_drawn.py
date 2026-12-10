"""Tests of the drawn-diagram reader (evaluation/graph_metrics/drawn.py). Run: python -m unittest discover tests"""
import os
import shutil
import subprocess
import tempfile
import unittest

from evaluation.graph_metrics import drawn

try:
    drawn.diagrams_python()
    HAVE = shutil.which('dot') is not None
except RuntimeError:
    HAVE = False

SCRIPT = '''
from diagrams import Diagram, Cluster, Edge, Node
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
with Diagram("t", filename="kept", show=False, graph_attr={"compound": "true"}):
    with Cluster("Backend"):
        with Cluster("Inner"):
            api = EC2("API")
        worker = EC2("")
    db = RDS("Store")
    user = Node("User")
    user >> Edge(label="calls") >> api
    api << db
    api - worker
    worker >> Edge(forward=True, reverse=True) >> db
    user >> Edge(lhead="cluster_Backend") >> worker
    with Cluster("Legend", graph_attr={"style": "invis", "label": ""}):
        Node("<<TABLE><TR><TD>Legend</TD></TR></TABLE>>", shape="plaintext")
'''


@unittest.skipUnless(HAVE, 'needs Graphviz and a Python with diagrams')
class Drawn(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, name, text):
        p = os.path.join(self.tmp, name)
        open(p, 'w').write(text)
        return p

    def test_diagrams_script(self):
        g, _ = drawn.parse(self.write('a.py', SCRIPT))
        self.assertEqual(sorted(g.entity_nodes), ['Backend::Inner::API', 'Backend::ec2', 'Store', 'User'])
        self.assertEqual(sorted(g.grouping_nodes), ['Backend', 'Backend::Inner'])  # the legend is left out
        e = set(g.edges)
        self.assertIn(('User', 'Backend::Inner::API'), e)
        self.assertIn(('Store', 'Backend::Inner::API'), e)  # api << db: from the store
        self.assertIn(('Backend::ec2', 'Store'), e)
        self.assertIn(('Store', 'Backend::ec2'), e)  # both heads drawn
        self.assertIn(('User', 'Backend'), e)  # clipped at the cluster border: ends at the cluster
        self.assertEqual(g.undirected_edges, [('Backend::Inner::API', 'Backend::ec2')])

    def test_the_kept_diagram_is_read(self):
        two = SCRIPT.replace('filename="kept"', 'filename="other"') + SCRIPT.replace('"API"', '"Only In Kept"')
        g, info = drawn.parse(self.write('b.py', two), image='outputs/kept.png')
        self.assertEqual(info['diagrams_drawn'], 2)
        self.assertIn('Backend::Inner::Only In Kept', g.entity_nodes)

    def test_failing_script(self):
        with self.assertRaises(drawn.DrawnError):
            drawn.parse(self.write('c.py', 'from diagrams import Diagram\nraise SystemExit(1)\n'))

    def test_plain_graphviz_names_styles_and_heads(self):  # bugs found by the review (2026-11-28)
        g, _ = drawn.parse(self.write('g.py', '''import graphviz
g = graphviz.Digraph('a')
g.attr(compound='true')
g.node('API')
g.node('DB', label='<<B>Data</B>base>')
g.node('Ghost', style='filled,invis')
g.node('Ghost2', style='invisible')
with g.subgraph(name='Cluster_Back') as c:
    c.node('Worker')
with g.subgraph(name='cluster_empty') as c:
    c.attr(label='Empty')
g.edge('API', 'DB')
g.edge('API', 'Worker', arrowhead='none')
g.edge('Worker', 'DB', dir='both', arrowtail='none')
g.edge('API', 'Ghost')
g.render('out')
'''))
        self.assertEqual(sorted(g.entity_nodes), ['API', 'Back::Worker', 'Database'])  # \\N name, HTML, no ghosts
        self.assertEqual(sorted(g.grouping_nodes), ['Back', 'Empty'])  # Cluster_ (any case); an empty cluster is no component
        self.assertEqual(set(g.edges), {('API', 'Database'), ('Back::Worker', 'Database')})  # the tail head is not drawn
        self.assertEqual(g.undirected_edges, [('API', 'Back::Worker')])  # arrowhead=none: a line

    def test_plantuml_library_intercepted(self):
        g, info = drawn.parse(self.write('p.py', '''from plantuml import PlantUML
src = """@startuml
package "Back" {
component "API" as A
}
database "DB" as D
A --> D
@enduml"""
open("arch.puml", "w").write(src)
PlantUML(url="http://www.plantuml.com/plantuml/img/").processes_file("arch.puml")
'''), image='arch.png')
        self.assertEqual(info.get('via'), 'plantuml library')
        self.assertEqual(g.edges, [('Back::API', 'DB')])

    def test_sequence_diagram(self):
        g, info = drawn.parse(self.write('s.puml', '@startuml\nautonumber\nactor "User" as U\nbox "Cloud"\n'
                                                     'participant "API" as A\nend box\nU -> A : 1. call\nA --> U : reply\n@enduml\n'))
        self.assertEqual(info['plantuml'], 'sequence')
        self.assertEqual(sorted(g.entity_nodes), ['Cloud::API', 'User'])
        self.assertEqual(set(g.edges), {('User', 'Cloud::API'), ('Cloud::API', 'User')})

    def test_component_diagram_uses_r2abench_parser(self):
        g, info = drawn.parse(self.write('c.puml', '@startuml\npackage "Back" {\ncomponent "API" as A\n}\n'
                                                     'database "DB" as D\nA --> D\n@enduml\n'))
        self.assertEqual(info['plantuml'], 'R2ABench parser')
        self.assertEqual(g.edges, [('Back::API', 'DB')])


if __name__ == '__main__':
    unittest.main()
