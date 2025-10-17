#!/usr/bin/env python3
"""
Generate PNG diagram from Mermaid code using Kroki service
"""

import requests
import base64
import zlib

def generate_diagram():
    # Read the mermaid file
    with open('architecture_diagram.mmd', 'r', encoding='utf-8') as f:
        mermaid_code = f.read()
    
    # Encode the diagram for Kroki
    encoded = base64.urlsafe_b64encode(zlib.compress(mermaid_code.encode('utf-8'))).decode('ascii')
    
    # Generate PNG using Kroki service
    try:
        url = f"https://kroki.io/mermaid/png/{encoded}"
        response = requests.get(url, timeout=30)
        
        if response.status_code == 200:
            with open('daily_ritual_ai_architecture.png', 'wb') as f:
                f.write(response.content)
            print("✅ PNG diagram generated successfully: daily_ritual_ai_architecture.png")
            print(f"📊 File size: {len(response.content)} bytes")
            return True
        else:
            print(f"❌ Error: HTTP {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error generating PNG: {e}")
        return False

if __name__ == "__main__":
    generate_diagram()