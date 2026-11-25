"""
search_terms_mari.py

The controlled vocabulary for the OpenAlex literature search, grouped by
concept. Editing search coverage should only ever mean editing this file —
the query-building logic in OpenAlex_search_new_counts.py never needs to
change just because a term was added, removed, or reworded.
"""

TERM_GROUPS = {
    # ---- ecosystem-structure framing ------------------------------------
    "ES_core": [
        '"ecosystem structures"',
        '"ecosystem structure"',
	'"ecosystem features"',
	'"ecological structure"',
        '"community structure"',
	'"ecological features"',
	'"habitat structure"',
	'"habitat structures"',
    ],
    
    # ---- how ES are built or provide-----------------------
    "ES_systems": [
        '"ecosystem engineers"',
        '"ecosystem engineer"',
        '"marine bioconstructions"',
        '"climatic refuges"',
        '"habitat-forming"',
	'"transport"',
   ],
 # ---- how Ecosystem function framing-----------------------
    "EF_core": [
	'"ecosystem functions"',
	'"ecosystem function"',
	'"ecological functions"',
	'"ecological function"',
	'"ecosystem roles"',
	'"environmental functions"',
	'"environmental function"',
    ],
 #-----EF formation---------------
 "EF_form": [
	'biodiversity',
	'"primary production"',
	'"food web"',
	'"functional diversity"',
	'"trophic structure"',
	'"trophic interactions"',
	'"nutrient cycling"',
	'"population dynamics"',
	'"climatic refuge"',
    ],
    # ---- ocean name ---------------------------------------------------
    "Ocean_generic": [
        'offshore',
        '"deep sea"',
        '"high seas"',
        '"open ocean"',
        '"marine environment"',
        '"marine ecosystem"',
        '"coastal ecosystem"',
        '"ocean ecosystem"',
        '"oceanic ecosystem"',
        '"submarine ecosystem"',
        '"marine protected area"',
        '"marine protected areas"',
	'"marine reserve"',
	'"marine reserves"',
	'"wind farms"',
	'"keystone species"',
    ],
    "Ocean_habitats": [
        'seamount',
        '"cold-water coral"',
        '"sponge ground"',
        '"continental shelf"',
        '"submarine canyon"',
	'trench',
	'trenches',
	'"ocean trench"',
	'"marine trench"',
        'pelagic',
        'benthic',
        'mesophotic',
	'mesopelagic',
        'seagrass',
	'"seagrass meadows"',
        'estuary',
        'estuaries',
        '"tidal flat"',
        '"coral reefs"',
        '"salt marsh"',
        '"mussel bed"',
        '"rocky reef"',
	'"temperate reef"',
        '"fringing reef"',
        'kelp',
	'"kelp forest"',
	'"canopy forming"',
        'lagoon',
	'"tropical marine"',
	'"temperate marine"',
	'"subarctic marine"',
	'"bubble reefs"',
	'"methane seep"',
	'maerl beds',

    ],
    "Ocean_acronyms": [
        'ABNJ',
        'BBNJ',
        'MPA',
        'MSP',
        'OECM',
	'BC',
    ],
    "Ocean_resources": [
        'fisheries',
        'fishery',
        '"fish stock"',
        '"small-scale fisheries"',
        '"small-scale fishery"',
	'"carbon offset"',
	'"carbon mitigation"',
    ],
    "Ocean_abiotic": [
	'"calcium carbonate"',
	'"carbon sequestration"',
	"carbon storage",
	'"carbon sinks"',
	'"carbon cycling"',
	'"blue carbon"',
	'"organic carbon"',
	'"inorganic carbon"',
	'"carbon burial"',
	'"nutrient cycling"',
	'"nitrogen cycling"',
	'"denitrification"',
	'"oxygen dynamics"',
	'"oxygen depletion"',
	'"sediment resuspension"',
	'currents',
	'turbidity',
    ],
"EF_transport": [
    '"sediment transport"',
    '"larval transport"',
    '"nutrient transport"',
    '"organic matter transport"',
    '"carbon transport"',
    '"particle transport"',
    '"material flux"',
    '"benthic-pelagic coupling"',
    ]
}


