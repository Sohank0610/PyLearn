"""Unit V, topic 26: Deep learning (TensorFlow, PyTorch, Keras)."""
from _dsl import ex, fill, iv, mcq, out, prob, sec, theory, topic

TOPIC = topic(
    5,
    theory(
        """
        **Deep learning** uses **neural networks** (layers of simple connected units) to learn directly from raw data such as images, speech and text. It powers face unlock, Google Translate and chatbots. In this topic you'll build a neuron and a tiny network yourself with NumPy (live in your browser), then see real **Keras** and **PyTorch** code that trains on handwritten digits.
        """,
        [
            sec(
                "Neurons, weights and activation functions",
                """
                An artificial **neuron** takes several inputs, multiplies each by a **weight**, adds a **bias**, and passes the result through an **activation function**:

                `output = activation(w1·x1 + w2·x2 + ... + b)`

                The weights say how important each input is, and **learning** means adjusting them. Common activations:

                - **ReLU** `max(0, z)`: the default for hidden layers; simple and fast.
                - **Sigmoid** `1 / (1 + e^-z)`: squashes values into 0-1, used for yes/no probabilities.
                - **Softmax**: turns a list of scores into probabilities that add up to 1, used in the output layer for multi-class problems.

                Without a non-linear activation, stacking layers would collapse into one linear function, and the network could only learn straight-line patterns.
                """,
                """
                import numpy as np
                x = np.array([0.5, 0.8])          # inputs
                w = np.array([0.4, -0.6])         # weights
                b = 0.1                           # bias
                z = w @ x + b                     # weighted sum
                relu = max(0.0, z)
                sigmoid = 1 / (1 + np.exp(-z))
                """,
            ),
            sec(
                "Layers and the forward pass",
                """
                Neurons are organised in **layers**:

                - the **input layer** receives the features (784 pixel values for a 28×28 image),
                - one or more **hidden layers** learn intermediate patterns (edges, then shapes),
                - the **output layer** produces predictions (10 probabilities, one per digit).

                In a **dense** (fully connected) layer, every neuron connects to every input, so a layer is just a matrix multiplication plus a bias followed by an activation: `h = relu(X @ W + b)`. Passing data through all the layers is the **forward pass**.

                "Deep" simply means many hidden layers. Special layer types handle special data: **convolutional** layers for images, **recurrent** layers and **transformers** for sequences such as text.
                """,
                """
                h = np.maximum(0, X @ W1 + b1)     # hidden layer with ReLU
                scores = h @ W2 + b2               # output layer
                probs = np.exp(scores) / np.exp(scores).sum(axis=1, keepdims=True)  # softmax
                """,
                """
                flowchart LR
                    I[Input layer: features] --> H1[Hidden layer: ReLU]
                    H1 --> H2[Hidden layer: ReLU]
                    H2 --> O[Output layer: softmax]
                    O --> L[Loss vs true label]
                    L -. backpropagation updates weights .-> H1
                """,
            ),
            sec(
                "Loss, gradient descent, epochs and batches",
                """
                Training needs a way to measure mistakes and fix them:

                - The **loss function** scores how wrong the predictions are: **mean squared error** for numbers, **cross-entropy** for classification.
                - **Backpropagation** computes how much each weight contributed to the loss (its **gradient**).
                - **Gradient descent** nudges every weight a small step against its gradient. The step size is the **learning rate**: too big and training jumps around, too small and it crawls. **Adam** is a popular optimiser that adapts the step size automatically.

                Data is processed in **batches** (for example 32 images at a time). One **epoch** means the model has seen every training example once; training usually runs for several epochs while you watch the validation loss to stop before overfitting.
                """,
                """
                # one training step (conceptually)
                predictions = model(batch_x)
                loss = loss_fn(predictions, batch_y)
                gradients = compute_gradients(loss, weights)    # backpropagation
                weights = weights - learning_rate * gradients   # gradient descent
                """,
            ),
            sec(
                "TensorFlow/Keras vs PyTorch",
                """
                Both are free, production-grade deep-learning frameworks that run on CPUs and GPUs.

                | | TensorFlow + Keras | PyTorch |
                |---|---|---|
                | Made by | Google | Meta (Facebook) |
                | Style | high-level: `Sequential`, `compile`, `fit` | Pythonic: you write the training loop |
                | Learning curve | quickest to start | a little more code, more control |
                | Popular in | production, mobile (TF Lite), web (TF.js) | research, most new papers, Hugging Face |
                | Debugging | eager mode, plus graph compilation | ordinary Python debugging |

                **Keras** (now multi-backend) lets you define, train and evaluate a model in about ten lines. **PyTorch** uses `nn.Module` classes and explicit loops, which makes custom ideas easy. Neither runs in the browser here because they're far too large, so PyTorch and Keras examples show real output with a Colab link.
                """,
                """
                # Keras                                  # PyTorch
                model = keras.Sequential([...])          class Net(nn.Module): ...
                model.compile(optimizer="adam", ...)     opt = torch.optim.Adam(net.parameters())
                model.fit(x, y, epochs=3)                for epoch in range(3): ...loss.backward(); opt.step()
                """,
            ),
        ],
        [
            "A neuron computes `activation(weights · inputs + bias)`.",
            "ReLU is the usual hidden-layer activation; softmax turns scores into class probabilities.",
            "A dense layer is a matrix multiplication plus a bias followed by an activation.",
            "The loss measures error; backpropagation finds gradients; gradient descent updates weights.",
            "The learning rate controls the size of each update step.",
            "An epoch is one full pass over the training data; a batch is a chunk processed at once.",
            "Keras is high-level (`compile`/`fit`); PyTorch gives explicit control with `nn.Module` and loops.",
        ],
        [
            "Forgetting non-linear activations, so the network can only learn linear patterns.",
            "Using too large a learning rate, which makes the loss jump around or explode.",
            "Training for many epochs without watching validation loss, which leads to overfitting.",
            "Not normalising inputs (for example leaving pixel values at 0-255 instead of 0-1).",
            "In PyTorch, forgetting `optimizer.zero_grad()`, so gradients accumulate across steps.",
        ],
    ),
    [
        ex(
            "A single neuron with NumPy",
            '''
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
            ''',
            """
            The neuron multiplies each input by its weight, adds the bias, and squashes the result with an activation. ReLU keeps positive values and zeros out negatives; sigmoid turns the score into a probability between 0 and 1. Training would adjust `weights` and `bias` automatically; here we set them by hand to see the mechanics.
            """,
        ),
        ex(
            "A tiny network: forward pass, softmax and loss",
            '''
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
            print("Probabilities:\\n", np.round(probs, 3))
            print("Each row sums to 1:", np.allclose(probs.sum(axis=1), 1))
            loss = -np.log(probs[np.arange(len(y)), y]).mean()   # cross-entropy
            print("Predicted classes:", probs.argmax(axis=1), "| Cross-entropy loss:", round(float(loss), 3))
            ''',
            """
            Each layer is a matrix multiplication plus a bias followed by an activation. Softmax converts the output scores into probabilities per class (subtracting the row maximum first keeps `exp` numerically stable). Cross-entropy is low when the true class gets a high probability. These weights are random, so the loss is high; training would lower it step by step.
            """,
        ),
        ex(
            "Keras: MNIST digits in about 10 lines",
            '''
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
            ''',
            """
            MNIST has 60,000 training images of handwritten digits (28×28 pixels). The model flattens each image into 784 numbers, passes them through a 128-neuron ReLU layer, and outputs 10 softmax probabilities. `compile` chooses the optimiser and loss, `fit` trains for 3 epochs in batches of 64, and `evaluate` checks the 10,000 test images. TensorFlow can't run in the browser, so this is real output from running it locally; your numbers may differ slightly.
            """,
            runnable=False,
            local=True,
        ),
        ex(
            "PyTorch: tensors, nn.Module and a training loop",
            '''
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
            ''',
            """
            Tensors are PyTorch's arrays. `PassPredictor` subclasses `nn.Module` and defines its layers and its `forward` pass. Every epoch runs the classic loop: clear gradients, compute the loss, `backward()` to get gradients, `step()` to update the weights. The loss falls and accuracy climbs as the network learns the pass/fail rule. PyTorch can't run in the browser, so this is real output from running it locally.
            """,
            runnable=False,
            local=True,
        ),
    ],
    [
        mcq(
            "What does an activation function add to a neural network?",
            ["Non-linearity, so the network can learn complex patterns", "More training data", "Faster file loading", "A way to store weights"],
            "Non-linearity, so the network can learn complex patterns",
            "Without non-linear activations, stacked layers reduce to a single linear function.",
        ),
        mcq(
            "What is an epoch?",
            ["One complete pass over the whole training dataset", "One weight update", "One layer of the network", "One batch of 32 examples"],
            "One complete pass over the whole training dataset",
            "Each epoch contains many batches; after one epoch the model has seen every training example once.",
        ),
        mcq(
            "Which activation is usually used in the output layer for 10-class digit recognition?",
            ["Softmax", "ReLU", "Linear", "Step"],
            "Softmax",
            "Softmax turns the 10 output scores into probabilities that add up to 1.",
        ),
        mcq(
            "What happens if the learning rate is far too high?",
            ["The loss jumps around or explodes instead of decreasing", "Training becomes extremely slow but stable", "The model stops using activations", "Nothing changes"],
            "The loss jumps around or explodes instead of decreasing",
            "Huge steps overshoot the minimum of the loss, so training diverges.",
        ),
        out(
            "What is printed?",
            '''
            def relu(z):
                return max(0, z)
            values = [-3, 0, 2.5, -0.1, 7]
            print([relu(v) for v in values])
            ''',
            "ReLU keeps positive numbers and replaces negative ones with 0 (and 0 stays 0).",
        ),
        out(
            "What is the output?",
            '''
            import math
            scores = [2.0, 1.0, 0.1]
            exps = [math.exp(s) for s in scores]
            probs = [round(e / sum(exps), 2) for e in exps]
            print(probs, round(sum(probs)))
            ''',
            "Softmax gives the largest score the largest probability. The probabilities add up to 1 (shown rounded).",
        ),
        out(
            "A dataset has 60,000 images and the batch size is 100. What is printed?",
            '''
            samples, batch_size, epochs = 60000, 100, 3
            steps_per_epoch = samples // batch_size
            print(steps_per_epoch, steps_per_epoch * epochs)
            ''',
            "Each epoch takes 60000 / 100 = 600 batches (weight updates), so 3 epochs make 1800 updates.",
        ),
        fill(
            "Fill in the method that starts training a compiled Keras model.",
            '''
            # model = keras.Sequential([...])
            # model.compile(optimizer="adam", loss="sparse_categorical_crossentropy")
            model.____(x_train, y_train, epochs=5)
            ''',
            "fit",
            "`model.fit` runs the training loop over the data for the given number of epochs.",
            runs=False,
        ),
        fill(
            "Fill in the PyTorch call that computes gradients by backpropagation.",
            '''
            # optimizer.zero_grad()
            # loss = loss_fn(model(X), y)
            loss.____()
            # optimizer.step()
            ''',
            "backward",
            "`loss.backward()` fills each parameter's `.grad`; `optimizer.step()` then updates the weights.",
            runs=False,
        ),
        fill(
            "Fill in the NumPy function that applies ReLU to an array.",
            '''
            import numpy as np
            z = np.array([-2.0, 0.5, 3.0])
            print(np.____(0, z))
            ''',
            "maximum",
            "`np.maximum(0, z)` compares element by element, keeping positives and replacing negatives with 0.",
        ),
    ],
    [
        iv(
            "basic",
            "What is the difference between machine learning and deep learning?",
            """
            **Deep learning** is a subset of machine learning that uses **multi-layer neural networks**.

            - Classic ML (linear models, trees, XGBoost) usually needs **hand-crafted features** and works brilliantly on tabular data with modest dataset sizes.
            - Deep learning **learns features automatically** from raw data (pixels, audio, text), needs much more data and compute (often GPUs), and dominates images, speech and language.

            💡 Interview tip: say "for tabular data I'd try gradient boosting first"; it shows practical judgement.
            """,
        ),
        iv(
            "basic",
            "What is an activation function? Name common ones.",
            """
            An activation function transforms a neuron's weighted sum and introduces **non-linearity**:

            - **ReLU** `max(0, z)`: the default for hidden layers; fast, but neurons can "die" at 0.
            - **Sigmoid**: outputs 0-1; used for binary outputs; suffers from vanishing gradients when deep.
            - **Tanh**: outputs -1 to 1, centred at zero.
            - **Softmax**: converts a vector of scores into probabilities for multi-class output.
            - **Leaky ReLU / GELU**: variants used in modern networks and transformers.

            💡 Interview tip: explain *why* non-linearity matters (stacked linear layers collapse into one).
            """,
        ),
        iv(
            "basic",
            "What is the difference between an epoch, a batch and an iteration?",
            """
            - **Batch**: a subset of training examples processed together (for example 32).
            - **Iteration (step)**: one weight update, computed from one batch.
            - **Epoch**: one full pass over the entire training set.

            With 10,000 examples and a batch size of 100, one epoch is 100 iterations. Smaller batches give noisier but more frequent updates; larger batches use the GPU more efficiently.

            💡 Interview tip: working through the numeric example out loud shows you truly understand it.
            """,
        ),
        iv(
            "basic",
            "What is a loss function?",
            """
            A loss function measures **how wrong** the model's predictions are; training tries to minimise it.

            - **Mean squared error (MSE)**: regression, such as predicting prices.
            - **Binary cross-entropy**: two-class problems.
            - **Categorical / sparse categorical cross-entropy**: multi-class classification (one-hot vs integer labels).

            The loss guides learning through its gradients; metrics such as accuracy are for humans and aren't optimised directly.

            💡 Interview tip: distinguishing "loss is optimised, metrics are reported" is a sharp point.
            """,
        ),
        iv(
            "intermediate",
            "Explain backpropagation in simple terms.",
            """
            After a forward pass computes the loss, **backpropagation** works backwards through the network using the **chain rule** of calculus to compute the gradient of the loss with respect to every weight: how much the loss would change if that weight changed slightly. An optimiser (SGD, Adam) then moves each weight a little in the direction that reduces the loss.

            Frameworks do this automatically (**autograd**): in PyTorch, `loss.backward()` computes all the gradients.

            💡 Interview tip: saying "the chain rule applied layer by layer" is the concise core of the answer.
            """,
        ),
        iv(
            "intermediate",
            "TensorFlow or PyTorch: which would you choose and why?",
            """
            Both are excellent; the choice depends on context:

            - **PyTorch**: Pythonic and easy to debug, dominant in research and most new models, with the Hugging Face ecosystem built around it.
            - **TensorFlow/Keras**: very quick to prototype with `Sequential` and `fit`, mature deployment options (TF Serving, TF Lite for mobile, TF.js for browsers), common in established industry pipelines.

            Keras 3 can even run on top of PyTorch or JAX. Concepts transfer directly between them.

            💡 Interview tip: answer with criteria (team, deployment target, ecosystem) rather than a favourite.
            """,
        ),
        iv(
            "intermediate",
            "How do you prevent overfitting in neural networks?",
            """
            - **More data** and **data augmentation** (flips, crops and rotations for images)
            - **Dropout**: randomly switch off neurons during training
            - **Weight regularisation** (L2 / weight decay)
            - **Early stopping**: stop when the validation loss stops improving
            - **Smaller models** or fewer epochs
            - **Batch normalisation** (it also stabilises training)
            - **Transfer learning**: start from a pre-trained model

            Always monitor training versus validation curves.

            💡 Interview tip: name early stopping with a Keras callback (`EarlyStopping(patience=3)`); it's concrete.
            """,
        ),
        iv(
            "intermediate",
            "What does the optimizer do, and why is Adam popular?",
            """
            The optimizer decides **how to update weights** from their gradients. Plain **SGD** moves each weight by `learning_rate × gradient`. **Momentum** adds a running average of past gradients to smooth the path. **Adam** combines momentum with per-parameter adaptive learning rates, so it trains well with little tuning; the default `lr=0.001` often just works.

            SGD with momentum sometimes generalises slightly better for large vision models, so both are used.

            💡 Interview tip: mention that Adam is a good default but that the learning rate is still the key hyperparameter.
            """,
        ),
        iv(
            "advanced",
            "What are vanishing and exploding gradients?",
            """
            In deep networks, gradients are multiplied through many layers during backpropagation:

            - If factors are mostly **< 1** (as with saturated sigmoid/tanh), gradients **vanish** and early layers stop learning.
            - If factors are mostly **> 1**, gradients **explode**, giving huge, unstable updates (NaN losses).

            Remedies: ReLU-family activations, careful weight initialisation (He/Xavier), batch or layer normalisation, residual connections (ResNets) and gradient clipping, which is common for RNNs.

            💡 Interview tip: linking residual connections to vanishing gradients shows you know *why* ResNets work.
            """,
        ),
        iv(
            "advanced",
            "What is transfer learning and when would you use it?",
            """
            **Transfer learning** reuses a model pre-trained on a large dataset (ImageNet for images, BERT/GPT-style models for text) as the starting point for a new task. Typically you freeze the early layers (general features such as edges or grammar) and **fine-tune** the top layers on your smaller dataset.

            It's ideal when you have limited labelled data or compute: classifying crop diseases from a few thousand photos, for example, works far better than training from scratch.

            💡 Interview tip: mention freezing vs fine-tuning layers; that's the practical decision interviewers ask about.
            """,
        ),
    ],
    [
        prob(
            "dl-relu",
            "ReLU activation",
            "easy",
            """
            Write `relu(xs)` that applies the ReLU activation `max(0, x)` to every number in the list and returns a new list.

            **Example:** `relu([-2, 0, 3.5])` returns `[0, 0, 3.5]`.
            """,
            "relu",
            '''
            def relu(xs):
                """Apply max(0, x) to every value."""
                return xs
            ''',
            [
                ("([-2, 0, 3.5],)", "[0, 0, 3.5]"),
                ("([1, 2, 3],)", "[1, 2, 3]"),
                ("([],)", "[]"),
                ("([-0.5, -10],)", "[0, 0]"),
                ("([100, -100, 0.01],)", "[100, 0, 0.01]"),
            ],
            [
                "A list comprehension can apply the rule to each value.",
                "`max(0, x)` returns `0` for negatives and `x` otherwise.",
            ],
            '''
            def relu(xs):
                """Apply max(0, x) to every value."""
                return [max(0, x) for x in xs]
            ''',
        ),
        prob(
            "dl-softmax",
            "Softmax probabilities",
            "medium",
            """
            Write `softmax(xs)` that converts a list of scores into probabilities: `exp(x_i) / sum(exp(x_j))`, rounded to 3 places. Subtract the largest score from every score first, which gives the same result but avoids overflow for big numbers. Return `[]` for an empty list.

            **Example:** `softmax([1, 2, 3])` returns `[0.09, 0.245, 0.665]`.
            """,
            "softmax",
            '''
            import math


            def softmax(xs):
                """Return softmax probabilities rounded to 3 places."""
                total = sum(xs)
                return [x / total for x in xs]
            ''',
            [
                ("([1, 2, 3],)", "[0.09, 0.245, 0.665]"),
                ("([0, 0],)", "[0.5, 0.5]"),
                ("([],)", "[]"),
                ("([10, 0],)", "[1.0, 0.0]"),
                ("([1000, 999, 998],)", "[0.665, 0.245, 0.09]"),
            ],
            [
                "Compute `m = max(xs)` and `exps = [math.exp(x - m) for x in xs]`.",
                "Divide each value in `exps` by `sum(exps)` and round to 3 places.",
            ],
            '''
            import math


            def softmax(xs):
                """Return softmax probabilities rounded to 3 places."""
                if not xs:
                    return []
                m = max(xs)                                   # stability: largest exponent is e^0 = 1
                exps = [math.exp(x - m) for x in xs]
                total = sum(exps)
                return [round(e / total, 3) for e in exps]
            ''',
        ),
        prob(
            "dl-perceptron",
            "Train a perceptron",
            "hard",
            """
            Write `perceptron(X, y, epochs, lr)` that trains a single neuron with a step activation:

            - start with all weights `0.0` and bias `0.0`
            - for each epoch, for each example `(x, target)` in order: predict `1` if `w · x + b > 0`, else `0`; compute `error = target - prediction`; then update `w_i += lr * error * x_i` and `b += lr * error`

            Return `(weights rounded to 2 places as a list, bias rounded to 2 places)`.

            **Example:** learning the AND gate, `perceptron([[0, 0], [0, 1], [1, 0], [1, 1]], [0, 0, 0, 1], 10, 0.1)` returns `([0.2, 0.1], -0.2)`.
            """,
            "perceptron",
            '''
            def perceptron(X, y, epochs, lr):
                """Train a step-activation neuron; return (weights, bias) rounded to 2 places."""
                return [0.0] * len(X[0]), 0.0
            ''',
            [
                ("([[0, 0], [0, 1], [1, 0], [1, 1]], [0, 0, 0, 1], 10, 0.1)", "([0.2, 0.1], -0.2)"),
                ("([[0, 0], [0, 1], [1, 0], [1, 1]], [0, 1, 1, 1], 10, 0.1)", "([0.1, 0.1], 0.0)"),
                ("([[0, 0], [0, 1], [1, 0], [1, 1]], [0, 0, 0, 1], 1, 0.1)", "([0.1, 0.1], 0.1)"),
                ("([[2], [-1], [3], [-2]], [1, 0, 1, 0], 5, 0.5)", "([1.0], 0.5)"),
                ("([[0, 0], [0, 1], [1, 0], [1, 1]], [0, 0, 0, 1], 0, 0.1)", "([0.0, 0.0], 0.0)"),
            ],
            [
                "The weighted sum is `sum(w_i * x_i for w_i, x_i in zip(w, x)) + b`.",
                "Update only by the error: when the prediction is right, `error` is 0 and nothing changes.",
            ],
            '''
            def perceptron(X, y, epochs, lr):
                """Train a step-activation neuron; return (weights, bias) rounded to 2 places."""
                w = [0.0] * len(X[0])
                b = 0.0
                for _ in range(epochs):
                    for x, target in zip(X, y):
                        z = sum(wi * xi for wi, xi in zip(w, x)) + b
                        prediction = 1 if z > 0 else 0               # step activation
                        error = target - prediction
                        w = [wi + lr * error * xi for wi, xi in zip(w, x)]
                        b += lr * error
                return [round(wi, 2) for wi in w], round(b, 2)
            ''',
        ),
    ],
    [
        "Confused by activations? Ask me to compare ReLU, sigmoid and softmax with one example each.",
        "Not sure what an epoch or batch is? Give me your dataset size and I'll help you count.",
        "Loss not going down? Ask me about the learning rate and other things to check.",
        "Choosing between Keras and PyTorch? Tell me your goal and I'll hint which fits.",
    ],
)
