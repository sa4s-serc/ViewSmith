import diagrams

from diagrams import Diagram
from diagrams.generic.blank import Blank
from diagrams.generic.network import Subnet
from diagrams.generic.storage import Storage


with Diagram("YPDL - Recurrence Neural Network with TensorFlow Keras", filename="ycdl_out", outformat="png"):
    # Data inputs
    blank = Blank("Blank")
    storage = Storage("simple-examples.tgz\n(PTB dataset)")
    subnet = Subnet("PTB data\nword IDs [30, 20]")

    # Training process
    blank2 = Blank("Step 1: Build model")
    rnn = Blank("Step 2: Manual training loop\ntf.GradientTape\nClip: 0.058 → 5.0")
    optimizer = Blank("Step 3: SGD optimizer\nlr: 1.0 → 0.5^epoch")

    # Data processing
    reader = Blank("reader.py\nPTB iterator\nshifted input/target")

    # Evaluation
    eval = Blank("Evaluation\nTrain: 359.5 → 51.0\nVal: ~119-136\nTest: 114.5\n~1,500 words/sec")
    storage << storage
    blank << subnet
    reader << subnet
    blank2 << blank
    rnn << blank2
    optimizer << rnn
    eval << rnn
    storage << eval
    blank << reader

    # Legend
    legend = Blank("Legend")
    legend << Blank("PTB dataset\n33MB\nauto-download")
    legend << Blank("Training loop\nmanual GradientTape")
    legend << Blank("Hyperparameters\nEncapsulated")

    # Layout hint via subgraphs
    from diagrams.graphviz import Subgraph
    with Subgraph("Data"):
        pass
    with Subgraph("Training"):
        pass
    with Subgraph("Evaluation"):
        pass

    # Add titles
    blank._title = "Inputs"
    subnet._title = "Input"
    reader._title = "Data Reader"
    blank2._title = "Model Build"
    rnn._title = "Training Loop"
    optimizer._title = "Optimizer"
    eval._title = "Results"
    storage._title = "Dataset"
    legend._title = "Legend"