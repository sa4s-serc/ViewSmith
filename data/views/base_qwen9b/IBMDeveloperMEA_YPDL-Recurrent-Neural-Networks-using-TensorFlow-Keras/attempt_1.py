from diagrams import Diagram, Cluster
from diagrams.programming.language import Python
from diagrams.programming.framework import Keras, TensorFlow
from diagrams.onprem.network import Tcp
from diagrams.onprem.storage import Database
from diagrams.onprem.security import LoadBalancing
from diagrams.programming.flowchart import Data, Storage, File, Terminal, Process, InputOutput

with Diagram("Recurrent Neural Network for Language Modeling (PTB)", show_nested=True, direction="TB"):
    
    # External Data Source
    ptb_dataset = File("PTB Dataset", filename="ptb.train.txt")
    ptb_valid = File("PTB Valid", filename="ptb.valid.txt")
    ptb_test = File("PTB Test", filename="ptb.test.txt")
    
    # Data Processing Layer (scripts/reader.py)
    with Cluster("Data Pipeline (reader.py)"):
        tokenizer = Process("Tokenizer", shape="process", note="Word -> ID Mapping")
        batcher = Process("Batch Iterator", shape="process", note="Mini-batches")
        data_flow = InputOutput("Input/Output", shape="io")
        
        ptb_dataset >> tokenizer >> batcher >> data_flow
        ptb_valid >> tokenizer >> batcher
        ptb_test >> tokenizer >> batcher

    # Model Architecture Layer
    with Cluster("Model Architecture (PTBModel Class)"):
        embedding_layer = TensorFlow("Embedding Layer", note="Vocab: 10k, Dim: 200")
        lstm_layer_1 = Keras("LSTM Layer 1", note="256 Units")
        lstm_layer_2 = Keras("LSTM Layer 2", note="128 Units, Stateful")
        dense_output = TensorFlow("Dense Layer", note="Output Vocab Size")
        softmax = Process("Softmax", shape="process", note="Probability Distribution")
        
        embedding_layer >> lstm_layer_1 >> lstm_layer_2 >> dense_output >> softmax

    # Training & Optimization Layer
    with Cluster("Training Pipeline (run_one_epoch)"):
        gradient_tape = Process("GradientTape", shape="process", note="Manual TF 2.x")
        optimizer = Process("SGD Optimizer", shape="process", note="Gradient Clipping")
        loss_calc = Process("Loss Calculation", shape="process", note="Sparse Categorical Crossentropy")
        perplexity_metric = Process("Perplexity Metric", shape="process", note="e^avg_loss")
        
        loss_calc >> optimizer >> gradient_tape

    # Connection Flow
    data_flow >> embedding_layer
    softmax >> Terminal("Prediction Output")
    perplexity_metric << data_flow

    # Styling and Metadata Integration
    embedding_layer.title = "Embedding [200]"
    lstm_layer_1.title = "LSTM [256]"
    lstm_layer_2.title = "LSTM [128]"
    
    # Highlighting Stateful nature
    lstm_layer_2.set_shape("process")
    lstm_layer_2.attr(label, "LSTM [128]\n(Stateful=True)")
    
    # Highlighting Manual Operations
    gradient_tape.attr(label, "Manual Backprop")
    optimizer.attr(label, "Clipped SGD")

    # Connections for Data Flow
    data_flow >> embedding_layer
    embedding_layer >> lstm_layer_1
    lstm_layer_1 >> lstm_layer_2
    lstm_layer_2 >> dense_output
    dense_output >> softmax
    softmax >> Terminal("Next Word Prob")

    # Connections for Training Loop
    data_flow >> loss_calc
    loss_calc >> optimizer
    optimizer >> gradient_tape
    gradient_tape >> optimizer
    loss_calc >> perplexity_metric

    # Styling nodes
    ptb_dataset.attr(shape='file', color='red')
    tokenizer.attr(shape='process', color='blue')
    lstm_layer_1.attr(shape='process', color='green')
    lstm_layer_2.attr(shape='process', color='green')
    gradient_tape.attr(shape='process', color='purple')
    optimizer.attr(shape='process', color='orange')