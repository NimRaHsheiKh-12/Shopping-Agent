import chainlit as cl
from main import Runner, config

@cl.on_message
async def main(message: str):
    # Directly call Runner.run without await to test sync behavior
    result = Runner.run("shopping assistant", message, run_config=config)
    
    # Agar result.final_output exist nahi karta, str(result) send karo
    output = getattr(result, "final_output", str(result))
    await cl.send_message(output)
