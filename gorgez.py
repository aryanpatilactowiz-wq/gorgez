import json
import os

def read_json_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.loads(f.read())
    
json1 = read_json_file(r"C:\Users\aryan.patil\Desktop\Web Scraping\Gorgez\gorgez_6720.json")
json2 = read_json_file(r"C:\Users\aryan.patil\Desktop\Web Scraping\Gorgez\traits.json")

gorgezoutput = r"C:\Users\aryan.patil\Desktop\Web Scraping\Gorgez\gorgezoutput.json"

result = {}

result["item_title"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("name")
result["collection_name"] = json1.get("rehydrate", {}).get("-14034333087",{}).get("data", {}).get("itemByIdentifier", {}).get("collection", {}).get("name")
result["owner_username"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("owner", {}).get("displayName")
result["token_number"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("tokenId")

market_data = {}

market_data["top_offer"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("bestOffer", {}).get("pricePerItem", {}).get("token", {}).get("unit")
market_data["collection_floor"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("collection", {}).get("floorPrice", {}).get("pricePerItem", {}).get("token", {}).get("unit")
market_data["rarity_rank"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("rarity", {}).get("rank")
market_data["last_sale_price"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("lastSale", {}).get("token", {}).get("unit")
market_data["buy_now_price_eth"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("collection", {}).get("floorPrice", {}).get("pricePerItem", {}).get("token", {}).get("unit")
market_data["buy_now_price_usd"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("collection", {}).get("floorPrice", {}).get("pricePerItem", {}).get("usd")
market_data["listing_expiration"] = None    

result['market_data'] = market_data

traits = []
attributes = json2.get("data", {}).get("itemByIdentifier", {}).get("attributes", [])

for attr in attributes:
    trait_info = {
        "trait_type": attr.get("traitType"),
        "value": attr.get("value"),
        "count": attr.get("stats", {}).get("itemCount"),
        "percentage": attr.get("stats", {}).get("percent"),
        "floor_price": attr.get("floorPrice", {}).get("token", {}).get("unit")
    }
    traits.append(trait_info)

result["traits"] = traits

about = {}
about["description"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("collection", {}).get("description")
about["creator_username"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("collection", {}).get("name")    
result["about"] = about 

blockchain_details = {}
blockchain_details["contract_address"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("contractAddress")
blockchain_details["token_id"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("tokenId")
blockchain_details["token_standard"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("collection", {}).get("standard")
blockchain_details["chain"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("chain", {}).get("name")
blockchain_details["metadata_status"] = json1.get("rehydrate", {}).get("-14034333087", {}).get("data", {}).get("itemByIdentifier", {}).get("metadataStorageLabel")
result["blockchain_details"] = blockchain_details   

with open(gorgezoutput, 'w', encoding='utf-8') as f:
    json.dump(result, f, indent=4, ensure_ascii=False)      
    
print(f"Output saved successfully to: {gorgezoutput}")