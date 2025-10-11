from pydantic_ai import Agent
from pydantic_ai.models.groq import GroqModel
from pydantic_ai.providers.groq import GroqProvider
from dataclasses import dataclass
from configs import GROQ_KEY


@dataclass
class MyDeps:
    api_key: str
    model: GroqModel


model = GroqModel('llama-3.3-70b-versatile', provider=GroqProvider(api_key=GROQ_KEY))

agent = Agent(
    model=model,
    instructions=('You are a helpful assistant that always responds in Portuguese.'
    )
  
)

result = agent.run_sync('Por favor, responda a data e hora atual para confirmar que está funcionando')
print(result.output)
