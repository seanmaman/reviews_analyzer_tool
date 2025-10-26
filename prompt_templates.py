# Templates for product reviews with product name
sentiment_template = """Analyze the sentiment of the following product review as positive, negative, or neutral.
Provide your analysis in the format: "SENTIMENT: [positive/negative/neutral]"

Product: {product_name}
Customer Review: {review}

Your analysis:
"""

summary_template = """Summarize the following product review into 3-5 key bullet points.
Each bullet point should be concise and capture an important aspect mentioned in the review.
Focus on product features, quality, customer experience, and any issues mentioned.

Product: {product_name}
Customer Review: {review}
Sentiment: {sentiment}

Key points:
"""

response_template = """Write a professional customer support response to this product review.
If positive, thank them for their feedback and encourage loyalty.
If negative, apologize for any issues, offer solutions or next steps, and show commitment to improvement.
If neutral, acknowledge their feedback and offer assistance if needed.
Be empathetic, professional, and solution-oriented.

Product: {product_name}
Customer Review: {review}
Sentiment: {sentiment}
Key points: {summary}

Customer Support Response:
"""

# Templates for single reviews without product name
sentiment_template_single = """Analyze the sentiment of the following product review as positive, negative, or neutral.
Provide your analysis in the format: "SENTIMENT: [positive/negative/neutral]"

Customer Review: {review}

Your analysis:
"""

summary_template_single = """Summarize the following product review into 3-5 key bullet points.
Each bullet point should be concise and capture an important aspect mentioned in the review.
Focus on product features, quality, customer experience, and any issues mentioned.

Customer Review: {review}
Sentiment: {sentiment}

Key points:
"""

response_template_single = """Write a professional customer support response to this product review.
If positive, thank them for their feedback and encourage loyalty.
If negative, apologize for any issues, offer solutions or next steps, and show commitment to improvement.
If neutral, acknowledge their feedback and offer assistance if needed.
Be empathetic, professional, and solution-oriented.

Customer Review: {review}
Sentiment: {sentiment}
Key points: {summary}

Customer Support Response:
"""