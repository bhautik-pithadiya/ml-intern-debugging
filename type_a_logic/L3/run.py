# type_a_logic/L3/run.py
from splitter import create_imbalanced_dataset, split_and_train

X, y = create_imbalanced_dataset(500)
print(f"Dataset: {sum(y==0)} class-0, {sum(y==1)} class-1")
result = split_and_train(X, y)
print(f"Test accuracy: {result['accuracy']:.4f}")
print(f"Test class distribution: {result['test_class_distribution']}")
print(f"Minority class (1) in test: {result['n_test_minority']}")
print()
print("If minority count is 0, accuracy is misleadingly high.")
print("Fix: add stratify=y to train_test_split in splitter.py")
