"""
PyLearn - Unit V: Python Libraries
Topic 26: Deep learning - TensorFlow, PyTorch, Keras
How to run: python 26_deep_learning.py   (TF/PyTorch are large optional installs)
"""
import math
from _optional import try_import

# Example 0: one neuron in plain Python (always runs)
print("--- Example 0: a single neuron ---")
def sigmoid(z): return 1 / (1 + math.exp(-z))
inputs, weights, bias = [0.5, 0.8], [0.4, -0.2], 0.1
z = sum(i * w for i, w in zip(inputs, weights)) + bias
print("z =", round(z, 3), "output =", round(sigmoid(z), 3))

def relu(xs): return [max(0, x) for x in xs]
print("relu:", relu([-2, 0, 3]))

torch = try_import("torch")
if torch:
    print("--- Example 1: PyTorch tensors ---")
    t = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
    print(t @ t, t.mean().item())

    print("--- Example 2: PyTorch tiny model ---")
    torch.manual_seed(0)
    model = torch.nn.Sequential(torch.nn.Linear(1, 1))
    opt = torch.optim.SGD(model.parameters(), lr=0.05)
    x = torch.tensor([[1.0], [2.0], [3.0], [4.0]]); y = 2 * x + 1
    for _ in range(300):
        opt.zero_grad(); loss = ((model(x) - y) ** 2).mean(); loss.backward(); opt.step()
    print("learned ~2x+1, loss:", round(loss.item(), 4))

tf = try_import("tensorflow")
if tf:
    print("--- Example 3: Keras Sequential ---")
    model = tf.keras.Sequential([tf.keras.layers.Input((4,)),
                                 tf.keras.layers.Dense(8, activation="relu"),
                                 tf.keras.layers.Dense(3, activation="softmax")])
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy")
    print("parameters:", model.count_params())

print("--- Example 4: TF vs PyTorch ---")
print("TensorFlow/Keras: high-level, production serving | PyTorch: pythonic, research-friendly")
