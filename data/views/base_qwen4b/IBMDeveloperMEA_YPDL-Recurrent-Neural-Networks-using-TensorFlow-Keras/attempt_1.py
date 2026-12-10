from diagrams import CLD, Cloud
from diagrams.aws.general import Client, RemoteAccess
from diagrams.aws.compute import EC2Instance, ElasticBeanstalk
from diagrams.onprem.iac import Terraform
from diagrams.programming.framework import Keras
from diagrams.programming.framework import TensorFlow
from diagrams.oci.compute import Autoscale

cld = CLD("Recurrent Neural Networks using TensorFlow Keras Architecture")

# Cloud Components
ec2_instance = EC2Instance("EC2 Instance")
tf_version = TensorFlow("TensorFlow 2.2.0-rc0")
keras_model = Keras("PTBModel Class")
data_loader = Client("reader.py")
training_script = RemoteAccess("Run One Epoch")
autoscaler = Autoscale("Stateful RNN")

# Infrastructure Layer
cld.add(ec2_instance, "Infrastructure")
cld.add(tf_version, "Software Environment")

# Application Layer
cld.add(keras_model, "Core Application")
cld.add(data_loader, "Data Pipeline")
cld.add(training_script, "Training Loop")

# Advanced Features
cld.add(autoscaler, "Stateful RNN Engine")

# Connections
cld.add(ec2_instance, tf_version, style="solid")
cld.add(tf_version, keras_model, style="solid")
cld.add(keras_model, data_loader, style="solid")
cld.add(keras_model, training_script, style="solid")
cld.add(training_script, autoscaler, style="solid")
cld.add(autoscaler, keras_model, style="solid")

cld.show(filename="rnn_architecture_view")