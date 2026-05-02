import pandas as pd
import time
from app import ask_chatbot

df = pd.read_csv('data/test_queries.csv')
results = []

print("Starting Evaluation (Throttled for Free Tier)...")

for index, row in df.iterrows():
    print(f"Testing {index+1}/{len(df)}: {row['prompt']}")
    
    start_time = time.time()
    
    # Run the bot
    try:
        answer, tool_used = ask_chatbot(row['prompt'])
    except Exception as e:
        print(f"Error on row {index}: {e}")
        answer, tool_used = "ERROR", False
    
    latency = time.time() - start_time
    
    results.append({
        "prompt": row['prompt'],
        "response": answer,
        "latency_sec": round(latency, 2),
        "tool_invocation_correct": tool_used
    })

    # --- THE FIX: WAIT 10 SECONDS ---
    # This keeps you under the 10 RPM limit
    time.sleep(10) 

# Save results
output_df = pd.DataFrame(results)
output_df.to_csv('logs/eval_results.csv', index=False)
print("Evaluation Complete!")