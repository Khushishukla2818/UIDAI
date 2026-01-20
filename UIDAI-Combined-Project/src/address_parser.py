import re

class AddressParser:
    """
    A unified address parser for UIDAI/Aadhaar addresses.
    Consolidates logic from multiple legacy scripts into a modular class.
    """
    
    HOUSE_CHECK = r"[!@#$%^&*()-+?_=<>/\d]"
    STREET_KEYWORDS = ["street", "lane", "road", "cross"]
    LANDMARK_KEYWORDS = ["near", "opposite", "opp.", "opp", "behind", "next to", "besides", "infront", "in front", "b/h", "nr", "nr."]
    VTC_KEYWORDS = ["gpo", "po", "g.p.o", "p.o"]

    def __init__(self):
        pass

    def parse(self, address_str):
        """
        Parses a comma-separated address string into its components.
        """
        if not address_str:
            return {}

        address_str = address_str.lower()
        parts = [p.strip() for p in address_str.split(',') if p.strip()]
        
        # Deduplicate
        seen = []
        for p in parts:
            if p not in seen:
                seen.append(p)
        parts = seen

        result = {
            "house": None,
            "street": None,
            "landmark": None,
            "locality": None,
            "vtc": None,
            "district": None,
            "state": None,
            "pincode": None
        }

        # Extract pincode if it exists (usually the last part)
        if parts and parts[-1].isdigit() and len(parts[-1]) == 6:
            result["pincode"] = parts.pop()

        # Implementation logic inspired by legacy aadhar.py and app.py
        # We try to identify fixed values from the end: State, District, VTC
        if len(parts) >= 3:
            result["state"] = parts.pop().title()
            result["district"] = parts.pop().title()
            
            vtc_candidate = parts.pop()
            # Check if it's a VTC or needs more processing
            is_vtc = True
            for kw in self.VTC_KEYWORDS:
                if kw in vtc_candidate:
                    is_vtc = True
                    break
            
            if is_vtc:
                result["vtc"] = vtc_candidate.title()
            else:
                # If not clearly a VTC, push it back for generic processing
                parts.append(vtc_candidate)

        # Process remaining parts for House, Street, Landmark, Locality
        for part in parts:
            part_title = part.title()
            
            # Check for House/Building (contains numbers or special chars)
            if not result["house"] and re.search(self.HOUSE_CHECK, part):
                result["house"] = part_title
                continue
            
            # Check for Landmark
            is_landmark = False
            for kw in self.LANDMARK_KEYWORDS:
                if kw in part:
                    is_landmark = True
                    break
            if is_landmark:
                if not result["landmark"]:
                    result["landmark"] = part_title
                else:
                    result["landmark"] += f", {part_title}"
                continue

            # Check for Street
            is_street = False
            for kw in self.STREET_KEYWORDS:
                if kw in part:
                    is_street = True
                    break
            if is_street:
                if not result["street"]:
                    result["street"] = part_title
                else:
                    result["street"] += f", {part_title}"
                continue

            # Default to Locality
            if not result["locality"]:
                result["locality"] = part_title
            else:
                result["locality"] += f", {part_title}"

        return result

    def format_address(self, components):
        """
        Formats parsed components back into a clean string.
        """
        ordered_keys = ["house", "street", "landmark", "locality", "vtc", "district", "state", "pincode"]
        values = [components[k] for k in ordered_keys if components.get(k)]
        return ", ".join(values)

if __name__ == "__main__":
    # Quick test
    parser = AddressParser()
    test_addr = "H-20, Near Lotus Temple, Okhla Road, New Delhi, Delhi, 110020"
    parsed = parser.parse(test_addr)
    print(f"Original: {test_addr}")
    print(f"Parsed: {parsed}")
    print(f"Formatted: {parser.format_address(parsed)}")
