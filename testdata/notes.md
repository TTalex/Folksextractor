# Proof of concept

<details>

<summary>Proof of concept on 4 products</summary>

## 4099200172040 (model v1, with limited params)


Expected result :
{"assorted_box":false,"quantity":690,"unit":"g","cluster":false,"cluster_quantity":null,"packaging_type":"Glass","other_packaging_type":null,"is_organic":true,"variant":"Crushed / Sieved","flavor":"None","flavor_other":null,"brand":"Natura Felice"}

-> Perfect.

curl -X POST localhost:8000/extract -F files=@ingr.png -F files=@front.png

{"assorted_box":false,"quantity":690,"unit":"g","cluster":false,"cluster_quantity":null,"packaging_type":"Glass bottle","other_packaging_type":null,"is_organic":true,"variant":"Sieved","flavor":"None","flavor_other":null,"brand":"Natura Felice"}


## 8033837720034 (model v1, with limited params)

Expect result :
{"assorted_box":false,"quantity":240,"unit":"g","cluster":false,"cluster_quantity":null,"packaging_type":"Can","other_packaging_type":null,"is_organic":false,"variant":"Peeled","flavor":"None","flavor_other":null,"brand":"Rossogargano"}

-> I would argue that the LLM is correct here, the manual check is wrong on both quantity, variant and flavor.

curl -X POST localhost:8000/extract -F files=@1.png -F files=@2.png -F files=@3.png -F files=@4.png

{"assorted_box":false,"quantity":400,"unit":"g","cluster":false,"cluster_quantity":null,"packaging_type":"Can","other_packaging_type":null,"is_organic":false,"variant":"Whole","flavor":"Cherry","flavor_other":null,"brand":"Rosso Gargano"}


Thought: **Analyzing Tomato Product Information from Images**

Okay, let's break this down. My goal is to extract key product information from these images of a tomato can. First, `assorted_box` is clearly `false` because it's a single can on a shelf. Moving on to `quantity`, that's a bit more involved. I need to determine the weight. Image 4 is the key here. I see "Peso sgocciolato... 240 g", but to the right, partially cut off, I see what looks like "400 g". Wait, is that right? Let me confirm. Yes, in image 4, next to the 
"240 g" is a prominent "400 g". And I think I can make out "400 ge" next to a barcode on image 1. It's safe to say the `quantity` is 400 and the `unit` is "g".

Next, `cluster` is `false` – it's a single item. `cluster_quantity` is null, naturally. `packaging_type` is definitely "Can," based on the images and the "BARATTOLO" text on the can. No other packaging types are indicated, so `other_packaging_type` is `null`. Is it organic? No, there's no organic logo or mention, so `is_organic` is `false`.

Now, the `variant`. The can says "Pomodorini di Puglia". Let's compare that to the known variant options: Whole, Peeled, Chopped, Sieved, Rustica, Concentrate, Sauce, None. "Pomodorini" are whole cherry tomatoes in juice, so that's "Whole". Now the question of flavor: "Pomodorini" = Cherry. So I'll go with `flavor`: "Cherry".

I need to confirm the brand. Ah, it says "ROSSO Gargano". That becomes `brand`: "Rosso Gargano".

To recap and double-check: `quantity` is 400, `unit` is "g". Packaging is "Can". Cluster is `false`. Assorted box is `false`. Organic is `false`. Variant is "Whole". Flavor is "Cherry."



Answer: {
  "assorted_box": false,
  "quantity": 400,
  "unit": "g",
  "cluster": false,
  "cluster_quantity": null,
  "packaging_type": "Can",
  "other_packaging_type": null,
  "is_organic": false,
  "variant": "Whole",
  "flavor": "Cherry",
  "flavor_other": null,
  "brand": "Rosso Gargano"
}

## 8410066139231 (model v2, with prices, barcode and product name)

Expect result :
{"assorted_box":false,"quantity":350,"unit":"g","cluster":false,"cluster_quantity":null,"packaging_type":"Tetra Pak","other_packaging_type":null,"is_organic":false,"variant":"Sieved","flavor":"None","flavor_other":null,"brand":"Heinz"}

-> Again, LLM looks correct here. Both agree, but LLM more precise on flavor. No price tag photo was included.

curl -X POST localhost:8000/extract -F files=@1.png -F files=@2.png -F files=@3.png -F files=@4.png

{"assorted_box":false,"quantity":350,"unit":"g","cluster":false,"cluster_quantity":null,"packaging_type":"Tetra Pak","other_packaging_type":null,"is_organic":false,"variant":"Sauce","flavor":"Onion and Garlic","flavor_other":null,"brand":"Heinz","barcode":"8410066139231","product_name":"Heinz Tomato Frito Original","prices":[]}



Thought: **Analyzing the Product Information from the Photos**

Okay, let's break down this product identification. The goal is to extract key details from these four photos of what I believe is a Heinz Tomato Frito Original. First, I'm confident in the product name. Based on the images, especially the prominent "Heinz Tomato Frito Original" text, that's a straightforward deduction. The packaging is clearly a Tetra Pak carton – I'm seeing the explicit "Tetra Pak" logo, which solidifies that packaging type.

Now for the specifics. I've got a barcode: 8410066139231. Looking at photo four, the quantity is a bit ambiguous, but leaning towards grams for consistency. It states "330ml - 350ge". Given the unit options, I'll go with the weight, and record 350 g. It’s definitely *not* an assorted box or part of a cluster, so those fields are false and null, respectively.

The packaging type is definitively "Tetra Pak". There are no indications of organic certification, so "Is organic" is false. Regarding the product variant, given the name and description, it's definitely a "Sauce". The flavor profile 
is clearly "Onion and Garlic"; the front of the packaging and ingredients list both depict and describe those flavors. No other flavors are specified, so "Flavor_other" will be null.

Finally, I need to check for price information. Scanning the images, I can see shelves in the background, but no discernible price tag for this particular product. Therefore, the "Prices" list remains empty.



Answer: {
  "assorted_box": false,
  "quantity": 350,
  "unit": "g",
  "cluster": false,
  "cluster_quantity": null,
  "packaging_type": "Tetra Pak",
  "other_packaging_type": null,
  "is_organic": false,
  "variant": "Sauce",
  "flavor": "Onion and Garlic",
  "flavor_other": null,
  "brand": "Heinz",
  "barcode": "8410066139231",
  "product_name": "Heinz Tomato Frito Original",
  "prices": []
}


## 4061461699581

Expect result :
{"assorted_box":false,"quantity":500,"unit":"g","cluster":false,"cluster_quantity":null,"packaging_type":"Tetra Pak","other_packaging_type":null,"is_organic":false,"variant":"Sieved","flavor":"None","flavor_other":null,"brand":"Cucina", "prices":[{"price":0.45,"with_vat":true,"currency":"EUR","price_per":"UNIT","price_is_discounted":false,"discount_type":"NO_DISCOUNT"}]}

{
    "assorted_box": false,
    "quantity": 500,
    "unit": "g",
    "cluster": false,
    "cluster_quantity": null,
    "packaging_type": "Tetra Pak",
    "other_packaging_type": null,
    "is_organic": false,
    "variant": "Sieved",
    "flavor": "None",
    "flavor_other": null,
    "brand": "Cucina",
    "barcode": "4061461699581",
    "product_name": "Tomato Passata Sieved Tomatoes",
    "prices": [
      {
        "price": 0.45,
        "with_vat": true,
        "currency": "GBP",
        "price_per": "UNIT",
        "price_is_discounted": false,
        "discount_type": "NO_DISCOUNT"
      },
      {
        "price": 0.9,
        "with_vat": true,
        "currency": "GBP",
        "price_per": "KILOGRAM",
        "price_is_discounted": false,
        "discount_type": "NO_DISCOUNT"
      }
    ]
  },

My Analysis of the Cucina Tomato Passata Product Information

Okay, let's break down this product information from the images. I need to extract key details for this "Cucina Tomato Passata." First, I'm confidently identifying the product name as "Tomato Passata" or "Tomato Passata Sieved Tomatoes". "CUCINA TOMATO PASSATA" is what I see, so I'm happy using either variant. The brand is clearly "Cucina." This isn't an assorted box, so `assorted_box` is `false`.

The quantity is straightforward, it's 500, and the unit is grams, shown as "500g e." So `quantity` is 500, and `unit` is "g." No clustering here, so `cluster` is `false` and `cluster_quantity` is `null`.

Now for the packaging; based on the "Packaging by SIG" text and the appearance of the carton, I'm classifying this as "Tetra Pak," the aseptic carton. The schema does give options for "Box", but "Tetra Pak" is the most specific and accurate category for this type of packaging.

I'm confident this isn't organic, therefore `is_organic` is `false`. The variant is "Sieved" as is written, making the entry `variant` as "Sieved". There is no flavour, hence `flavor` is "None" and `flavor_other` is `null`.

The barcode is a bit tricky, but I need to be precise. Image 2 shows the barcode, and it's definitely "4061461699581" – I've double-checked it against the text above the barcode. Image 1 has a slightly different number on the shelf box, but on the pack it says "4061461699581". Image 3 is not visible. It appears consistently in Image 2. I'm confident about "4061461699581".

Finally, the pricing. Image 1 shows a price tag: "0.45" for "CUCINA Passata 500g" and "90.0 p per kg." This is UK currency (pence), so it is GBP (£). Therefore I'm establishing two prices: The first is £0.45 per unit and the second is £0.90 per kilogram. Both include VAT and aren't discounted. The first price is recorded: `price: 0.45, currency: "GBP", price_per: "UNIT", with_vat: true, price_is_discounted: false, discount_type: "NO_DISCOUNT"`. The second price is: `price: 0.90, currency: "GBP", price_per: "KILOGRAM", with_vat: true, price_is_discounted: false, discount_type: "NO_DISCOUNT"`.

</details>

---

# Scaling up testing

Pictures of 38 products were extracted from the PDFs (mostly 2026 one).

Two models are compared. They both use the same custom built structured extraction pipeline (refered as "schema" below).
* A quick 3.5 lite model
* A slower 3.8 model with deep thinking

Two sources of truth (csv files) were used / created to compare the results.
* The Masterdata CSV coming from the OGL dataset, containing what was entered manually by the OGL editors
* A Guessable truth CSV, generated manually by me on the 38 products. It contains the true answers that could be guessed by the given pictures.
  * Creating this file was necessary because the Masterdata ended up containing a lot of errors.
  * Also, for some of the products, the answer didn't appear on any of the images (exemple: weight not showing). We cannot expect the model to guess the right answer in this case.

After evaluation of the first two models, a third model was created, using a different schema and calling the Open Food Facts API for additional information
* Model 3.5 lite + schema v2 + off api

## Summary of results
A single error on any of the attributes is considered a mistake for the product, even if all the other attributes are correct.

**Model 3.5 lite**
* Answers very quickly (<2 seconds)
* Made mistakes on 10/38 products. 
* 6 of them were important errors, that could be improved with a better attribute definition.
* 4 were interpretations that could be improved by better defining Garlic & Cherry categories

**Model 3.8**
* Very slow, with deep thinking (2 minutes on average)
* Made mistakes on 7/16 products
* None of them were important errors.
* All of them are the result of vague definitions of attributes. Which could argue to be true.
* Model could be improved by asking replies to be translated to English.

**Masterdata**
* As a comparison, the masterdata contains mistakes on 18/38 products
* 11 of them were important errors.
* 7 of them were different interpretations or lack of precision.

Both models outperform the manual checks, with 3.8 being more precise, but at an important cost of performance.


**Improvements considered after this first batch:**

* Schema improvements
  * Improve the schema with details on the attributes (e.g. explain differences between "Sauce" and "Sieved")
  * Add new common categories to the schema (e.g. "Garlic" flavor/Attribute 2)
  * Is "Cherry" really a flavor/Attribute 2 ? This limits all combinations of Cherry tomatoes + (Garlic/Onion/Basil/Herbs)
* Import existing Open Food Facts data
  * Either as a addition param for the models
  * Or as a first source of truth for quantity, unit, brand, organic and sometimes packaging
  * Or as a second source of truth when first one is not available / doubtful
  * Or as a "human validated" check when prediction matches.

**Model 3.5 lite + schema v2 + off api**
* Improved schema : 
  * Added "Puree" and "Crushed" to variants
  * Added "Garlic" to flavors
* Added off api call as param
* 7/38 'mistakes'
* Only one is significant (Garlic related)
* Other are acceptable

This is good ! The model is relatively cheap to run and gives the best results.

## Recap table

| Model/Source | Product with mistakes | Products with significant mistakes | 
| --------- | --------- | --------- |
| Master data (OGL) | 18/38 | 11/38 |
| 3.5 lite | 10/38 | 6/38 |
| 3.8 | 7/16 | 0/16 |
| 3.5 v2 + off api | 7/38 | 1/38 |

**With these results, the proof of concept is validated. With well defined attributes, relevent information can indeed be extracted from simple product pictures, with acceptable error rates.**

## Next steps

* Integration with OFF contribution APIs
* Integration with OFF folksonomy engine to store non-standard attributes such as variant and flavor
* Find an infrastructure to deploy the model and its API (Open Prices ?)

---

## Illustrated example

Product 2004060149080

| pic1 | pic2 | pic3 | pic4 | pic5 |
|--|--|--|--|--|
| ![](from_pdf/2004060149080/.-328.jpg) | ![](from_pdf/2004060149080/.-331.jpg) | ![](from_pdf/2004060149080/.-334.jpg) | ![](from_pdf/2004060149080/.-337.jpg) | ![](from_pdf/2004060149080/.-340.jpg) |

Results, per model/source

| Model | Quantity | Unit of measure | Cluster Quantity | Packaging Type | Produce Type | Product Type | Attribute 1 (Variant) | Attribute 2 (Flavor) | Brand |
| --------- | --------- | --------- | --------- | --------- | --------- | --------- | --------- | --------- | --------- |
| Guessable truth | 550 | g |  | Jar | Conventional | Tomato | Sauce | Garlic + Olive oil | All Seasons |
| master data (OGL) | 550 | g |  | Glass bottle | Conventional | Tomato | Sauce | Garlic + Olive oil | All Seasons |
| 3.5 lite | 550 | g |  | Glass bottle | Conventional | Tomato | Sauce | None | All Seasons |
| 3.8 |550 | g |  | Jar | Conventional | Tomato | Sauce | None | All Seasons |
| 3.5 v2 + off |550 | g |  | Jar | Conventional | Tomato | Sauce | None | All Seasons |

For this product, most sources agree with two differences:
* Confusion between Jars and Glass bottles (quite similar packaging).
* Confusion on the product flavor, however, the "Garlic + Olive oil" isn't actually a standardized flavor in the spec

Acceptable flavors according to the specification :
* Cherry (Tomato variant)
* Triple (concentrate)
* Double (concentrate)
* Basil
* Herbs
* Onion
* Onion and Garlic
* Oregano
* Oregano and Basil
* Other (specify below)
* None

## Detailed analysis on all sampled products

### Predictions with 3.5 lite model vs guessable truth

```js
[DIFFERENT] EAN: 2004060149080
  Packaging Type: Predict='Glass bottle', Guessable truth='Jar' // True mistake, but glass bottles and jars made of glass are similar
  Attribute 2: Predict='None', Guessable truth='Garlic + Olive oil' // Not a standard category, hard to guess
[DIFFERENT] EAN: 4056489721819
  Attribute 1: Predict='Sauce', Guessable truth='Sieved' // True mistake
[DIFFERENT] EAN: 4056489796084
  Attribute 2: Predict='Basil', Guessable truth='Cherry and basil'  // Not a standard category, hard to guess, Basil is a standard
[DIFFERENT] EAN: 4061459090833
  Attribute 1: Predict='Whole', Guessable truth='Peeled' // True mistake - although not sure what the difference is between whole and peeled
[DIFFERENT] EAN: 4061459112078
  Brand: Predict='ALDI', Guessable truth='bio' // Bio is a sub brand of ALDI
[DIFFERENT] EAN: 4068706298936
  Attribute 1: Predict='None', Guessable truth='Chopped' // True mistake, but 'Crushed' would be more accurate, but doesn't exist in the schema
[DIFFERENT] EAN: 4068706312809
  Attribute 1: Predict='Whole', Guessable truth='Peeled' // True mistake - although not sure what the difference is between whole and peeled
[DIFFERENT] EAN: 4068706312854
  Attribute 2: Predict='Onion and Garlic', Guessable truth='Garlic' // Garlic isn't a standard category probably should be added to reduce mistakes
[DIFFERENT] EAN: 4099200246987
  Attribute 2: Predict='None', Guessable truth='Double' // True mistake
[DIFFERENT] EAN: 8017596128423
  Attribute 2: Predict='Cherry', Guessable truth='' // Datterino tomatoes are pretty close to Cherry
  Brand: Predict='Amo Essere', Guessable truth='AMO ESSERE eccellente' // Probably an ok mistake
[DIFFERENT] EAN: 8017596131768
  Attribute 2: Predict='Cherry', Guessable truth='' // Datterino tomatoes are pretty close to Cherry

--- Summary ---
Products : 38
Identical products:  28
Different products:  10
```

### Predictions with 3.8 model vs guessable truth
Only ran on 16 products, because it takes a few minutes to run, and queries are limited.

```js
Predict CSV:  16 products
Guessable truth CSV: 38 products

[DIFFERENT] EAN: 20009526
  Attribute 2: Predict='Estilo casero', Guessable truth='None' // Not sure if relevent
  // AI reasoning: The tricky part is the flavor. The options are predefined, so I need to check if the flavor fits any of those, or "Other (specify below)". The name "Salsa de tomate estilo casero" (homemade style) needs careful consideration. Ingredients include tomato, sugar, onion, modified corn starch, vegetable oils (olive, sunflower), carrot, salt, citric acid, spices. I've got to determine if "casero" (homemade) indicates a specific flavor. Looking at other cases, "Casero" or "Estilo casero" often falls under "Other (specify below)". The list has options, but nothing obviously matches, so the safest bet is `flavor: "Other (specify below)", flavor_other: "Estilo casero"`. I could also argue `flavor: "None"`, but given the name, specifying "Casero" is more accurate. I'll go with `flavor: "Other (specify below)", flavor_other: "Estilo casero"
[DIFFERENT] EAN: 2004060149080
  Attribute 2: Predict='None', Guessable truth='Garlic + Olive oil' // Not a standard category, hard to guess
  // AI reasoning: It's a standard *tomate frito*, it doesn't specify any flavor beyond "Aceite de Oliva" and "Receta auténtica".  These do not specify a flavor.
[DIFFERENT] EAN: 4056489796084
  Attribute 2: Predict='Basil', Guessable truth='Cherry and basil' // Not a standard category, hard to guess, Basil is a standard
  // AI reasoning: Now for the flavor. The label clearly states "Basilikum / Basilic" and "Kirschtomatensauce / Sauce aux tomates cerises." Given that the sauce is "cherry tomato sauce with basil," and that basil is listed, the default is that the primary flavor is an addition to "cherry tomato sauce". So I'll classify the flavor as "Basil"
[DIFFERENT] EAN: 4061459112078
  Brand: Predict='Aldi', Guessable truth='bio' // Bio is a sub brand of ALDI
  // AI reasoning: The trickier part is the brand. There is a generic "bio" logo on the front and Aldi logos on the back. It would be easy to jump to "Gut Bio", but that needs to be validated. I see "De Clemente Conserve SPA" on the can. However, since the Aldi logo is present, I'm leaning toward a brand of "Aldi". I'm not seeing "Gut Bio" explicitly, although it could be a legacy product. I'll need to check if "Bio" is an established Aldi brand or just generic. But since Aldi is clearly displayed, let's go with "Aldi" and see what the validation tells me
[DIFFERENT] EAN: 4061459986181
  Attribute 2: Predict='Zwiebeln und Schalotten', Guessable truth='Onion' // Not sure why german, but Onions and shallots are correct
  // AI reasoning: The "flavor" is where it gets interesting. The label states "mit Zwiebeln und Schalotten" (with onions and shallots). While "Onion" is an option, the presence of shallots makes me lean towards "Other (specify below)". I'll use "flavor_other": "Zwiebeln und Schalotten" to be explicit. However, I note that "Onion" might be acceptable as shallots are a type of onion. But I'll err on the side of precision, and for this, I'll use the "Other" option.
[DIFFERENT] EAN: 4061459986204
  Attribute 2: Predict='GerÃ¶steter Knoblauch und mediterrane KrÃ¤uter', Guessable truth='Garlic and Herbs' // Same
  // AI reasoning: This is where it gets interesting. The label states "mit Extrakt aus geröstetem Knoblauch und mediterranen Kräutern," which translates to "with extract of roasted garlic and Mediterranean herbs." There are a lot of flavor options: I see some choices such as "Onion and Garlic", "Herbs", "Other (specify below)", etc. "Onion and Garlic" isn't a perfect match, as it specifies roasted, and "Herbs" is not exact. Since there isn't an exact match, I have to specify "Other (specify below)" and provide the flavor, which according to the description and the schema definition, the value should be `flavor_other: "Gerösteter Knoblauch und mediterrane Kräuter"`.
[DIFFERENT] EAN: 4068706298936
  Attribute 1: Predict='Sieved', Guessable truth='Chopped' // Mistake
  // AI reasoning: This is where it gets interesting. "Tomate Triturado" translates to crushed or pureed tomato. I need to consider which option best describes this product between "Whole", "Peeled", "Chopped", "Sieved", "Rustica", "Concentrate", "Sauce", "None". "Triturado" can be crushed or sieved. In Spain, "Tomate troceado" is clearly chopped, so "Triturado" is crushed or sieved. Ingredients are tomato (98.8%), salt, citric acid. Looking at the tomato inside the can, the image in image 3: it's a smooth tomato pulp/puree which indicates a sieved variant. So, is "Sieved" the most appropriate option? Yes, because it's sieved. "Chopped" is "troceado". "Sieved" it is.

--- Summary ---
Products in new CSV: 16
Identical products:  9
Different products:  7
```

### Guessable Truth vs Masterdata

```js
[DIFFERENT] EAN: 2004060149080
  Packaging Type: Predict='Jar', Masterdata='Glass bottle' // Master data is wrong, but glass bottles and jars made of glass are similar
[DIFFERENT] EAN: 3850104053221
  Quantity: Truth='null', Masterdata='190' // No readable quantity in the images
  Unit of measure: Truth='', Masterdata='g' // No readable quantity in the images
[DIFFERENT] EAN: 4056489796084
  Quantity: Truth='330', Masterdata='320' // Master data is wrong
[DIFFERENT] EAN: 4061459090833
  Brand: Truth='Cucina', Masterdata='Cucina nobile' // Ok mistake
[DIFFERENT] EAN: 4061459112078
  Attribute 2: Truth='Herbs', Masterdata='' // Sauce has herbs
[DIFFERENT] EAN: 4061459986181
  Attribute 1: Truth='Sauce', Masterdata='Frito' // Frito is a sauce, and Sauce is the standard name
  Attribute 2: Truth='Onion', Masterdata='Onion and garlic' // Master data is wrong, no garlic in product
[DIFFERENT] EAN: 4061459986204
  Attribute 1: Truth='Sauce', Masterdata='Frito' // Frito is a sauce, and Sauce is the standard name
  Attribute 2: Truth='Garlic and Herbs', Masterdata='' // Sauce has garlic and herbs
[DIFFERENT] EAN: 4061461144920
  Cluster Quantity: Truth='3x200', Masterdata='3' // More precise quantity
[DIFFERENT] EAN: 4061462037023
  Quantity: Truth='285', Masterdata='300' // Produt shows both ml and g
  Unit of measure: Truth='ml', Masterdata='g' // Produt shows both ml and g
  Packaging Type: Truth='Pouch', Masterdata='Bag' // Master data is wrong
[DIFFERENT] EAN: 4061463003379
  Attribute 1: Truth='Concentrate', Masterdata='' // Master data is wrong
  Attribute 2: Truth='Triple', Masterdata='' // Master data is wrong
  Brand: Truth='Cucina', Masterdata='Cucina Nobile' // Ok mistake
[DIFFERENT] EAN: 4068263041792
  Packaging Type: Truth='Tetra Pak', Masterdata='Tetrapack' // Typo in master data
  Attribute 2: Truth='Onion and Garlic', Masterdata='' // Master data is incomplete
[DIFFERENT] EAN: 4068706312830
  Attribute 2: Truth='Double', Masterdata='' // Master data is incomplete
[DIFFERENT] EAN: 4335619144002
  Quantity: Truth='700', Masterdata='350' // Total is 700
  Cluster Quantity: Truth='2x350', Masterdata='2' // More precise quantity
  Packaging Type: Truth='Paper', Masterdata='Glass bottle' // Not sure what the truth is, it's two glass bottles packaged in a paper
[DIFFERENT] EAN: 8005110172205
  Packaging Type: Truth='Glass bottle', Masterdata='Jar' // Master data is wrong
  Attribute 2: Truth='Onion', Masterdata='' // Sauce has Onions
[DIFFERENT] EAN: 8017596005359
  Brand: Truth='Delizie dal Sole', Masterdata='Delizie del sole' // Brand name uses dal, but should be ok
[DIFFERENT] EAN: 8017596010254
  Packaging Type: Truth='Can', Masterdata='Sleeve' // Master data is wrong
  Brand: Truth='Delizie dal Sole', Masterdata='Delizie del sole' // Brand name uses dal, but should be ok
[DIFFERENT] EAN: 8017596131768
  Quantity: Truth='460', Masterdata='230' // More precise quantity
  Cluster Quantity: Truth='2x230', Masterdata='2' // More precise quantity
[DIFFERENT] EAN: 84103291
  Attribute 1: Truth='Sauce', Masterdata='Frito' // Frito is a sauce, and Sauce is the standard name
  Attribute 2: Truth='Onion', Masterdata='' // Sauce has Onions

--- Summary ---
Products : 38
Identical products:  20
Different products:  18
```


### Predictions with 3.5 lite model + schema v2 + off api vs guessable truth

```js
[DIFFERENT] EAN: 2004060149080
  Attribute 2: Predict='None', Guessable truth='Garlic + Olive oil' // same as before, not a standard category
[DIFFERENT] EAN: 3850104053221
  Quantity: Predict='190', Guessable truth='null' // Fixed
  Unit of measure: Predict='g', Guessable truth='' // Fixed
[DIFFERENT] EAN: 4056489796084
  Attribute 2: Predict='Basil', Guessable truth='Cherry and basil' // same as before, not a standard category (combination of Cherry and Basil categories)
[DIFFERENT] EAN: 4061459112078
  Brand: Predict='Aldi Bio', Guessable truth='bio' // Fixed
[DIFFERENT] EAN: 4061459986204
  Attribute 2: Predict='Garlic', Guessable truth='Garlic and Herbs' // Garlic is a new standard category, guess it's ok
[DIFFERENT] EAN: 4061462037023
  Quantity: Predict='300', Guessable truth='285' // ok, product shows both
  Unit of measure: Predict='g', Guessable truth='ml' // ok, product shows both
[DIFFERENT] EAN: 4068706298936
  Attribute 1: Predict='Crushed', Guessable truth='Chopped' // Crushed is better, it's a new standard category
[DIFFERENT] EAN: 4335619144002
  Packaging Type: Predict='Box', Guessable truth='Paper' // Ok .. still it's glass jars within a paper wrapper
[DIFFERENT] EAN: 8017596128423
  Attribute 2: Predict='Cherry', Guessable truth='' // same as before  Datterino tomatoes are pretty close to Cherry
  Brand: Predict='Amo Essere', Guessable truth='AMO ESSERE eccellente' // alright
[DIFFERENT] EAN: 8017596131768
  Attribute 2: Predict='Cherry', Guessable truth='' // same as before  Datterino tomatoes are pretty close to Cherry
  Brand: Predict='Amo Essere', Guessable truth='AMO ESSERE eccellente'// alright

--- Summary ---
Products: 38
Identical products:  28
Different products:  10
```
