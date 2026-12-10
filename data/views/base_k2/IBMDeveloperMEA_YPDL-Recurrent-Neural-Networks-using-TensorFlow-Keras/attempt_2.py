import diagrams

from diagrams import Diagram
from diagrams.generic.blank import Blank
from diagrams.generic.network import Subnet
from diagrams.generic.storage import Storage


with Diagram("YPDL - Recurrent Neural Network with TensorFlow Keras", filename="ycdl_out", outformat="png"):
    # Data inputs
    storage = Storage("simple-examples.tgz\n(PTB dataset)")
    subnet = Subnet("PTB data\nword IDs [30, 20]")

    # Training process
    blank_build = Blank("Step 1: Build model")
    rnn = Blank("Step 2: Manual training loop\ntf.GradientTape\nClip: 0.058 → 5.0")
    optimizer = Blank("Step 3: SGD optimizer\nlr: 1.0 → 0.5^epoch")

    # Data processing
    reader = Blank("reader.py\nPTB iterator\nshifted input/target")

    # Evaluation
    eval = Blank("Evaluation\nTrain: 359.5 → 51.0\nVal: ~119-136\nTest: 114.5\n~1,500 words/sec")

    # Legend
    legend = Blank("Legend")
    legend << Blank("PTB dataset\n33MB\nauto-download")
    legend << Blank("Training loop\nmanual GradientTape")
    legend << Blank("Hyperparameters\nEncapsulated")

    # Connections
    blank_build << subnet
    reader << subnet
    rnn << blank_build
    optimizer << rnn
    eval << rnn
    storage << reader
    storage << eval
    legend << Blank("Architecture flow")

    # Titles
    storage._title = "Dataset"
    subnet._title = "Input"
    reader._title = "Data Reader"
    blank_build._title = "Model Build"
    rnn._title = "Training Loop"
    optimizer._title = "Optimizer"
    eval._title = "Results"