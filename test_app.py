#!/usr/bin/env python3
"""Test script to verify the application works"""

import sys

print("Testing Customer Review Analyzer...")
print("-" * 50)

# Test imports
try:
    from chains import run_lcel_chain_single, run_lcel_chain_with_product
    print("✓ Chains module imported successfully")
except Exception as e:
    print(f"✗ Error importing chains: {e}")
    sys.exit(1)

# Test single review without product name
test_review = "This product is amazing! Great quality and fast shipping."
print("\nTesting single review analysis...")
print(f"Review: {test_review}")

try:
    result = run_lcel_chain_single(test_review)
    print(f"✓ Sentiment: {result['sentiment']}")
    print(f"✓ Summary: {result['summary'][:100]}...")
    print(f"✓ Response: {result['response'][:100]}...")
except Exception as e:
    print(f"✗ Error: {e}")

# Test review with product name
print("\nTesting review with product name...")
product = "Wireless Headphones"
test_review2 = "Battery died after 2 weeks. Very disappointed."
print(f"Product: {product}")
print(f"Review: {test_review2}")

try:
    result = run_lcel_chain_with_product(product, test_review2)
    print(f"✓ Sentiment: {result['sentiment']}")
    print(f"✓ Summary: {result['summary'][:100]}...")
    print(f"✓ Response: {result['response'][:100]}...")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "-" * 50)
print("All tests completed!")
print("\nTo run the web interface, execute:")
print("  python3 gradio_app.py")
print("\nOr:")
print("  python3 main.py")