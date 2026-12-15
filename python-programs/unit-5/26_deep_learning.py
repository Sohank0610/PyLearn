"""
PyLearn - Unit V: Python Libraries
Topic 26: Deep learning
Sub-points: TensorFlow, PyTorch, Keras
How to run: python 26_deep_learning.py   (examples whose libraries are missing print SKIP; set PYLEARN_FAST=1 to skip the slow ones)
These are the 4 examples from the PyLearn website (pylearn-demo.vercel.app/learn/5/deep-learning).
Install the libraries with: pip install -r ../requirements-unit5.txt
"""
import importlib.util
import os

PIP_NAMES = {'numpy': 'numpy', 'tensorflow': 'tensorflow', 'torch': 'torch'}
SLOW = set(['tensorflow', 'torch'])


def have(*modules):
    """True if every module is installed; otherwise print how to get it and skip the example."""
    if os.environ.get("PYLEARN_FAST") == "1" and SLOW.intersection(modules):
        print("SKIP: slow example (PYLEARN_FAST=1 is set)")
        return False
    missing = [m for m in modules if importlib.util.find_spec(m) is None]
    if missing:
        print("SKIP: install with pip install " + " ".join(sorted({PIP_NAMES[m] for m in missing})))
        return False
    return True


# Example 1: A single neuron with NumPy
print("--- Example 1: A single neuron with NumPy ---")
if have('numpy'):
    import numpy as np

    def sigmoid(z):
        return 1 / (1 + np.exp(-z))

    # Should a student be admitted? inputs: exam score, interview score (both 0-1)
    weights = np.array([2.0, 1.5])
    bias = -2.0

    applicants = np.array([[0.9, 0.8], [0.4, 0.3], [0.7, 0.6]])
    for x in applicants:
        z = weights @ x + bias            # weighted sum
        relu = max(0.0, float(z))
        prob = float(sigmoid(z))
        decision = "admit" if prob >= 0.5 else "reject"
        print(f"inputs {x} -> z = {float(z):+.2f}, ReLU = {relu:.2f}, sigmoid = {prob:.3f} -> {decision}")

# Example 2: A tiny network: forward pass, softmax and loss
print("--- Example 2: A tiny network: forward pass, softmax and loss ---")
if have('numpy'):
    import numpy as np

    rng = np.random.default_rng(0)
    X = np.array([[0.2, 0.7, 0.1], [0.9, 0.1, 0.3]])     # 2 examples, 3 features
    y = np.array([1, 0])                                 # true classes

    W1, b1 = rng.normal(size=(3, 4)), np.zeros(4)        # hidden layer: 4 neurons
    W2, b2 = rng.normal(size=(4, 3)), np.zeros(3)        # output layer: 3 classes

    hidden = np.maximum(0, X @ W1 + b1)                  # ReLU
    scores = hidden @ W2 + b2
    exp = np.exp(scores - scores.max(axis=1, keepdims=True))
    probs = exp / exp.sum(axis=1, keepdims=True)         # softmax

    print("Hidden layer shape:", hidden.shape)
    print("Probabilities:\n", np.round(probs, 3))
    print("Each row sums to 1:", np.allclose(probs.sum(axis=1), 1))
    loss = -np.log(probs[np.arange(len(y)), y]).mean()   # cross-entropy
    print("Predicted classes:", probs.argmax(axis=1), "| Cross-entropy loss:", round(float(loss), 3))

# Example 3: Keras: MNIST digits in about 10 lines
print("--- Example 3: Keras: MNIST digits in about 10 lines ---")
if have('tensorflow'):
    import tensorflow as tf
    from tensorflow import keras

    tf.keras.utils.set_random_seed(42)
    (x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()
    x_train, x_test = x_train / 255.0, x_test / 255.0          # scale pixels to 0-1

    model = keras.Sequential([
        keras.Input(shape=(28, 28)),
        keras.layers.Flatten(),
        keras.layers.Dense(128, activation="relu"),
        keras.layers.Dense(10, activation="softmax"),
    ])
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    history = model.fit(x_train, y_train, epochs=3, batch_size=64, verbose=0)
    for epoch, (loss, acc) in enumerate(zip(history.history["loss"], history.history["accuracy"]), 1):
        print(f"epoch {epoch}: loss {loss:.4f}, accuracy {acc:.4f}")
    test_loss, test_acc = model.evaluate(x_test, y_test, verbose=0)
    print(f"Test accuracy: {test_acc:.4f} on {len(x_test)} unseen images")
    print("Parameters:", model.count_params())

# Example 4: PyTorch: tensors, nn.Module and a training loop
print("--- Example 4: PyTorch: tensors, nn.Module and a training loop ---")
if have('torch'):
    import torch
    from torch import nn

    torch.manual_seed(0)
    X = torch.rand(200, 2) * 10                        # hours studied, hours slept
    y = (X[:, 0] + 0.5 * X[:, 1] > 8).float().unsqueeze(1)   # 1 = passed

    class PassPredictor(nn.Module):
        def __init__(self):
            super().__init__()
            self.layers = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1))
        def forward(self, x):
            return self.layers(x)

    model = PassPredictor()
    loss_fn = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.05)
    for epoch in range(1, 201):
        optimizer.zero_grad()                          # clear old gradients
        loss = loss_fn(model(X), y)
        loss.backward()                                # backpropagation
        optimizer.step()                               # update the weights
        if epoch % 50 == 0:
            accuracy = ((model(X) > 0).float() == y).float().mean().item()
            print(f"epoch {epoch}: loss {loss.item():.4f}, accuracy {accuracy:.3f}")
    print("Prediction for 9 h study, 6 h sleep:", "pass" if model(torch.tensor([[9.0, 6.0]])).item() > 0 else "fail")
