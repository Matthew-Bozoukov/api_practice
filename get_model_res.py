from openai import AsyncOpenAI
import asyncio
import os
import argparse 
import json
import time
async def call(client,args,prompt,semaphore):
    
    async with semaphore:

        response = await client.responses.create(
            model=args.model,
            input=[prompt],
            max_output_tokens=args.max_tokens,
            reasoning={"reasoning": True,"effort": args.reasoning}


        )
        reasoning=response.output[0].content[0].text
        answer=response.output[1].content[0].text
        return [reasoning,answer]


async def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--model", help="Name of model",type=str)
    parser.add_argument("--prompts",help="json file",type=str)
    parser.add_argument("--reasoning",help="reasoning level",type=str)
    parser.add_argument("--max_tokens",type=int)
    parser.add_argument("--rate_limit",type=int)
    
    
    args=parser.parse_args()
    semaphore = asyncio.Semaphore(args.rate_limit)
    client = AsyncOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY")
        )
    
    with open(args.prompts, 'r') as file:
        prompts = json.load(file)
    print(prompts[0])
    
    tasks=[asyncio.create_task(call(client,args,prompt,semaphore)) for prompt in prompts]
    results= await asyncio.gather(*tasks,return_exceptions=True)
    result_json=[]
    print(results)
    for prompt,result in zip(prompts,results):
        print(result)
        print([prompt])
        new_lis=[prompt]
        new_lis.append({"role": "assitant", "reasoning": result[0] if result[0] else " " })
        new_lis.append({"role": "assistant", "content": result[1] if result[1] else " "})
        result_json.append(new_lis) 
    print(result_json)
    with open("results.json","w") as file:
        json.dump(result_json,file,indent=2,ensure_ascii=False)

if __name__=="__main__":
    
    start_time=time.perf_counter()
    asyncio.run(main())
    end_time=time.perf_counter()
    print(f"total time: {end_time-start_time:.2f}") 
