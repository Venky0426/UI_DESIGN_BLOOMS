import os
import sys

# Allow importing app modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.main import ModelContainer

def run_evaluation():
    print("Loading models (this may take a moment)...")
    models = ModelContainer()
    
    # Validation Questions
    validation_dataset = [
        {"q": "Define the concept of an array.", "expected": "L1"},
        {"q": "List the three main components of a computer.", "expected": "L1"},
        {"q": "Explain how quick sort works in your own words.", "expected": "L2"},
        {"q": "Describe the differences between an array and a linked list.", "expected": "L2"},
        {"q": "Use Python to calculate the Fibonacci sequence.", "expected": "L3"},
        {"q": "Demonstrate how to implement a binary search tree.", "expected": "L3"},
        {"q": "Compare the performance of quick sort versus merge sort.", "expected": "L4"},
        {"q": "Analyze the time complexity of the given algorithm.", "expected": "L4"},
        {"q": "Evaluate whether microservices are better than a monolith for this specific project.", "expected": "L5"},
        {"q": "Design a new database schema for a high-traffic e-commerce website.", "expected": "L6"},
    ]
    
    correct = 0
    total = len(validation_dataset)
    
    print("\n--- Starting Evaluation ---")
    for item in validation_dataset:
        q = item["q"]
        expected = item["expected"]
        
        # Simulating the service steps
        verb = models.spacy_pipeline.extract_action_verb(q)
        semantic = models.mpnet_pipeline.process(q)
        
        predicted, confidence = models.classifier_pipeline.process(q, verb, semantic)
        
        is_correct = predicted == expected
        if is_correct:
            correct += 1
            print(f"[PASS] Expected {expected}, Got {predicted} | Conf: {confidence:.2f} | Q: {q}")
        else:
            print(f"[FAIL] Expected {expected}, Got {predicted} | Conf: {confidence:.2f} | Verb: {verb} | Q: {q}")
            
    print(f"\n--- Results ---")
    print(f"Accuracy: {correct}/{total} ({(correct/total)*100:.1f}%)")
    print("Tune the weights in classifier.py to improve this score!")

if __name__ == "__main__":
    run_evaluation()
