from openai import OpenAI
import asyncio
import os
import argparse 
import json
import time
def call(client,args,prompt):
    
    

        response = client.responses.create(
            model=args.model,
            input=[prompt],
            max_output_tokens=args.max_tokens,
            reasoning={"effort": args.reasoning}


        )

        return response.output_text


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--model", help="Name of model",type=str)
    parser.add_argument("--prompts",help="json file",type=str)
    parser.add_argument("--reasoning",help="reasoning level",type=str)
    parser.add_argument("--max_tokens",type=int)
    parser.add_argument("--rate_limit",type=int)
    
    
    args=parser.parse_args()
    
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY")
        )
    
    with open(args.prompts, 'r') as file:
        prompts = json.load(file)
    print(prompts[0])
    
    results=[call(client,args,prompt) for prompt in prompts]
    
    print(results)

if __name__=="__main__":
    
    start_time=time.perf_counter()
    main()
    end_time=time.perf_counter()
    print(f"total time: {end_time-start_time:.2f}")