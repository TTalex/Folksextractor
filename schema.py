"""Hardcoded response schema for canned tomatoes.

The Field descriptions are sent to Gemini as part of the JSON schema,
so they act as per-field guidance for the model.
"""
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class Unit(str, Enum):
    # PC = "pc"
    G = "g"
    ML = "ml"


class PackagingType(str, Enum):
    BAG = "Bag"
    BOIL_IN_BAG = "Boil-in Bag"
    BOX = "Box"
    CAN = "Can"
    CANISTER = "Canister"
    GLASS_BOTTLE = "Glass bottle"
    JAR = "Jar"
    PAPER = "Paper"
    PLASTIC = "Plastic"
    PLASTIC_BOTTLE = "Plastic bottle"
    PLASTIC_FILM = "Plastic film"
    POT = "Pot"
    POT_WITH_LID = "Pot with lid"
    POUCH = "Pouch"
    SLEEVE = "Sleeve"
    SPRAY_BOTTLE = "Spray bottle"
    STAND_UP_BAG = "Stand-up Bag"
    TETRA_PAK = "Tetra Pak"
    TRAY = "Tray"
    TUBE = "Tube"
    VACUUM_PAK = "Vacuum Pak"
    OTHER = "Other"


class Variant(str, Enum):
    PEELED = "Peeled"
    CHOPPED = "Chopped"
    SIEVED = "Sieved"
    PUREE = "Puree"  # extended from OGL original schema, synonym for Sieved
    RUSTICA = "Rustica"
    CONCENTRATE = "Concentrate"
    SAUCE = "Sauce"
    WHOLE = "Whole"
    CRUSHED = "Crushed"  # extended from OGL original schema
    NONE = "None"


class Flavor(str, Enum):
    CHERRY = "Cherry (Tomato variant)"
    TRIPLE = "Triple (concentrate)"
    DOUBLE = "Double (concentrate)"
    BASIL = "Basil"
    HERBS = "Herbs"
    ONION = "Onion"
    ONION_AND_GARLIC = "Onion and Garlic"
    OREGANO = "Oregano"
    OREGANO_AND_BASIL = "Oregano and Basil"
    GARLIC = "Garlic"  # extended from OGL original schema
    OTHER = "Other (specify below)"
    NONE = "None"


class PriceUnit(str, Enum):
    KILOGRAM = "KILOGRAM"
    LITER = "LITER"
    UNIT = "UNIT"


class DiscountType(str, Enum):
    QUANTITY = "QUANTITY"  # example: buy 1 get 1 free
    SALE = "SALE"  # example: 50% off
    SEASONAL = "SEASONAL"  # example: Christmas sale
    LOYALTY_PROGRAM = "LOYALTY_PROGRAM"  # example: 10% off for members
    EXPIRES_SOON = "EXPIRES_SOON"  # example: 30% off expiring soon
    PICK_IT_YOURSELF = "PICK_IT_YOURSELF"  # example: 5% off for pick-up
    SECOND_HAND = "SECOND_HAND"  # example: second hand books or clothes
    OTHER = "OTHER"
    NO_DISCOUNT = "NO_DISCOUNT"  # no discount applied


class LabelPrice(BaseModel):
    """One of the price displayed on a price tag.
    """

    price: float = Field(..., description="Price in the local currency")
    with_vat: bool = Field(
        True,
        description="True if the price includes VAT (Value Added Tax), false otherwise. "
        "If there are no VAT in the country, set to false. In most cases, this should be set to true.",
    )
    currency: str | None = Field(
        description="Currency of the price. Set to null if unknown. Examples: 'EUR', 'USD', 'GBP'",
    )
    price_per: PriceUnit = Field(..., description="Unit of the price")
    price_is_discounted: bool = Field(
        False, description="true if the price is discounted, false otherwise"
    )
    discount_type: DiscountType = Field(
        DiscountType.NO_DISCOUNT,
        description="The type of discount applied to the price, if any. "
        "If no discount is applied, this should be set to NO_DISCOUNT.",
    )


class CannedTomatoes(BaseModel):
    assorted_box: bool = Field(
        description="True if more than one flavour/product is sold in the same "
        "sales box/space with the same price."
    )
    quantity: Optional[int] = Field(
        default=None,
        description="Net quantity of the product, as an integer, in `unit`. "
        "Null if not visible.",
    )
    unit: Optional[Unit] = Field(
        default=None, description="Unit of measurement for `quantity`."
    )
    cluster: bool = Field(description="True if the product is bundled together.")
    cluster_quantity: Optional[str] = Field(
        default=None,
        description="Quantities of the cluster, e.g. 3 cans of tomato pulp "
        "200g each = '3x200'. Null if not a cluster.",
    )
    packaging_type: PackagingType
    other_packaging_type: Optional[str] = Field(
        default=None, description="Only if packaging_type is 'Other'."
    )
    is_organic: bool
    variant: Variant = Field(
        description="How are the tomatoes processed in the product.",
    )
    flavor: Flavor = Field(
        description="Set to 'Cherry' if the tomatoes are cherry; "
        "Set to 'Double' or 'Triple' if the variant is concentrate;"
        "Set to the flavor accompanying the product otherwise.",
    )
    flavor_other: Optional[str] = Field(
        default=None, description="Only if flavor is 'Other (specify below)'."
    )
    brand: Optional[str] = Field(default=None, description="Brand name.")
    barcode: str = Field(
        description="The barcode of the product, if available. "
        "The barcode are usually numbers with 13 (EAN13) or 8 (EAN8) digits. You should "
        "*NOT* try to decode the barcode stripe (also called modules), but use the "
        "barcode number displayed on the label. ",
    )
    product_name: str = Field(
        description="The name of the product.",
    )
    prices: list[LabelPrice] = Field(
        ...,
        description="All prices found on a price tag. Depending on the type of "
        "price tag, there can be multiple prices displayed. "
        "For packaged products, the price per unit is the most common one. "
        "The price per kg is also often included as well. "
        "There can also be a discount applied to the price. In such case, both "
        "the original price and the discounted price should be included in the list.",
    )


# Registry so other product types can be added later.
SCHEMAS: dict[str, type[BaseModel]] = {"canned_tomatoes": CannedTomatoes}
