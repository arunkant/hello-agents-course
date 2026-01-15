Statistical language model and N-Gram Idea

before deep learning, stat model were mainstream of language models. The core Idea is that probablity of a sentence apperieng is equal the product of the conditional prob of each world in the santance

S = w1 w2 w3 ... wm

P(S) = P(w1) * P(w2 | w1) * ... * P (wm | w1,w2,...,wm)

This is the chain rule of probability. Directly calculating/estimating P (wm | w1,...,wm) is too difficult to estimate from a corpus as word sequence may not appear in training data

Markov assumption: Approx that word probablity of appearing is only related to limited n-1 words before it. Language models built on this are called n-gram models

Bigram (N=2)
Trigram (N=3)

These probablities can be calculated through *Maximum likelihood Estimation (MLE)* in large corpora

P (wi | wi-1)  = Count(wi-1, wi) / Count(wi-1)

Count(wi-1, wi) = Total number of word pair wi-1, wi appears in corpus

Count(wi-1) = Total number of time wi-1 appears in corpus

Flows with N-gram models
1. Data sparsity: if word sequence never appeared in corpus, it's prob is zero. It can be alleviated through smoothing techniques, it cannot be eradicated

2. Poor Generalization: Model cannot generalize or cannot understand semantic similarity between words. Even if word `agent learns` appear many times in corpus, it cannot generalize it's knowledge to semantically similar words like `robot learns`



Neural Network Language models and word embeddings:
fundamental flow in N-gram models is that they treat words as isolated, discreat symbols. To overcome this problem, researchers turned to NN and proposed an idea, represent words with continous vectors. In 2003 the Feed Forward Neural Netowrk Language model proposed by Bengio et al. was a milestone

Core Idea:
1. Build a semantic space: Create a high dim continous vector space, then map each word in vocab to a point in the space. this point is called *Word Embedding* or word vector. In this space, semantic similar words have vector that are close together in position like robot and agent. words like apple and agent wil be far apart

2. Learn the mapping from context to the next word: Utilize the powerful fitting ability of neural networks to learn function whose input is word vectors of previous n - 1 words and output is probablity distribution of each word in vocab appearing after the current context

Word embedding are learn while training the model
To check similarity between word vectors, we use cosign similarity
1 = complete correlation
0 = no correlation
-1 = negative correlation

Limilations of NN language models: Fixed context window.
Solution: Recurrent NN and LSTM (Long short term memory netowrks)

RNN introduce hidden state: each input is combined with it's memory from previous moment (hidden state from previous time step), generate a new memory and pass it to next step.
Flow: *Long term dependency problem* during training, for RNN, depth of depth of network is length of sequence. For long sequence gradient goes throught multiple multiplications during backward propogation and rapidly approach zero (gradient vanishing) or become extermely large (gradient explosion). It prevents the model from effectively learning the impact of early sequence information on later outputs and hard to learn long-distance dependencies

Solution: LSTM. Core Idea Cell state and Gating Mechanism
Gates are small neural networks that can learn how to selectively let information through, thereby controlling the addition and removal of information in the cell state
- Forget Gate: Decide which info to discard from the cell state of previous moment
- Input Gate: Decide which new information from the current input to store in the cell state
- Output Gate: Decide which info to output to the hidden state


# Transformer Architecture Analysis
problem with RNN/LSTM is that it must process data sequentially. It hinder scaling and training speed as it cannot do large scale parallal computation

Encoder: The task is to understand the entire input sequence and ultimately generate a vector representation rich in contextual information for each token

- Decoder: The task is to generate the target sequence. It references the preceding text it has already generated and consults the encoder's understanding results to generate the next word. (Autoregression?)

# From self attention to MultiHead Attn

