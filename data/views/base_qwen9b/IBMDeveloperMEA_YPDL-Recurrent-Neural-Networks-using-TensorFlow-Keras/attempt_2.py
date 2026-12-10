from diagrams import Block, Container, Cloud, Diagram
from diagrams.programming.language import Python
from diagrams.onprem.database import Database, MySQL
from diagrams.onprem.storage import FileStorage
from diagrams.onprem.network import Tcp, Http, LoadBalancing
from diagrams.onprem.security import Firewall, Key
from diagrams.generic.os import Linux
from diagrams.programming.flowchart import Process, InputOutput, Storage as FlowStorage, Data, StartEnd
from diagrams.programming.framework import TensorFlow, Keras

with Diagram("Language Modeling Architecture (Stacked LSTM)", show_nested=True, direction="TB"):

    # --- External Data Sources ---
    with Container("Data Sources", Cloud("External")):
        train_data = FileStorage("PTB Train Data") 
        valid_data = FileStorage("PTB Valid Data")
        test_data = FileStorage("PTB Test Data")

    # --- Data Pipeline (Reader/Preprocessing) ---
    with Container("Data Pipeline", Group(Label("scripts/reader.py"))):
        tokenizer = Process("Tokenizer", note="Word -> ID Mapping")
        data_loader = Process("Batch Iterator", note="Create Batches [30, 20]")
        data_prep = InputOutput("Preprocessed Data", note="Float Tensors")

    # --- Model Architecture (PTBModel Class) ---
    with Container("Model Architecture", Group(Label("PTBModel Class"))):
        embedding = Keras("Embedding Layer", note="10k x 200", shape="process")
        lstm_1 = Keras("LSTM Layer 1", note="256 Units", shape="process")
        lstm_2 = Keras("LSTM Layer 2", note="128 Units (Stateful)", shape="process")
        dense = Keras("Dense Output", note="128 -> 10k", shape="process")
        softmax = Process("Softmax", note="Prob Distribution", shape="process")

    # --- Training Loop (run_one_epoch) ---
    with Container("Training Loop", Group(Label("run_one_epoch / PTBModel"))):
        gradient_tape = Process("GradientTape", note="Manual TF 2.x", shape="process")
        loss_fn = Process("Loss Calc", note="Sparse Categorical Crossentropy", shape="process")
        optimizer = Process("SGD Optimizer", note="Gradient Clipping", shape="process")
        metrics = Process("Perplexity Metric", note="e^avg_loss", shape="process")

    # --- Infrastructure & Storage ---
    with Container("Infrastructure", Cloud("System Environment")):
        cpu_gpu = Linux("Compute Node", note="CPU/GPU")
        model_weights = Database("Model Checkpoint", note="Saves Weights")
        logs = FileStorage("Training Logs")

    # --- Connections: Data Flow ---
    train_data >> tokenizer
    valid_data >> tokenizer
    test_data >> tokenizer

    tokenizer >> data_loader
    data_loader >> data_prep

    data_prep >> embedding
    embedding >> lstm_1
    lstm_1 >> lstm_2
    lstm_2 >> dense
    dense >> softmax

    softmax >> Data("Predicted Probabilities")

    # --- Connections: Training Flow ---
    data_prep >> loss_fn
    loss_fn >> optimizer
    optimizer >> gradient_tape
    gradient_tape >> optimizer

    data_prep >> metrics
    metrics >> Process("Print Progress")

    # --- Infrastructure Connections ---
    data_prep >> cpu_gpu
    optimizer >> model_weights
    metrics >> logs

    # --- Styling ---
    train_data.attr(shape='file', color='red')
    tokenizer.attr(shape='process', color='blue')
    embedding.attr(shape='process', color='green')
    lstm_1.attr(shape='process', color='green')
    lstm_2.attr(shape='process', color='green')
    gradient_tape.attr(shape='process', color='purple')
    optimizer.attr(shape='process', color='orange')
    cpu_gpu.attr(shape='server', color='gray')