import openai
from dotenv import load_dotenv
import os
import requests

load_dotenv()
openai.api_key = os.getenv('OPENAI_API_KEY')


stablediffusion_api_key = os.getenv('DREAMSTUDIO_KEY')




def chatgpt(user_input, system_settings, chunk):
    if chunk:
        content = split_string_into_chunks(user_input, 3000)
    else:
        content = [user_input]
    for x in content:
        response = openai.chat.completions.create(
            model='gpt-3.5-turbo',
            messages=[{'role': 'system', 'content': system_settings},
                    {'role': 'user', 'content': user_input}],
            stream=True  
        )
        for x in response:
            if x.choices[0].finish_reason!= 'stop':
                yield x.choices[0].delta.content 
    


def split_string_into_chunks(user_input, chunk_size):
    chunks=[]
    string_length=len(user_input)
    for i in range(0,string_length,chunk_size):
        if i+chunk_size<=string_length:
            chunks.append(user_input[i:i+chunk_size])
        else:
            chunks.append(user_input[i:string_length])
        
    return chunks


