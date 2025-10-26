from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from llm import get_llm
from prompt_templates import (
    sentiment_template, summary_template, response_template,
    sentiment_template_single, summary_template_single, response_template_single
)

# Global LLM instance that can be updated
llm = get_llm()

def update_llm(model_name: str = None):
    """Update the global LLM instance with a new model"""
    global llm
    llm = get_llm(model_name)
    
    # Recreate all chains with new LLM
    global sentiment_chain_lcel, summary_chain_lcel, response_chain_lcel
    global sentiment_chain_single, summary_chain_single, response_chain_single
    
    sentiment_chain_lcel = sentiment_prompt_template | llm | StrOutputParser()
    summary_chain_lcel = summary_prompt_template | llm | StrOutputParser()
    response_chain_lcel = response_prompt_template | llm | StrOutputParser()
    
    sentiment_chain_single = sentiment_prompt_single | llm | StrOutputParser()
    summary_chain_single = summary_prompt_single | llm | StrOutputParser()
    response_chain_single = response_prompt_single | llm | StrOutputParser()

# LCEL chains for reviews with product names
sentiment_prompt_template = PromptTemplate.from_template(sentiment_template)
summary_prompt_template = PromptTemplate.from_template(summary_template)
response_prompt_template = PromptTemplate.from_template(response_template)

sentiment_chain_lcel = sentiment_prompt_template | llm | StrOutputParser()
summary_chain_lcel = summary_prompt_template | llm | StrOutputParser()
response_chain_lcel = response_prompt_template | llm | StrOutputParser()

# LCEL chains for single reviews without product names
sentiment_prompt_single = PromptTemplate.from_template(sentiment_template_single)
summary_prompt_single = PromptTemplate.from_template(summary_template_single)
response_prompt_single = PromptTemplate.from_template(response_template_single)

sentiment_chain_single = sentiment_prompt_single | llm | StrOutputParser()
summary_chain_single = summary_prompt_single | llm | StrOutputParser()
response_chain_single = response_prompt_single | llm | StrOutputParser()

# Chain for reviews with product names
overall_review_chain_with_product = (
    RunnablePassthrough.assign(
        sentiment=lambda x: sentiment_chain_lcel.invoke({
            "product_name": x["product_name"],
            "review": x["review"]
        })
    )
    | RunnablePassthrough.assign(
        summary=lambda x: summary_chain_lcel.invoke({
            "product_name": x["product_name"],
            "review": x["review"],
            "sentiment": x["sentiment"]
        })
    )
    | RunnablePassthrough.assign(
        response=lambda x: response_chain_lcel.invoke({
            "product_name": x["product_name"],
            "review": x["review"],
            "sentiment": x["sentiment"],
            "summary": x["summary"]
        })
    )
)

# Chain for single reviews without product names
overall_review_chain_single = (
    RunnablePassthrough.assign(
        sentiment=lambda x: sentiment_chain_single.invoke({"review": x["review"]})
    )
    | RunnablePassthrough.assign(
        summary=lambda x: summary_chain_single.invoke({
            "review": x["review"],
            "sentiment": x["sentiment"]
        })
    )
    | RunnablePassthrough.assign(
        response=lambda x: response_chain_single.invoke({
            "review": x["review"],
            "sentiment": x["sentiment"],
            "summary": x["summary"]
        })
    )
)

def clean_output(text: str) -> str:
    """Remove thinking tags and clean up the output"""
    import re
    cleaned = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL)
    cleaned = re.sub(r'<[^>]+>', '', cleaned)
    cleaned = ' '.join(cleaned.split())
    return cleaned.strip()

def run_lcel_chain_single(review: str) -> dict:
    """Process a single product review without product name"""
    res = overall_review_chain_single.invoke({"review": review})
    return {
        "sentiment": clean_output(res.get("sentiment") or ""),
        "summary": clean_output(res.get("summary") or ""),
        "response": clean_output(res.get("response") or "")
    }

def run_lcel_chain_with_product(product_name: str, review: str) -> dict:
    """Process a product review with product name"""
    res = overall_review_chain_with_product.invoke({
        "product_name": product_name,
        "review": review
    })
    return {
        "product_name": product_name,
        "sentiment": clean_output(res.get("sentiment") or ""),
        "summary": clean_output(res.get("summary") or ""),
        "response": clean_output(res.get("response") or "")
    }
