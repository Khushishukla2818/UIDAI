from flask import Flask, jsonify, request
from address_parser import AddressParser
import sys
import os

app = Flask(__name__)
parser = AddressParser()

@app.route('/address', methods=['GET', 'POST'])
def parse_address_api():
    address = ""
    if request.method == 'POST':
        data = request.json
        address = data.get('address', '')
    else:
        address = request.args.get('address', '')

    if not address:
        return jsonify({"error": "No address provided"}), 400

    parsed = parser.parse(address)
    return jsonify({
        "status": "success",
        "original": address,
        "parsed": parsed,
        "formatted": parser.format_address(parsed)
    })

def run_cli():
    print("=== UIDAI Address Parser CLI ===")
    while True:
        address = input("\nEnter address (or 'exit' to quit): ").strip()
        if address.lower() == 'exit':
            break
        if not address:
            continue
        
        parsed = parser.parse(address)
        print("\nParsed Components:")
        for k, v in parsed.items():
            if v:
                print(f"  {k.capitalize()}: {v}")
        print(f"\nFormatted: {parser.format_address(parsed)}")

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--api':
        print("Starting Flask API on port 5000...")
        app.run(host='0.0.0.0', port=5000)
    else:
        run_cli()
