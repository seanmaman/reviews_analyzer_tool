#!/usr/bin/env python3
"""
Customer Review Analyzer and Support Assistant
Using LCEL (LangChain Expression Language) for processing product reviews
"""

import sys
from gradio_app import demo, GRADIO_PORT

def main():
    """Launch the Gradio application"""
    print(f"Starting Customer Review Analyzer on port {GRADIO_PORT}...")
    print("Using LCEL (LangChain Expression Language) method")
    print("\nFeatures:")
    print("- Single review analysis with optional product name")
    print("- Batch CSV processing for multiple reviews")
    print("- Sentiment analysis (positive/negative/neutral)")
    print("- Key points extraction")
    print("- Professional customer support response generation")
    print("\n" + "="*50)
    
    try:
        demo.launch(
            server_name="0.0.0.0",
            server_port=GRADIO_PORT,
            share=False,
            inbrowser=True
        )
    except KeyboardInterrupt:
        print("\nShutting down gracefully...")
        sys.exit(0)
    except Exception as e:
        print(f"Error launching application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()