from typing import Dict, Any, List
from bson import ObjectId
from models.product_model import product_collection

# ----------------------------------------------------
# TOOL: Lookup product information by product IDs
# ----------------------------------------------------
async def lookup_products(product_ids: List[str]) -> Dict[str, Any]:
    """
    Tool used by the AI agent to retrieve product details
    from MongoDB using product IDs.
    """

    products = []

    for pid in product_ids:
        try:
            product = await product_collection.find_one(
                {"_id": ObjectId(pid)}
            )
            if product:
                products.append({
                    "product_id": str(product["_id"]),
                    "name": product.get("name"),
                    "price": product.get("price"),
                    "category": product.get("category"),
                    "stock": product.get("stock"),
                    "brand": product.get("brand"),
                })
        except:
            continue

    return {
        "count": len(products),
        "products": products
    }
