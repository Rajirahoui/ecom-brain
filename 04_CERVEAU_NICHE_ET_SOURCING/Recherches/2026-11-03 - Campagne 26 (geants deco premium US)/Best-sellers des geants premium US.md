# Best-sellers des geants deco premium US

> Relevé du 2026-11-03 pour la campagne 26. Les classements sont ceux que les sites publient eux-mêmes (pages « best sellers » et « top rated »), lus via `firecrawl scrape --country US` : depuis une IP US, ni géo-redirection ni blocage.
> Prix en dollars, hors taxes locales, prix barré ignoré (on garde le prix payé). Pottery Barn et West Elm refusent le relevé (page « website restrictions » de Williams-Sonoma). Lamps Plus rend une page vide.
> Données brutes et classements complets : `_donnees/bs_*.json`.

## Vue d'ensemble

| Rayon | Produits | Q1 | Médiane | Q3 | Max |
|---|---|---|---|---|---|
| CB2, tous rayons | 100 | 41.00 $ | **374.00 $** | 1699.00 $ | 6396.00 $ |
| CB2, lumiere | 88 | 299.00 $ | **399.00 $** | 499.00 $ | 1499.00 $ |
| CB2, tapis | 26 | 599.00 $ | **739.00 $** | 936.00 $ | 1899.00 $ |
| Crate&Barrel, tous rayons | 88 | 179.95 $ | **1329.00 $** | 2049.00 $ | 5097.00 $ |
| Crate&Barrel, lumiere | 81 | 279.00 $ | **399.00 $** | 529.00 $ | 1499.00 $ |
| Crate&Barrel, accessoires deco | 85 | 34.95 $ | **59.95 $** | 99.95 $ | 1499.00 $ |
| Anthropologie, top rated maison | 67 | 22.00 $ | **58.00 $** | 148.00 $ | 2698.00 $ |

## Lecture

Trois étages, et un seul est droppable.

- **Le meuble porte le chiffre d'affaires.** 58 des 88 best-sellers de Crate&Barrel et 46 des 100 de CB2 sont du meuble, médiane 1 699 à 1 799 $. Kill-list depuis la campagne 18 : il meurt au coefficient AliExpress, et le sur-mesure interdit le drop.
- **Les accessoires font le volume en unités et plafonnent à 60 $.** Bougeoirs 19,95 $, vases 54,95 $, art de la table 21 $ chez Crate&Barrel ; verres et photophores aux rangs 1, 6, 8, 11 de CB2. Un rayon sous 40 $ ne porte pas 35 € de coût d'acquisition.
- **Entre les deux, la lumière et le tapis.** 169 luminaires classés à 399 $ de médiane sur les deux enseignes, 26 tapis à 739 $. Ce sont les deux seules familles à la fois chères et pas encombrantes. Le tapis ne l'est qu'en apparence : un 170x240 en laine dépasse 15 kg, donc le port mange la marge.

Deux signaux secondaires, consignés sans ouvrir de ligne :

- **Le jeté en fausse fourrure** est aux rangs 14 et 18 de Crate&Barrel à 179,95 $, et au rang 3 d'Anthropologie à 98 $. Cela confirme la niche plaid déjà ouverte, ça ne la rouvre pas.
- **Le miroir sur pied d'Anthropologie est à 1 598 $** et tient le rang 5 de son top rated. La famille est réelle au prix premium aux US ; en France la tête `miroir mural` met l'acheteur devant un rayon à 71,47 €. Détail dans `Synthèse.md` § 3.

## Classements

### CB2, tous rayons

Source : https://www.cb2.com/special-features/best-sellers/1

| Rang | Produit | Prix |
|---|---|---|
| 1 | Coco Round Smoked Amber Glass Hurricane Candle Holder Large | 27.00 $ |
| 2 | Enyo Rectangular Black Marble Coffee Table (55"- 76") | 1899.00 $ |
| 3 | Berkeley Jade Performance Velvet Sofa (78"-106") | 2299.00 $ |
| 4 | Koa Grey Marbled Resin Side Table | 349.00 $ |
| 5 | Andes Acacia Wood Platform Bed with Nightstands | 999.00 $ |
| 6 | Neat Cooler Glasses Set of 6 | 13.50 $ |
| 7 | Forte Channeled Saddle Leather Sofa with Walnut Base (81"-101") | 2239.00 $ |
| 8 | Anya Brown Swirled Resin Catchall Dish | 31.00 $ |
| 9 | Bixby Bronze Cast Aluminum Console Table (52" - 80") | 1199.00 $ |
| 10 | Socca Taupe Sheepskin Upholstered Bench (55"-67") | 1329.00 $ |
| 11 | Marta Double Old-Fashioned Glasses Set of 6 | 10.00 $ |
| 12 | Elton Brushed Brass Bath Accessories | 17.00 $ |
| 13 | Kalman Polished Stainless Steel and Walnut Wood Serving Bowl Trio | 44.95 $ |
| 14 | Fiora Hand-Knotted Light Brown New Zealand Wool Area Rug | 1899.00 $ |
| 15 | Foley Mink Velvet Dining Armchair | 339.00 $ |
| 16 | Gianna Dishes with Lid | 23.00 $ |
| 17 | Potted Faux Eucalyptus 8" | 55.00 $ |
| 18 | Muse Red Wine Glass Set of 4 | 36.00 $ |
| 19 | Buchanan Smoked Stacking Double Old-Fashioned Glasses Set of 6 | 53.70 $ |
| 20 | Babylon 30" Round Torrento Grey Marble Bistro Table | 1699.00 $ |

100 produits classés au total, liste complète dans `_donnees/bs_cb2_com_special-features_best-sellers_1.json`.

### CB2, lumiere

Source : https://www.cb2.com/lighting/best-selling-lighting/1

| Rang | Produit | Prix |
|---|---|---|
| 1 | Teardrops Capiz Chandelier | 349.00 $ |
| 2 | Polar White Cement Table Lamp | 249.00 $ |
| 3 | Astr Floral Jade Marble Wall Sconce | 119.00 $ |
| 4 | Snake Bronze Table Lamp | 119.00 $ |
| 5 | Bianca White Marble Table Lamp | 299.00 $ |
| 6 | Drum Flush Mount Light with Black Trim 19.75" | 99.00 $ |
| 7 | Corvina Unlacquered Polished Brass Chandelier | 799.00 $ |
| 8 | Pavo Champagne Brass Double Floor Lamp | 399.00 $ |
| 9 | Polar White Cement Floor Lamp | 399.00 $ |
| 10 | Viator Wrapped Black Leather Table Lamp | 279.00 $ |
| 11 | Augustine 5-Bulb Glass Chandelier by goop | 599.00 $ |
| 12 | Totora Natural Oak Pendant Light | 399.00 $ |
| 13 | Enoki Natural Dome Table Lamp | 499.00 $ |
| 14 | Valis White Resin Table Lamp | 199.00 $ |
| 15 | Bruna Walnut Wood and Linen Pendant Light | 399.00 $ |
| 16 | Big Dipper Arc Brass Floor Lamp | 399.00 $ |
| 17 | Astr White Onyx Wall Sconce | 149.00 $ |
| 18 | Tova Ribbed Glass Round Pendant Light 10" | 399.00 $ |
| 19 | Tens White Enamel Flush Mount Light | 299.00 $ |
| 20 | Bianca Red Marble Table Lamp | 299.00 $ |

88 produits classés au total, liste complète dans `_donnees/bs_cb2_com_lighting_best-selling-lighting_1.json`.

### CB2, tapis

Source : https://www.cb2.com/rugs/best-selling-rugs/1

| Rang | Produit | Prix |
|---|---|---|
| 1 | Fiora Hand-Knotted Light Brown New Zealand Wool Area Rug | 1899.00 $ |
| 2 | Leera Handloomed Warm White Performance Area Rug | 499.00 $ |
| 3 | Anders Dusty Rose Pink Area Rug | 549.00 $ |
| 4 | Emerson Hand-Knotted Taupe New Zealand Wool Area Rug | 936.00 $ |
| 5 | Lavish Hand-Knotted Light Taupe Floral Wool Area Rug | 799.00 $ |
| 6 | Eros Hand-Knotted Red and Blue Area Rug | 879.00 $ |
| 7 | Pascala Hand-Knotted Taupe Wool Area Rug | 759.00 $ |
| 8 | Sundown Handloomed Copper and Ivory Area Rug | 524.00 $ |
| 9 | Leonore Handloomed Sepia Brown Wool Area Rug | 899.00 $ |
| 10 | Lavish Hand-Knotted Black Floral Wool Area Rug | 599.00 $ |
| 11 | Allure Hand-Knotted Copper Floral Wool Area Rug | 639.00 $ |
| 12 | Anders Ivory Area Rug | 549.00 $ |
| 13 | Aronne Hand-Knotted Mauve New Zealand Wool Area Rug | 1149.00 $ |
| 14 | Kole Charcoal Solid Performance Nylon Area Rug | 599.00 $ |
| 15 | Levit Hand-Knotted Neutral New Zealand Wool Area Rug | 799.00 $ |
| 16 | Emerson Hand-Knotted Warm White New Zealand Wool Area Rug | 1249.00 $ |
| 17 | Sundown Handloomed Charcoal and Ivory Area Rug | 674.00 $ |
| 18 | Eros Hand-Knotted Taupe Wool Area Rug | 879.00 $ |
| 19 | Pascala Hand-Knotted Black Wool Area Rug | 949.00 $ |
| 20 | Allure Hand-Knotted Green Floral Wool Area Rug | 599.00 $ |

26 produits classés au total, liste complète dans `_donnees/bs_cb2_com_rugs_best-selling-rugs_1.json`.

### Crate&Barrel, tous rayons

Source : https://www.crateandbarrel.com/bestsellers/1

| Rang | Produit | Prix |
|---|---|---|
| 1 | Lounge Sofa (62"-105") | 1549.00 $ |
| 2 | Retreat 2-Piece Sectional Sofa with Chaise Lounge | 3498.00 $ |
| 3 | Axis Bench Sofa (76"-105") | 2049.00 $ |
| 4 | Gather Sofa (67"-107.5") | 1799.00 $ |
| 5 | Sogno Chaise Lounge | 1699.00 $ |
| 6 | Coastline 72" Oak Wood Fluted Credenza by Brigette Romanek | 2499.00 $ |
| 7 | Fleur Faux Travertine Resin 52" Coffee Table | 1799.00 $ |
| 8 | Raffael 82" Brown Carved Wood Storage Media Console | 2199.00 $ |
| 9 | Crate & Barrel 20-Piece Round Glass Food Storage Set with Bamboo Lids | 79.95 $ |
| 10 | Blake 37" Light Brown Teak and Rattan 2-Door Storage Cabinet | 1599.00 $ |
| 11 | Ventana 40" Black Metal and Glass Storage Display Cabinet | 2199.00 $ |
| 12 | Anneli Upholstered Bed | 1699.00 $ |
| 13 | Impressions Glasses | 1.95 $ |
| 14 | Textured Faux Fur 70"x55" Arctic Ivory Throw Blanket | 179.95 $ |
| 15 | Drew Small Swivel Accent Chair | 799.00 $ |
| 16 | Anneli Upholstered Storage Bench (54"-70") | 899.00 $ |
| 17 | Breville ® Barista Touch ™ Espresso Machine in Brushed Stainless Steel | 999.95 $ |
| 18 | Vernon Natural Pine Wood Rectangular Coffee Table (56"-68") | 1199.00 $ |
| 19 | Keane Solid Driftwood Dresser (64"-84") | 2099.00 $ |
| 20 | Basque Light Brown Solid Wood Extendable Dining Table (65"-118") | 799.00 $ |

88 produits classés au total, liste complète dans `_donnees/bs_crateandbarrel_com_bestsellers_1.json`.

### Crate&Barrel, lumiere

Source : https://www.crateandbarrel.com/lighting/best-selling-lighting/1

| Rang | Produit | Prix |
|---|---|---|
| 1 | Weave Natural Floor Lamp 47" | 269.00 $ |
| 2 | Lia Pendant Light with Shade 30" | 429.00 $ |
| 3 | Avery Natural Linen Double Drum Pendant Light 18" | 229.00 $ |
| 4 | Iiona Large Brass Candelabra Chandelier Light 35" | 1099.00 $ |
| 5 | Etienne Glass Chandelier Light 27.7" | 799.00 $ |
| 6 | Andre White & Brass Single Pendant Light | 349.00 $ |
| 7 | Lia Pendant Light with Dark Fiber Shade | 599.00 $ |
| 8 | Isla Brass Triangle Table Lamp 24" | 229.00 $ |
| 9 | Isla Floor Lamps 61" | 399.00 $ |
| 10 | Remi Ivory Linen Mini Table Lamp 15" | 199.00 $ |
| 11 | Aurora Brass & Glass Chandelier Light 31.5" | 1499.00 $ |
| 12 | Avant Metal Articulating Floor Lamp with Fabric Shade 76" | 499.00 $ |
| 13 | Harwich Woven Rattan Dome Pendant Light by Jake Arnold | 399.00 $ |
| 14 | Bouldin Salt Blasted Glass Chandelier Light 42" | 529.00 $ |
| 15 | Iiona Small Brass Chandelier Light 25.6" | 599.00 $ |
| 16 | Remi Natural Linen Table Lamp 31.7" | 299.00 $ |
| 17 | Rodan Hammered Brass Metal Dome Pendant Light 24" | 499.00 $ |
| 18 | Clem Light Green Metal Table Lamp 19.68" | 299.00 $ |
| 19 | Formosa Stone Table Lamp 8" | 269.00 $ |
| 20 | Allegra Wall Sconce with Linen Shade by Jake Arnold | 179.00 $ |

81 produits classés au total, liste complète dans `_donnees/bs_crateandbarrel_com_lighting_best-selling-lighting_1.json`.

### Crate&Barrel, accessoires deco

Source : https://www.crateandbarrel.com/decorating-and-accessories/best-selling-decor/1

| Rang | Produit | Prix |
|---|---|---|
| 1 | Eider Glass Vases | 12.95 $ |
| 2 | Genoa Brown Glass Taper Candle Holders | 9.95 $ |
| 3 | Lisbon Blush Pillar and Tealight Holder 2.75" | 19.95 $ |
| 4 | Potted Faux Olive Tree 20" | 109.00 $ |
| 5 | Relaxed Washed Organic Cotton Velvet 20"x20" Burnt Green Throw Pillow Cover | 49.95 $ |
| 6 | Fete Red Cider and Cinnamon Holiday Scented Decorative Bowl Filler | 29.95 $ |
| 7 | White Wood Kiwi Bird | 49.95 $ |
| 8 | Berkshire Vases | 29.95 $ |
| 9 | Relaxed Washed Organic Cotton Velvet 20"x20" Cognac Throw Pillow Cover | 49.95 $ |
| 10 | Faux Green Leaf Spray 51" | 34.95 $ |
| 11 | Izumo Wood Decorative Sculptures | 109.00 $ |
| 12 | Pompeii White Decorative Centerpiece Bowl | 99.95 $ |
| 13 | Lisbon Taper Candle Holders 4.75"-12.75" | 24.95 $ |
| 14 | Sedona Honey Bath Accessories | 29.95 $ |
| 15 | Bergen Plum Hurricane Glass Candle Holders | 39.95 $ |
| 16 | Marble 3D Tic Tac Toe Game | 119.00 $ |
| 17 | Black Wood Kiwi Bird | 49.95 $ |
| 18 | Textured Faux Fur 70"x55" Sierra Tan Throw Blanket | 179.95 $ |
| 19 | Fete Gold Musk and Miseltoe Holiday Scented Decorative Bowl Filler | 29.95 $ |
| 20 | Potted Faux Green String of Fishhooks in Black Pot | 69.95 $ |

85 produits classés au total, liste complète dans `_donnees/bs_crateandbarrel_com_decorating-and-accessories_best-selling-decor_1.json`.

### Anthropologie, top rated maison

Source : https://www.anthropologie.com/anthrohome/collection-home-top-rated

| Rang | Produit | Prix |
|---|---|---|
| 1 | Icon Embellished Hand Blown Juice Glass | 16.00 $ |
| 2 | Hale Canvas Nine-Drawer Dresser | 2498.00 $ |
| 3 | Sophie Faux Fur Throw Blanket | 98.00 $ |
| 4 | The Fern Marble Top Three-Drawer Storage Cabinet | 2698.00 $ |
| 5 | Gleaming Primrose 7' Floor Mirror | 1598.00 $ |
| 6 | Organic Cotton Sateen Printed Sheet Set | 58.00 $ |
| 7 | Irie Carmine Jacquard Oak Wood Dining Chair | 398.40 $ |
| 8 | The Printed 100% Cotton-Slub Duvet | 148.00 $ |
| 9 | HydroJug x Anthropologie 40 oz. Traveler Water Bottle | 44.99 $ |
| 11 | Organic Cotton Percale Printed Sheet Set | 58.00 $ |
| 12 | Festive Lustered Icon Juice Glass | 16.00 $ |
| 13 | Molly Hatch Stoneware Dog Mug | 18.00 $ |
| 14 | HydroJug 32 oz. Traveler Water Bottle | 34.99 $ |
| 15 | Dog Icon Juice Glass | 16.00 $ |
| 16 | Animal Icon Decorative Object | 68.00 $ |
| 17 | HydroJug x Anthropologie 32 oz. Traveler Water Bottle | 39.99 $ |
| 18 | Terrain Faux Cedar Garland, Evergreen 6'-15' | 68.00 $ |
| 19 | 100% Cotton Slub Printed Shower Curtain Collection | 78.00 $ |
| 20 | The Gather Candle by Anthropologie: Woody White Pine & Cashmere | 24.00 $ |
| 21 | New York City Ballet Stoneware Mug | 18.00 $ |

67 produits classés au total, liste complète dans `_donnees/bs_anthro_toprated_v2.json`.
