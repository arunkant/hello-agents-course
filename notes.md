Evolution of agents
1. Simple reflex Agent
- Decision based on condition-action rules designed by engineers, like a automatic thermostat.
Room Temp > Set Value => Activate Cooling system
Only rely on current perceputal input and has no memory or predictive capability. Digitized instinct - reliable and efficient but not suitalbe for complex tasks
Q. What should agent do if the current state of the environment is insufficient as the sole basis for decision making?

A. Concept of state
Agent has some internal world model and understand aspect of world which cannot be percieved directly. Like if a self driving car goes through tunnel, even if camera cannot percieve cars ahead or on curves, it will still maintain some memory of things. Making decision based on more then instantaneous perception but more coherent understanding of world
(works on past memory + present perception)

Only understanding world is not enough though. This leads to Goal-based Agents. Here agent not only passivly reacts to environment but actively and proactively select actions that can lead to specific future state. (future planning)

Now real world goals are often not singular. For e.g. we may not only want to reach office, we may also want to take shortest path, most fuel efficient path or least congested path. When multiple goals need to be balanced, utility based agents emerge. They assign utility to every possible world state. Agent core goal is not only to achieve specific state but also to maximize expected utility.

So far all agents rely on prior knowledge of human designer for their core decision making logic, whether rules, models or utility functions. What if agent could learn autonomously learn these as it iteract with environment without relying on preset? This lead to idea of *Learning Agents* and *Reinforcement Learning* is the most representative idea to realize this.

Learning agent contains a performance element and learning element. Learning element continously modifies the performance elements decision making strategy by observing the results of the performance elements actions in the environment.

# New paradigm driven by LLMs
traditional agetns -> engineers explicit programming and knowledge construction and their behaviour patterns are deterministic and bounded. While LLM agents throught pre-training on massive data, have acquired implicit world models and powerful emergent capabilities, handle complex tasks in more general way


# Types of agents

## classification based on Internal decision architecture
reactive -> model-based -> goal based -> utility based
(learning capability is meta-capability that can be used with any of above types)

## Classification based on time and reactivity
- Reactive agents -> response to environment stimuli with low decision latancy (vehicle airbag, high frequency trading). Suffer from short sightedness due to long term planning and multi step complex tasks coordination

- Deliberative Agents
Agent engage in complex thinking and planning before acting. Goal based and utility based agents are typical deliberative agents. Suffer from hight time and computational costs

- Hybrid Agents
Most real world agents require both immidiate reaction as well as long term planning. A classical hybrid architecture is hierarchical design: A lower layer is fast reactive module which handle emergencies and basic action and upper layer for deliberative planning. Modern LLM agent demonstrate a more flexible hybrid mode. They typically operate in a think-act-observe loop

* Reasoning: in the thinking phase, agent analyze the current situation and plan the next action (deliberate process)
* acting and observing: In this phase, agent interact with external tools or the environment and immidiately receives feedback. (reactive process)


## Classification based on Knowledge Representation
- Symbolic AI
Symbolism (traditional AI) core belief is intelligence stems from logical operations on symbols. These symbols are human readable entities (words, concepts) and operations follow strict logical rules. Main advantage is transparency and interpretability. It's Achilles heel lies in fragility, it relies on complete rule system but real world is full of ambiguity and exceptions and any new situation not covered can lead to system failure. It is also called *Knowledge aquisition bottleneck*

- Sub-symbolic AI (connectionism)
Here knowledge is not explicit rules but implicitly distributed in a complex network composed of numerous neurons, representing statistical patterns learned from massive data (neural netowrk and deep learning are it's representatives). It's power lies in pattern recognition capability and robustness to noisy data. However it is opaque and seen as black-box. Also poor performance on pure logical reasoning tasks and hallucinate

- Neuro-Symbolic AI
combines both. Fast system (pattern recognition). Slow logic based mode

# Task environment definition
## PEAS model
Performance measure, Environment, Actuators and Sensors

# Difference between Workflow and Agent
Workflow makes AI execute instructions step by step, while Agent gives AI freedom to automonously achieve goals

