#Using the pipeline fucntion
from transformers import pipeline
classifier=pipeline("zero-shot-classification")
print(classifier(["This is a good time to spend here understanding the concepts"],candidate_labels=["education","politics","bussiness"]))