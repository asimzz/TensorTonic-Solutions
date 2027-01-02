# <span style="font-size: 20px;">VAE Decoder</span>

<span style="font-size: 14px;">The decoder is the generative half of a Variational Autoencoder. Given a latent code $z$ sampled from the latent space, the decoder maps it back to the data space to produce a reconstruction $\hat{x}$. In Kingma and Welling (2014), this is the learned conditional distribution $p_\theta(x|z)$, the component that gives VAEs their generative power.</span>

---

## <span style="font-size: 16px;">What It Is</span>

<span style="font-size: 14px;">The VAE decoder takes a low-dimensional latent vector $z$ and transforms it into a reconstruction $\hat{x}$ that lives in the original data space. If the input data has dimensionality $D$ (for example, a flattened 28x28 MNIST image has $D = 784$) and the latent space has dimensionality $L$ (typically much smaller, such as $L = 2$ or $L = 10$), the decoder is a function $f: \mathbb{R}^L \to \mathbb{R}^D$ that expands the compressed representation back to full size.</span>

<span style="font-size: 14px;">In probabilistic terms, the decoder parameterizes the conditional distribution $p_\theta(x|z)$. Given a specific latent code $z$, it outputs the parameters of a distribution over data $x$. For data whose features lie between zero and one, such as pixel intensities, a Bernoulli output assumption is used, and the decoder outputs one probability $\hat{x}_j \in (0, 1)$ for every feature. For continuous data with a Gaussian output assumption, the decoder would instead output the mean $\mu_{x|z}$ of a Gaussian, and the reconstruction loss would become a squared error between the decoder output and the true data point.</span>

<span style="font-size: 14px;">This problem implements the simplest Bernoulli decoder, which is one affine transformation (a matrix product plus a bias) followed by an elementwise sigmoid. The paper uses deeper networks with a hidden layer, but the single-layer version isolates the core concept of mapping from latent space to data space without the complexity of hidden layers.</span>

---

## <span style="font-size: 16px;">Key Equations</span>

### <span style="font-size: 14px;">The Reconstruction</span>

<span style="font-size: 14px;">The decoder multiplies the latent vectors by a weight matrix, adds a bias to every row, and applies the sigmoid function elementwise:</span>

$$
\hat{x} = \sigma(zW + b), \qquad \sigma(a) = \frac{1}{1 + e^{-a}}
$$

<span style="font-size: 14px;">where $z \in \mathbb{R}^{B \times L}$ is the batch of latent vectors, $W \in \mathbb{R}^{L \times D}$ is the decoder weight matrix, $b \in \mathbb{R}^{D}$ is the decoder bias, and $\hat{x} \in (0, 1)^{B \times D}$ is the batch of reconstructed feature probabilities. The values $zW + b$ before the sigmoid are called logits.</span>

### <span style="font-size: 14px;">The Generative Model $p_\theta(x|z)$</span>

<span style="font-size: 14px;">In the probabilistic framework of Kingma and Welling (2014), the decoder defines a conditional likelihood. With a Bernoulli assumption, every feature $x_j$ is treated as an independent Bernoulli variable whose probability is the decoder output $\hat{x}_j$:</span>

$$
p_\theta(x|z) = \prod_{j=1}^{D} \hat{x}_j^{\,x_j} (1 - \hat{x}_j)^{1 - x_j}, \qquad \hat{x} = \sigma(zW + b)
$$

<span style="font-size: 14px;">The negative log-likelihood of this distribution is the binary cross-entropy between the data and the reconstruction:</span>

$$
-\log p_\theta(x|z) = -\sum_{j=1}^{D} \left[ x_j \log \hat{x}_j + (1 - x_j) \log (1 - \hat{x}_j) \right]
$$

<span style="font-size: 14px;">Minimizing binary cross-entropy is equivalent to maximizing the log-likelihood under the Bernoulli output assumption. For continuous data the decoder output is often treated as the mean of a Gaussian with a fixed variance instead, and the negative log-likelihood then reduces to a squared error $\|x - \hat{x}\|^2$ up to a constant.</span>

---

## <span style="font-size: 16px;">The Generative Model</span>

<span style="font-size: 14px;">The decoder is where the "generative" in "generative model" comes from. The encoder compresses data into latent codes, but the decoder is the component that can produce new data. Once trained, the decoder can take any point $z$ in the latent space and produce a plausible data point $\hat{x}$.</span>

<span style="font-size: 14px;">The generative process works in two stages. First, sample a latent code from the prior distribution $z \sim p(z) = \mathcal{N}(0, I)$. Second, pass this sampled $z$ through the decoder to get $\hat{x} = f_\theta(z)$. The quality of generation depends entirely on how well the decoder has learned to map from the latent space to the data space.</span>

<span style="font-size: 14px;">During training, the decoder receives $z$ values produced by the encoder via the reparameterization trick: $z = \mu + \epsilon \odot \sigma$ where $\epsilon \sim \mathcal{N}(0, I)$. The KL divergence term in the ELBO loss regularizes the encoder's output distribution to stay close to $\mathcal{N}(0, I)$, ensuring that the latent space is structured in a way that the decoder can generalize to unseen $z$ values at generation time.</span>

---

## <span style="font-size: 16px;">Why One Layer and a Sigmoid</span>

<span style="font-size: 14px;">This problem uses a single affine transformation $zW + b$ followed by a sigmoid, with no hidden layers. This is a deliberate simplification that isolates the decoder's essential role, which is to expand a code of latent dimension $L$ into $D$ feature probabilities.</span>

<span style="font-size: 14px;">The logits $zW + b$ depend linearly on the latent code, and the sigmoid only squashes each logit into $(0, 1)$ one feature at a time. A single-layer decoder therefore cannot model interactions between latent coordinates. If the true data distribution requires richer nonlinear mappings (as virtually all real-world data does), it will produce blurry, low-quality reconstructions. It captures principal directions of variation, similar to PCA, but cannot model curved manifolds or sharp transitions.</span>

<span style="font-size: 14px;">The original paper uses multi-layer neural networks with nonlinear activations for both the encoder and decoder. In the MNIST experiments, Kingma and Welling use a 500-unit hidden layer with tanh activation followed by a sigmoid output layer. The sigmoid constrains outputs to $(0, 1)$, matching the pixel intensity range and the Bernoulli probabilities. The version here keeps the sigmoid output layer and removes the hidden layer to focus on the core latent-to-data mapping.</span>

---

## <span style="font-size: 16px;">Decoder as Inverse of Encoder</span>

<span style="font-size: 14px;">The encoder compresses data from $\mathbb{R}^D$ down to $\mathbb{R}^L$. The decoder expands from $\mathbb{R}^L$ back to $\mathbb{R}^D$. These are conceptual inverses, but not mathematical inverses.</span>

<span style="font-size: 14px;">Ignoring the biases and the sampling noise for a moment, if the encoder applies $z = xW_{\text{enc}}$ and the decoder applies $\hat{x} = \sigma(zW_{\text{dec}})$, the decoder logits are $xW_{\text{enc}}W_{\text{dec}}$. The product $W_{\text{enc}}W_{\text{dec}} \in \mathbb{R}^{D \times D}$ has rank at most $L$, so when $L < D$ every logit vector lies in an $L$-dimensional subspace and the decoder cannot reproduce every input exactly. The decoder finds the best approximation, not an exact inverse.</span>

<span style="font-size: 14px;">The encoder and decoder have separate, independently learned weight matrices. Nothing in the training procedure forces $W_{\text{dec}} = W_{\text{enc}}^T$. Some autoencoder variants (called **tied-weight autoencoders**) enforce this relationship, but the standard VAE does not. Each matrix is free to learn whatever mapping minimizes the combined reconstruction and KL loss.</span>

<span style="font-size: 14px;">The asymmetry extends to the probabilistic interpretation. The encoder approximates the posterior $q_\phi(z|x)$, while the decoder defines the likelihood $p_\theta(x|z)$. The encoder learns to infer latent codes that explain observed data; the decoder learns to generate data that matches observed examples.</span>

---

## <span style="font-size: 16px;">The Latent Space</span>

<span style="font-size: 14px;">The latent space is the low-dimensional continuous space that the decoder reads from. Its properties directly determine the quality and usefulness of the decoder's output.</span>

* <span style="font-size: 14px;">**Low-dimensional:** The latent space typically has far fewer dimensions than the data space. For MNIST ($D = 784$), $L = 2$ or $L = 10$ is common. This compression forces the model to learn a compact representation capturing only the most important factors of variation.</span>
* <span style="font-size: 14px;">**Continuous:** Unlike discrete representations such as cluster assignments, the VAE latent space is continuous. Small movements in latent space produce small changes in the decoder output. Moving from $z = [0.5, 0.3]$ to $z = [0.6, 0.3]$ produces a subtle change in reconstruction, not a sudden jump.</span>
* <span style="font-size: 14px;">**Smooth:** Points nearby in latent space produce similar outputs. This enables **interpolation**: given two latent codes $z_1$ and $z_2$, decoding points along $z_t = (1-t)z_1 + tz_2$ for $t \in [0, 1]$ produces a smooth transition between the two reconstructions.</span>
* <span style="font-size: 14px;">**Regularized:** The KL divergence term prevents the encoder from mapping data to narrow, isolated regions. Without regularization, large gaps would appear where the decoder has never seen any $z$ value, causing generation from those gaps to produce garbage. The KL term ensures the latent space is densely covered.</span>

---

## <span style="font-size: 16px;">Paper Context</span>

<span style="font-size: 14px;">Kingma and Welling (2014) introduce the VAE in "Auto-Encoding Variational Bayes." The decoder (generative model) is one of three core components, alongside the encoder (recognition model) and the reparameterization trick.</span>

<span style="font-size: 14px;">In the paper, the generative model $p_\theta(x|z)$ plays the role of the decoder and learns to reconstruct the input from the latent representation. The decoder outputs the parameters of a distribution over $x$, and the reconstruction loss derives from the negative log-likelihood of this distribution.</span>

<span style="font-size: 14px;">The decoder appears in the ELBO objective:</span>

$$
\mathcal{L}(\theta, \phi; x) = \mathbb{E}_{q_\phi(z|x)}[\log p_\theta(x|z)] - D_{KL}(q_\phi(z|x) \| p(z))
$$

<span style="font-size: 14px;">The first term is the expected reconstruction log-likelihood, which the decoder directly controls. Maximizing this term pushes the decoder to produce reconstructions that match the input. The decoder's weights $\theta$ only appear in the first term; the second term regularizes the encoder.</span>

<span style="font-size: 14px;">The paper emphasizes that "the true posterior $p_\theta(z|x)$ is intractable" when the decoder is a neural network with nonlinear hidden layers. This intractability motivates the variational approach: computing the exact posterior requires integrating over all possible $z$ values weighted by the decoder likelihood, and this integral has no closed-form solution for nonlinear decoders.</span>

<span style="font-size: 14px;">For binary data like binarized MNIST, the paper uses a Bernoulli likelihood with a sigmoid output, which is the decoder built in this problem, and the reconstruction loss is the binary cross-entropy. When the decoder output is treated as the mean of a Gaussian $p_\theta(x|z) = \mathcal{N}(x; \mu_\theta(z), I)$ instead, the log-likelihood simplifies to a negative squared error.</span>

---

## <span style="font-size: 16px;">Numerical Example</span>

<span style="font-size: 14px;">Consider a decoder with latent dimension $L = 2$ and output dimension $D = 4$. The weight matrix $W$ has shape $(2, 4)$ and the bias $b$ has shape $(4,)$.</span>

### <span style="font-size: 14px;">Setup</span>

$$
W = \begin{bmatrix} 0.3 & -0.1 & 0.5 & 0.2 \\ -0.2 & 0.4 & 0.1 & -0.3 \end{bmatrix}
$$

$$
b = \begin{bmatrix} 0.1 & -0.2 & 0.0 & 0.3 \end{bmatrix}
$$

<span style="font-size: 14px;">and a single latent vector $z = \begin{bmatrix} 1.0 & -0.5 \end{bmatrix}$.</span>

### <span style="font-size: 14px;">Computing the Reconstruction</span>

<span style="font-size: 14px;">The first step is the matrix product $zW$, of shape $(1, 2) \times (2, 4) = (1, 4)$. For each output dimension $j$, compute the dot product of $z$ with column $j$ of $W$:</span>

<span style="font-size: 14px;">$(zW)_0 = 1.0 \times 0.3 + (-0.5) \times (-0.2) = 0.3 + 0.1 = 0.4$</span>

<span style="font-size: 14px;">$(zW)_1 = 1.0 \times (-0.1) + (-0.5) \times 0.4 = -0.1 - 0.2 = -0.3$</span>

<span style="font-size: 14px;">$(zW)_2 = 1.0 \times 0.5 + (-0.5) \times 0.1 = 0.5 - 0.05 = 0.45$</span>

<span style="font-size: 14px;">$(zW)_3 = 1.0 \times 0.2 + (-0.5) \times (-0.3) = 0.2 + 0.15 = 0.35$</span>

<span style="font-size: 14px;">Adding the bias gives the logits $zW + b = [0.5, -0.5, 0.45, 0.65]$. The sigmoid then maps each logit to a probability, for example $\sigma(0.5) = 1 / (1 + e^{-0.5}) = 0.6225$.</span>

### <span style="font-size: 14px;">Result</span>

$$
\hat{x} = \sigma\left(\begin{bmatrix} 0.5 & -0.5 & 0.45 & 0.65 \end{bmatrix}\right) = \begin{bmatrix} 0.6225 & 0.3775 & 0.6106 & 0.6570 \end{bmatrix}
$$

<span style="font-size: 14px;">A 2-dimensional latent vector has been expanded to a 4-dimensional reconstruction. Each logit is a linear combination of the two latent dimensions, weighted by the corresponding column of $W$ and shifted by the bias, and every output lies strictly between zero and one.</span>

### <span style="font-size: 14px;">Batch Example</span>

<span style="font-size: 14px;">With two latent vectors $z = \begin{bmatrix} 1.0 & -0.5 \\ 0.0 & 1.0 \end{bmatrix}$, the first row produces $[0.6225, 0.3775, 0.6106, 0.6570]$ as above. For the second row, $z = [0, 1]$ gives $zW = [-0.2, 0.4, 0.1, -0.3]$, which is simply the second row of $W$. Adding the bias gives the logits $[-0.1, 0.2, 0.1, 0.0]$, and the sigmoid gives $[0.4750, 0.5498, 0.5250, 0.5000]$. Each row of $W$ acts as a basis vector in logit space, and the latent coordinates $z$ specify how to combine these basis vectors before the bias and the sigmoid are applied.</span>

---

## <span style="font-size: 16px;">Generation</span>

<span style="font-size: 14px;">The entire point of the VAE framework is generation: producing new data points that resemble the training distribution but are not copies of any training example. The decoder makes this possible.</span>

### <span style="font-size: 14px;">The Generative Process</span>

<span style="font-size: 14px;">1. **Sample from the prior:** draw $z \sim \mathcal{N}(0, I)$ in the latent space</span>

<span style="font-size: 14px;">2. **Decode:** compute $\hat{x} = \sigma(zW + b)$</span>

<span style="font-size: 14px;">3. **Output:** $\hat{x}$ is the generated data point</span>

<span style="font-size: 14px;">No encoder is needed at generation time. The encoder's role is purely during training, where it maps data points to latent codes for the decoder to learn from. Once trained, the decoder operates independently with random $z$ samples.</span>

### <span style="font-size: 14px;">Why the Prior Matters</span>

<span style="font-size: 14px;">The choice of prior $p(z) = \mathcal{N}(0, I)$ is critical. During training, the KL divergence term pushes the encoder's output distribution toward $\mathcal{N}(0, I)$, so the decoder sees approximately standard-normally distributed $z$ values. At generation time, sampling $z \sim \mathcal{N}(0, I)$ produces inputs from the same distribution the decoder was trained on, ensuring reasonable outputs.</span>

<span style="font-size: 14px;">If the encoder were allowed to map training data to arbitrary, tightly clustered regions (which would happen without the KL term), random samples from $\mathcal{N}(0, I)$ would land in regions the decoder has never seen, producing nonsensical output. The KL regularization ensures the decoder's training distribution matches its generation distribution.</span>

---

## <span style="font-size: 16px;">Pitfalls</span>

* <span style="font-size: 14px;">**Wrong weight dimensions.** The decoder weight matrix must have shape $(L, D)$ where $L$ is the latent dimension and $D$ is the output dimension. A common mistake is transposing this to $(D, L)$, which attempts to multiply a $(B, L)$ latent matrix by a $(D, L)$ weight, causing a shape mismatch. The weight's first dimension must match $z$'s last dimension.</span>

* <span style="font-size: 14px;">**Confusing encoder and decoder weights.** The encoder weight matrix has shape $(D, L)$ (data-to-latent), the decoder has shape $(L, D)$ (latent-to-data). These are separate learned parameters. Using the encoder's weight matrix in the decoder produces outputs with the wrong dimensionality.</span>

* <span style="font-size: 14px;">**Missing or wrong output activation.** This problem specifies a Bernoulli decoder, so the sigmoid must be applied to every logit. Returning the raw logits gives values outside $(0, 1)$, and tanh maps logits to $(-1, 1)$, so neither can be a Bernoulli probability. The bias must be added before the sigmoid, because $\sigma(zW) + b$ is a different function from $\sigma(zW + b)$.</span>

* <span style="font-size: 14px;">**Generating from the wrong distribution.** When using the decoder for generation, latent vectors must be sampled from $\mathcal{N}(0, I)$. Sampling from a uniform distribution or a Gaussian with non-unit variance produces $z$ values outside the decoder's training distribution. For example, $z \sim \mathcal{N}(0, 10I)$ produces latent vectors with magnitudes roughly 10 times larger than training, leading to wildly incorrect reconstructions.</span>

* <span style="font-size: 14px;">**Forgetting the batch dimension.** The decoder should handle batched inputs where $z$ has shape $(B, L)$. Passing a 1D vector of shape $(L,)$ without reshaping to $(1, L)$ produces output of shape $(D,)$ instead of $(1, D)$.</span>

* <span style="font-size: 14px;">**Expecting perfect reconstruction.** When $L < D$, the decoder cannot perfectly reconstruct every input. The encoding is lossy, and the decoder logits are confined to an $L$-dimensional subspace. A Bernoulli decoder also outputs probabilities strictly between zero and one, so even a binary input of exact zeros and ones is only approached, never matched.</span>

---