###
1. What exactly is an Agent?
2. Understanding the important Agent attributes
    - 2.1 name
    - 2.2 instructions
        - Instructions can be dynamically generated.
    - 2.3 Model
        - The model determines the agent's capabilities and performance.
        - can create two agents with identical configurations but different models
    - 2.4 Tools
        - Tools enable the agent to perform specific tasks.
        - Giving an agent a tool does not mean that the tool will necessarily be called.
        - values (auto, required, none, specific tool name)
            - Use 'required' carefully. It forces tool selection, not necessarily selection 
            of the tool you would consider logically appropriate. 'auto' should suffice mostly.
    - 2.5 model_settings
        - The 'model' attribute tells the SDK which model to use
        - model_settings controls how that model is invoked. (temperature, top_p, tool_choice etc)
    - 2.6 output_type — an important feature provided by SDK.
        - This is particularly useful when building agents that interact with:
            - Databases
            - REST APIs
            - Business applications
            - Other Python functions
3. A few concepts beyond the basic attributes
   * 3.1 Agent is reusable
   * 3.2 Agent is not a conversation (does not maintain state between interactions)
   * 3.3 Context: dependency injection
        - The context is supplied during execution, not when creating the Agent



