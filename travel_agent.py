import requests
import json
import os
from tavily import TavilyClient
from openai import OpenAI
import re
from dotenv import load_dotenv

load_dotenv()

from colorama import Fore, Back, Style, init

# Initialize colorama (especially important for Windows)
init(autoreset=True)


AGENT_SYSTEM_PROMPT = """
You are an intelligent travel assistant. Your task is to analyze user rqeuests and use available tools to solve problems step by step.
# Available Tools:
- get_weather(city: str): Query real time weather for a specific city
- get_attraction(city: str, weather: str): Search for recommended tourist attractions based on city and weather.

# Action Format:
Your response must strictly follow the following format. First is your thinking process, then the specific action you want to execute.
Thought: [Here is your thinking process and next step plan]
Action: [Here is tool you want to call, in the format function_name(arg_name="arg_value")]

# Task completion:
when you have collected enough information to answer the user's final question, you must use `finish(answer="...")` after your Action: field to output final answer.

Let's begin!
"""

def get_weather(city: str) -> str:
    """
    Query real weather information by calling wttr.in API.
    
    :param city: city name
    :type city: str
    :return: Weather in the city
    :rtype: str
    """
    url = f"https://wttr.in/{city}?format=j1"
    try:
        # Make network request
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        current_condition = data['current_condition'][0]
        weather_desc = current_condition['weatherDesc'][0]['value']
        temp_c = current_condition['temp_C']
        return f"{city} current weather: {weather_desc}, temperature {temp_c} degrees Celsius"
    except requests.exceptions.RequestException as e:
        return f"Error: Network problem encountered when querying weather - {e}"
    except (KeyError, IndexError) as e:
        return f"Error: Failed to parse weather data, city name may be invalid - {e}"

def get_attraction(city: str, weather: str) -> str:
    """
    Based on city and weather, use Tavily API to search and return attraction recommendations.
    
    :param city: city name
    :type city: str
    :param weather: current weather
    :type weather: str
    :return: attractions
    :rtype: str
    """
    api_key = os.environ.get("TAVILY_API_KEY")
    if not api_key:
        return "Error: TAVILY_API_KEY environment variable not configured."
    tavily = TavilyClient(api_key=api_key)
    
    # 3. construct a precise query
    query = f"'{city}' most worthwhile and tourist attractions and reasons in '{weather}' weather"
    response = tavily.search(query=query, search_depth='basic', include_answer=True)
    
    # Tavily's return results are already very clean and can be used directly
    if response.get("answer"):
        return response["answer"]
    formatted_results = []
    for result in response.get("results", []):
        formatted_results.append(f"- {result['title']}: {result['content']}")
    if not formatted_results:
        return "Sorry, no relevent tourist attraction recommendations found."
    return "Based on search, found the following information for you:\n" + "\n".join(formatted_results)

available_tools = {
    "get_weather": get_weather,
    "get_attraction": get_attraction
}

class OpenAICompatibleClient:
    """
    class for calling any LLM service compatable with OpenAI interface
    """
    def __init__(self, model: str, api_key: str, base_url: str):
        self.model = model
        self.client = OpenAI(api_key=api_key, base_url=base_url)

    def generate(self, prompt: str, system_prompt: str) -> str:
        """Call LLM API to generate response"""
        try:
            messages = [
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': prompt}
            ]
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                stream=False
            )
            answer = response.choices[0].message.content
            print("LLM responded successfully")
            return answer
        except Exception as e:
            print(f"Error occured when calling LLM API: {e}")
            return "Error: Error occured when calling language model service."

if __name__ == "__main__":
    API_KEY = os.environ.get("API_KEY")
    BASE_URL = os.environ.get("BASE_URL")
    MODEL_ID = os.environ.get("MODEL_ID")
    llm = OpenAICompatibleClient(
        model=MODEL_ID,
        api_key=API_KEY,
        base_url=BASE_URL
    )

    user_prompt = "Hello, please help me check today's weather in Singapore, and then recommend a suitable tourist attraction based on the weather."
    prompt_history = [f"user request: {user_prompt}"]
    print(f"user input: {user_prompt}")

    # run the main loop
    for i in range(5): # max loops
        print(f"--- loop {i+1} ---\n")
        full_prompt = "\n".join(prompt_history)
        # call llm
        llm_output = llm.generate(full_prompt, system_prompt=AGENT_SYSTEM_PROMPT)
        print(f"model output: {llm_output}")

        # parse and execute action
        action_match = re.search(r"Action: (.*)", llm_output, re.DOTALL)
        if not action_match:
            print("Parse error: Action not found in model output.")
            break
        action_str = action_match.group(1).strip()
        if action_str.startswith('finish'):
            final_answer = re.search(r'finish\(answer="(.*)"\)', action_str, re.DOTALL).group(1)
            print(Fore.RED + f"Task compeleted, final answer: {final_answer}")
            break

        tool_name = re.search(r"(\w+)\(", action_str).group(1)
        args_str = re.search(r"\((.*)\)", action_str).group(1)
        kwargs = dict(re.findall(r'(\w+)="([^"]*)"', args_str))
        if tool_name in available_tools:
            observation = available_tools[tool_name](**kwargs)
        else:
            observation = f"Error: Undefined tool '{tool_name}'"
        
        # record observation
        observation_str = f"Observation: {observation}"
        print(f"{observation_str}\n" + "="*40)
        prompt_history.append(observation_str)