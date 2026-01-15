# History of Agents
- Physical Symbol System Hypothesis 1976
Allen Newell and Herbert A simon
*sufficiency Assertion* Any physical symbol system has sufficient means to produce general intelligent behaviour
Necessity Assertion: Any general intelligent system is essentially physical symbol system

- Expert Systems: Encode expert knoledge and experience into computer programs
Has 2 components
Knowledge Base: Store the domain expert knowledge. Knowledge representation is key to building knowledge base. Most common used knowledge representation method is *production rules* i.e. a series of IF-THEN conditional statements.

IF (patient has fever) AND (cough) THEN (respiratory infection)

Inference Engine is core computational engine, general program whose task is to find and apply relevent rules in knowledge base on facts provided by user and deriving new conclusions
- Forward chaining: Starting from known facts, continously matching if parts of rules, 
- Backwards chaining: Start from hypothetical goal and finding rules that can derive that goal. 

## MYCIN System