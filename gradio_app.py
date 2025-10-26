import os
import gradio as gr
import pandas as pd
import subprocess
import json
from chains import run_lcel_chain_single, run_lcel_chain_with_product
from config import OLLAMA_MODEL

GRADIO_PORT = int(os.getenv("GRADIO_PORT", "7860"))

def get_available_models():
    """Get list of available Ollama models"""
    try:
        result = subprocess.run(['ollama', 'list'], capture_output=True, text=True)
        if result.returncode == 0:
            lines = result.stdout.strip().split('\n')[1:]  # Skip header
            models = []
            for line in lines:
                if line.strip():
                    model_name = line.split()[0]
                    models.append(model_name)
            return models if models else [OLLAMA_MODEL]
    except:
        return [OLLAMA_MODEL]

def analyze_single(review, product_name, selected_model):
    """Analyze a single product review"""
    if not review.strip():
        return "", "", ""
    
    # Update model in chains if different
    from chains import update_llm
    update_llm(selected_model)
    
    if product_name and product_name.strip():
        res = run_lcel_chain_with_product(product_name.strip(), review)
    else:
        res = run_lcel_chain_single(review)
    
    return res["sentiment"], res["summary"], res["response"]

def analyze_csv(file, product_col, review_col, selected_model):
    """Process a CSV file"""
    if file is None:
        return None
    
    # Update model in chains
    from chains import update_llm
    update_llm(selected_model)
    
    df = pd.read_csv(file.name)
    
    if review_col not in df.columns:
        return None
    
    rows = []
    for idx, row in df.iterrows():
        review_text = str(row[review_col])
        
        if product_col and product_col in df.columns:
            product_name = str(row[product_col])
            result = run_lcel_chain_with_product(product_name, review_text)
        else:
            result = run_lcel_chain_single(review_text)
        
        rows.append(result)
    
    out = df.copy()
    out["sentiment"] = [r["sentiment"] for r in rows]
    out["summary"] = [r["summary"] for r in rows]
    out["response"] = [r["response"] for r in rows]
    
    return out

# Simple, clean interface
with gr.Blocks(title="Review Analyzer") as demo:
    gr.Markdown("# Review Analyzer")
    
    # Model selector at the top
    available_models = get_available_models()
    model_dropdown = gr.Dropdown(
        choices=available_models,
        value=OLLAMA_MODEL,
        label="Select Model"
    )
    
    with gr.Tab("Single Review"):
        product_name = gr.Textbox(label="Product Name (optional)")
        review = gr.Textbox(label="Review", lines=4)
        analyze_btn = gr.Button("Analyze")
        
        sentiment = gr.Textbox(label="Sentiment")
        summary = gr.Textbox(label="Summary")
        response = gr.Textbox(label="Support Response", lines=3)
        
        analyze_btn.click(
            analyze_single,
            inputs=[review, product_name, model_dropdown],
            outputs=[sentiment, summary, response]
        )
    
    with gr.Tab("CSV Upload"):
        file = gr.File(label="Upload CSV", file_types=[".csv"])
        product_col = gr.Textbox(value="product_name", label="Product column")
        review_col = gr.Textbox(value="review", label="Review column")
        process_btn = gr.Button("Process")
        
        output_df = gr.Dataframe(label="Results")
        
        process_btn.click(
            analyze_csv,
            inputs=[file, product_col, review_col, model_dropdown],
            outputs=output_df
        )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=GRADIO_PORT)
